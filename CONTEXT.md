# AI-Assisted Architecture Presentation

This context defines the shared language for a university software architecture presentation about AI-assisted development workflows.

## Language

**Fluxo de desenvolvimento com IA**:
A development workflow where humans and coding agents collaborate through alignment, planning, implementation, review, and architectural feedback loops. The presentation treats this as the central subject, not spec-driven development by itself.
_Avoid_: AI coding demo, vibe coding, text-to-code compiler

**Entropia acelerada**:
The tendency for a codebase to become harder to understand and change faster when AI increases the volume and speed of code changes without matching architectural discipline.
_Avoid_: AI makes bad code, spec-driven failure

**Contramedida arquitetural**:
A practice that slows or redirects entropy by preserving shared language, design intent, module depth, locality, leverage, and testable seams.
_Avoid_: documentation for documentation's sake, prompt trick

**Spec-driven development**:
An AI-assisted workflow that uses written intent to guide implementation. In this presentation, it is framed as useful when paired with feedback loops and architectural constraints, not as a full compiler from specification to code.
_Avoid_: specs-to-code compiler

**Spec-as-prompt**:
The artefato — a markdown document — that the spec-driven workflow treats as input to a code-generating agent. Used in this deck whenever there is risk of confusion with the UML/use-case sense of "spec" from the discipline.
_Avoid_: especificação formal, requirement document

**Vibecoding**:
Term coined by Andrej Karpathy: running the generator and accepting the output without reading the code. Anchor position the deck argues against.
_Avoid_: AI-assisted coding (too broad), agentic development

**Software entropy**:
The tendency, named by Hunt & Thomas in _The Pragmatic Programmer_, for a codebase to degrade with every change made without thought. Distinct from **entropia acelerada**, which is the same force amplified by AI throughput.
_Avoid_: technical debt (overloaded), code rot

**Ball of mud**:
Foote & Yoder (1997). A system with no enforced boundaries, grown by accretion. Used here as the failure-state that vibecoding accelerates toward.
_Avoid_: legacy code, spaghetti code

**Skill** (Matt-skill, slash-skill):
A packaged, declarative workflow (markdown + assets) that an LLM agent loads on demand, invoked as a slash command. Installed via `setup-matt-pocock-skills`.
_Avoid_: ability, capability, prompt template

**Design Concept**:
Brooks, _The Design of Design_. The invisible theory shared between people designing something together — not a markdown asset, but the alignment that emerges from dialogue. Justifies the existence of `/grill-me` and `/grill-with-docs`.
_Avoid_: vision document, design doc

**ADR**:
Architecture Decision Record. Short document that captures a hard-to-reverse decision and the trade-off behind it.
_Avoid_: design doc, RFC

**Ubiquitous Language**:
Evans, _Domain-Driven Design_ (2003). The shared vocabulary the team and the domain expert agree on, embedded into code and conversation. Direct ancestor of **CONTEXT.md**: same artifact, new primary reader (the agent). The Act 2 "Linguagem" layer opens with this lineage explicitly.
_Avoid_: jargon, project glossary

**Gambi**:
The case-study repo (https://github.com/arthurbm/gambi) used in Act 3. Local-first OpenAI-compatible LLM sharing, two-plane architecture (management/inference), monorepo (Bun + Turborepo). Already practices the principles — has its own `CONTEXT.md`, `AGENTS.md`, `CLAUDE.md`, `skills-lock.json`. Framed as **a clean codebase staying clean**, never as a failure example.
_Avoid_: example of bad code, before/after refactor demo

**AFK agent**:
An agent workflow designed to pick up well-scoped work and make progress without continuous human interaction.
_Avoid_: unsupervised agent, autonomous developer

**HITL agent**:
An agent workflow that intentionally keeps a human in the loop for decisions that require judgment, taste, domain clarification, or architectural trade-offs.
_Avoid_: manual fallback, failed automation

## Flagged ambiguities

- **"spec"** — in the architecture-of-software discipline, *spec* means UML / use cases / formal document. In the Matt sense it means **spec-as-prompt**. Whenever the slide could be read either way, use **spec-as-prompt** explicitly.
- **"skill"** — ordinary English "ability" vs. Matt-skill (the slash-invoked workflow). When ambiguous, prefer **Matt-skill** or **slash-skill**.
- **"entropy"** — generic software entropy (Hunt & Thomas) vs. **entropia acelerada** (this deck's term for the AI-amplified version). The deck distinguishes them explicitly in Act 1.

## Example Dialogue

Developer: "I want to show spec-driven development, but not as magic."

Presenter: "So the subject is the flux of development with AI: spec-as-prompt, CONTEXT, ADRs, PRDs, issues, AFK agents, and HITL checkpoints as contramedidas arquiteturais against entropia acelerada — which is software entropy under AI throughput."

Developer: "Exactly. The point is how to keep engineering fundamentals alive when code generation gets faster."

Presenter: "And vibecoding is the anchor we argue against, not because generating code from intent is bad, but because skipping the architectural feedback loop turns any codebase into a ball of mud faster."
