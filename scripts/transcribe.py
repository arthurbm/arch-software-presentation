# /// script
# requires-python = ">=3.10"
# dependencies = [
#   "yt-dlp>=2024.10.7",
#   "openai>=1.50.0",
# ]
# ///
"""
Download audio de videos do YouTube via yt-dlp e transcreve com gpt-4o-mini-transcribe.

Uso:
    OPENAI_API_KEY=sk-... uv run scripts/transcribe.py URL1 URL2 ...
"""
from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path

from openai import OpenAI
from yt_dlp import YoutubeDL

ROOT = Path(__file__).resolve().parent.parent
AUDIO_DIR = ROOT / "assets" / "audio"
TRANSCRIPT_DIR = ROOT / "assets" / "transcripts"
MAX_BYTES = 24 * 1024 * 1024  # margem abaixo do limite de 25 MB da API
MAX_CHUNK_SECONDS = 600  # gpt-4o-mini-transcribe tem limite de tokens (~25 min de audio)
MODEL = "gpt-4o-mini-transcribe"


def slug(text: str) -> str:
    text = re.sub(r"[^\w\s-]", "", text, flags=re.UNICODE).strip().lower()
    return re.sub(r"[-\s]+", "-", text)[:80] or "video"


def download_audio(url: str) -> tuple[Path, str]:
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    with YoutubeDL({"quiet": True, "skip_download": True}) as ydl:
        info = ydl.extract_info(url, download=False)
    base = f"{slug(info['title'])}-{info['id']}"
    out_template = str(AUDIO_DIR / f"{base}.%(ext)s")
    opts = {
        "format": "bestaudio/best",
        "outtmpl": out_template,
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "64",
            }
        ],
        "quiet": True,
        "no_warnings": True,
    }
    with YoutubeDL(opts) as ydl:
        ydl.download([url])
    return AUDIO_DIR / f"{base}.mp3", info["title"]


def ffprobe_duration(path: Path) -> float:
    out = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(path),
        ]
    )
    return float(out.strip())


def split_audio(path: Path) -> list[Path]:
    """Divide o mp3 em pedacos que respeitem limite de tamanho E de duracao."""
    size = path.stat().st_size
    duration = ffprobe_duration(path)
    if size <= MAX_BYTES and duration <= MAX_CHUNK_SECONDS:
        return [path]
    chunks_by_size = -(-size // MAX_BYTES)
    chunks_by_duration = -(-int(duration) // MAX_CHUNK_SECONDS)
    chunks = max(chunks_by_size, chunks_by_duration)
    chunk_len = duration / chunks
    parts: list[Path] = []
    for i in range(chunks):
        out = path.with_name(f"{path.stem}.part{i:02d}.mp3")
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-loglevel",
                "error",
                "-ss",
                f"{i * chunk_len:.2f}",
                "-t",
                f"{chunk_len:.2f}",
                "-i",
                str(path),
                "-c",
                "copy",
                str(out),
            ],
            check=True,
        )
        parts.append(out)
    return parts


def transcribe(client: OpenAI, parts: list[Path]) -> str:
    pieces: list[str] = []
    for part in parts:
        with part.open("rb") as fh:
            resp = client.audio.transcriptions.create(
                model=MODEL,
                file=fh,
                response_format="text",
            )
        pieces.append(resp if isinstance(resp, str) else resp.text)
    return "\n\n".join(pieces).strip()


def main(urls: list[str]) -> int:
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        print("ERRO: defina OPENAI_API_KEY", file=sys.stderr)
        return 1
    client = OpenAI(api_key=api_key)
    TRANSCRIPT_DIR.mkdir(parents=True, exist_ok=True)

    for url in urls:
        print(f"\n=> {url}")
        audio_path, title = download_audio(url)
        print(f"   audio: {audio_path.name} ({audio_path.stat().st_size / 1e6:.1f} MB)")
        parts = split_audio(audio_path)
        if len(parts) > 1:
            print(f"   dividido em {len(parts)} pedacos")
        text = transcribe(client, parts)
        transcript_path = TRANSCRIPT_DIR / f"{audio_path.stem}.txt"
        transcript_path.write_text(f"# {title}\n# {url}\n\n{text}\n", encoding="utf-8")
        print(f"   transcricao: {transcript_path.relative_to(ROOT)}")
        for p in parts:
            if p != audio_path:
                p.unlink(missing_ok=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
