---
theme: apple-basic
title: O código ficou barato. E agora?
info: |
  ## Arquitetura sob aceleração
  Specs, CONTEXT, ADR e skills como contramedidas à entropia acelerada.

  Apresentação para a disciplina de Arquitetura de Software.
author: Arthur Brito Medeiros
layout: cover
background: /images/hero-cover.png
class: text-white
drawings:
  persist: false
transition: slide-left
duration: 45min
mdc: true
fonts:
  sans: 'Geist'
  serif: 'Fraunces'
  mono: 'JetBrains Mono'
---

<div class="absolute inset-0 bg-black/55"></div>

<div class="relative z-10">

# O código ficou barato.

## E agora?

<div class="mt-12 text-base opacity-80">
Arthur Brito Medeiros &nbsp;·&nbsp; Arquitetura de Software &nbsp;·&nbsp; 2026
</div>

</div>

<!--
Abertura. Não anuncia o tema — provoca.

A frase "código ficou barato" é a tese-vista-de-fora. A turma vai esperar o resto da palestra ser sobre "como gerar mais código com IA". Não é. O "e agora?" é o que vamos responder por 45min: o custo migrou para alinhamento, design e manutenção. Arquitetura voltou a ser decisiva.

Tempo: 30s. Não enrolar. Próximo.
-->

---
layout: default
class: text-center
---

# Por onde vamos

<div class="roadmap-grid">

  <div class="roadmap-item">
    <div class="num">I</div>
    <div class="rule"></div>
    <div class="title">O problema</div>
    <div class="desc">por que o código vai ficando mais difícil de evoluir</div>
  </div>

  <div class="roadmap-item">
    <div class="num">II</div>
    <div class="rule"></div>
    <div class="title">A resposta arquitetural</div>
    <div class="desc">4 falhas previsíveis do agente — e a arquitetura que responde a cada uma</div>
  </div>

  <div class="roadmap-item">
    <div class="num">III</div>
    <div class="rule"></div>
    <div class="title">Em código vivo</div>
    <div class="desc">do design ambíguo até issues prontas pra execução, ao vivo</div>
  </div>

</div>

<div class="mt-12 text-sm opacity-55 font-serif italic">
~45min · perguntas no final
</div>

<style>
.roadmap-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 3.5rem;
  max-width: 58rem;
  margin: 4rem auto 0;
  text-align: left;
}
.roadmap-item .num {
  font-family: 'Fraunces', serif;
  font-size: 5.2rem;
  font-weight: 200;
  font-style: italic;
  color: rgba(251, 191, 36, 0.5);
  line-height: 0.85;
  margin-left: -0.35rem;
  margin-bottom: 1.4rem;
}
.roadmap-item .rule {
  width: 2.2rem;
  height: 1px;
  background: rgba(255, 255, 255, 0.45);
  margin-bottom: 1rem;
}
.roadmap-item .title {
  font-weight: 600;
  font-size: 1.18rem;
  letter-spacing: -0.01em;
  margin-bottom: 0.5rem;
  line-height: 1.25;
}
.roadmap-item .desc {
  font-size: 0.82rem;
  opacity: 0.6;
  line-height: 1.55;
}
</style>

<!--
Roadmap. Coloca o ouvinte no mapa antes da palestra começar de fato.

Não falar slowly cada bullet — apontar pros 3 cards e dizer "três partes, com tempo aproximado igual entre as duas primeiras, e a última é demo ao vivo". Em 20s a turma sabe pra onde a próxima hora vai.

Esse slide existe pra REDUZIR ansiedade da audiência — ninguém gosta de palestra que parece infinita sem mapa.

Tempo: 30s.
-->

---
layout: section
background: /images/transition-act-1.png
class: text-white
---

<div class="absolute inset-0 bg-black/55"></div>

<div class="relative z-10">

# O problema

<div class="mt-4 text-xl opacity-70 font-serif italic">
vibecoding, entropia, ball of mud
</div>

</div>

<!--
Divisor "O problema". Background é o porto industrial ominoso — anuncia tensão sem mostrar bagunça ainda.

Tempo: 5s. Praticamente um frame de transição.
-->

---
layout: center
class: text-center
---

<div class="flex justify-center">
<Tweet id="1886192184808149383" scale="1.6" />
</div>

<!--
Tweet do Karpathy fevereiro/2025 cunhando "vibe coding". Provavelmente todo mundo já viu.

Deixar 15-20s no ar sem comentar. O silêncio é o gancho — depois a turma fica curiosa pra ver onde a apresentação vai com isso.

Se alguém não conhece: "Karpathy, ex-OpenAI, ex-Tesla AI. Cunhou vibe coding — rodar o gerador e aceitar o que sair, sem ler o código." Não defender, não atacar. Próximo slide responde.

Tempo: 1min.
-->

---
layout: center
background: /images/vibe-coding-monitor.png
class: text-center text-white
---

<div class="absolute inset-0 bg-black/70"></div>

<div class="relative z-10">

# Vibe coding

<div class="mt-6 text-2xl font-serif italic opacity-90">
rodar o gerador, embarcar nas vibes,<br>esquecer que o código existe.
</div>

<v-click>

<div class="mt-10 text-base opacity-85 max-w-2xl mx-auto">
Funciona pra throwaway. <strong>Em código que precisa durar, a entropia se acumula — cada mudança nova fica mais cara que a anterior.</strong>
</div>

</v-click>

</div>

<!--
Slide nasce do tweet anterior. Cunhar vibecoding como termo — sem critério arquitetural, código vira lottery.

Não exagerar a crítica. Vibecoding TEM lugar: protótipos, exploração, code-throwaway. O problema é tratá-lo como método de produção.

A v-click suaviza: "funciona pra X, não funciona pra Y". Isso prepara o spec-driven (próximo slide) como TENTATIVA mais séria de produção.

Tempo: 45s.
-->

---

# Tentativa de solução: spec-driven

Em vez de só falar com o LLM, **escrever uma spec primeiro**. Tratar markdown como input formal, código como output re-gerável.

<div class="mt-4 flex justify-center">
<img :src="'/images/spec-driven-flow.png'" class="max-h-64 rounded-lg shadow-lg" alt="Intent → Spec.md → LLM → Code, com loop iterate" />
</div>

<v-click>

<div class="mt-3 text-center text-sm">
Iteração: edita a spec, lê o output, melhora a spec, regera. <strong>LLM como máquina de compilação.</strong>
</div>

</v-click>

<!--
Audiência técnica já usa Claude Code/Cursor — não precisa explicar o que é LLM. O que precisa explicar é o FRAMING específico do spec-driven dev: o markdown como input primário, o código como output recompilável.

Importante destacar que vibecoding NÃO é spec-driven sem disciplina — é spec-driven sem leitura do output. A diferença é o feedback loop arquitetural.

Tempo: 1min30. O v-click entra depois da explicação do diagrama.
-->

---

# Spec-driven sem critério → mesmo destino

Mesma função, três rodadas de "edita a spec, regera tudo". Sem ler o output.

````md magic-move {lines: true}
```ts {*|all}
// v1 — primeiro prompt: claro, tipado, pequeno
function applyDiscount(cart: Cart, code: string): Cart {
  const discount = lookupDiscount(code)
  if (!discount) return cart
  return cart.applyDiscount(discount)
}
```

```ts {*|3,5-9}
// v2 — "agora aceita também um modo force"
function applyDiscount(cart: Cart, code: string, opts?: { force?: boolean }): Cart {
  const discount = lookupDiscount(code)
  if (!discount && !opts?.force) return cart
  if (opts?.force) {
    return cart.applyDiscount({ percent: 0, code })
  }
  return cart.applyDiscount(discount!)
}
```

```ts {*|2,4-7,11-17}
// v3 — "ah, e tem que cair pra um fallback se der erro"
function applyDiscount(cart: any, code: string, opts: any = {}): any {
  let discount = lookupDiscount(code)
  if (!discount) {
    discount = opts.fallbackDiscount ?? null
  }
  if (!discount && opts.force) {
    discount = { percent: 0, code, _forced: true }
  }
  try {
    if (cart && cart.applyDiscount) {
      return cart.applyDiscount(discount)
    }
    return { ...cart, discount }
  } catch (e) {
    console.error("discount failed", e)
    return cart
  }
}
```
````

<div class="absolute bottom-8 right-12 flex flex-col gap-1.5 text-xs">
<EntropyMeter :value="15" label="v1" />
<EntropyMeter :value="55" label="v2" />
<EntropyMeter :value="92" label="v3" />
</div>

<!--
Este é o slide-experimento do Ato 1. Magic-move morfa entre as 3 versões a cada click.

Framing: spec-driven SEM disciplina arquitetural produz o mesmo resultado que vibe coding. A spec evolui (mais requisitos, mais edge cases), o LLM regera, ninguém lê — e a entropia se acumula no output.

V1: limpa, tipada, intent claro.
V2: opcional + branching duplicado. O agente "obedeceu" a spec ampliada sem refatorar.
V3: tipos viraram `any`, try/catch engole erro, console.error, fallback dentro de fallback. Funciona — passa nos testes felizes — mas qualquer mudança futura vai dobrar a complexidade.

Cada click avança uma versão. Pausar e perguntar: "vocês usariam essa v3 em produção?". A turma vai rir do `console.error`. Aproveitar.

A função é sintética mas o padrão é universal: ramificação que cresce, tipos que afrouxam, errors engolidos. Cada iteração da spec soa razoável isoladamente.

Tempo: 2min. Não acelerar.
-->

---
layout: image-right
image: /images/ball-of-mud.png
class: text-center
---

<div class="h-full flex flex-col justify-center items-center">

# O que sobra ao fim?

<div class="mt-12 text-3xl italic font-serif opacity-80">
"Garbage at the end."
</div>

</div>

<!--
A imagem ball-of-mud à direita ancora visualmente o conceito. Não vale comentar o texto — deixar a frase no ar, deixar o olho da turma percorrer a imagem.

Tempo: 30s. Slide de respiro depois da cascata. Próximo é o pivô.
-->

---
layout: statement
---

# Como conserto o compilador?

<div v-click class="mt-8 text-xl opacity-80">
Se o LLM é um compilador, então: <strong>explica pra ele, em inglês, o que é bom código.</strong>
</div>

<!--
Setup pra dissensão. A pergunta é a do Matt: "como conserto o compilador?".

A resposta padrão (slide com v-click) é: ensina o LLM o que é código bom. Toda a infraestrutura de skills/system prompts/CONTEXT.md/cursorrules é a mesma resposta variante.

Esse slide é a ponte. Próximo slide é onde EU discordo do framing.

Tempo: 1min.
-->

---
layout: image-right
image: /images/architects-table.png
---

# O custo migrou de lugar

Código de **criação** ficou barato — quase commodity.

<v-clicks>

O custo migrou pra três lugares:

- **alinhamento** — entender o que se quer
- **design** — decidir as fronteiras
- **manutenção** — mudar sem quebrar

Bad code não ficou *mais* caro. Os *outros custos* é que ficaram visíveis.

<div class="mt-10 text-2xl">
Arquitetura voltou a ser <span class="border-b-4 border-amber-600">decisiva</span>.
</div>

</v-clicks>

<!--
Slide-chave do Ato 1. SUA voz, não reportagem de ninguém.

Abre afirmando: código de criação ficou barato. A turma técnica concorda — é o que eles vivem.

Os três lugares: alinhamento, design, manutenção. Distinguir cada um com um exemplo curto na fala (não nos slides):
- alinhamento: prompt vago → output errado
- design: agente sem fronteiras → módulos misturados
- manutenção: mudar uma função → quebrar três

A frase tese — "arquitetura voltou a ser decisiva" — é sua. Pausar antes de dizer. Carregar peso.

Tempo: 2min. O slide mais lento do Ato 1.
-->

---
layout: quote
class: text-center
---

# "Every change without thought makes the system worse."

<div class="mt-6 text-right text-base opacity-70">
— David Thomas &amp; Andrew Hunt, <em>The Pragmatic Programmer</em>
</div>

<div class="mt-12 text-sm opacity-60 italic">
Software entropy. A IA não inventou — acelerou.
</div>

<!--
Hunt & Thomas. Cunhar o termo "software entropy" agora — ele volta no fechamento da palestra.

A linha de baixo é a única coisa que você ADICIONA verbalmente: distinguir software entropy (clássica) da entropia acelerada (sob IA). Mesmo fenômeno, throughput diferente.

Tempo: 45s.
-->

---
layout: quote
class: text-center
---

# "A haphazardly structured, sprawling, sloppy, duct-tape-and-baling-wire, spaghetti-code jungle."

<div class="mt-6 text-right text-base opacity-70">
— Brian Foote &amp; Joseph Yoder, <em>Big Ball of Mud</em>, 1997
</div>

<div class="mt-12 text-sm opacity-60 italic">
O estado-de-falha. Não é arquitetura — é a ausência dela, sustentada por hábito.
</div>

<!--
Último slide do Ato 1. Cunhar "ball of mud" como o termo final do vocabulário.

A frase do Foote & Yoder é deliciosamente específica — duct-tape-and-baling-wire. Deixar respirar. Não traduzir.

Sem handoff explícito ao Ato 2 — a transição é a próxima mudança de slide. O Ato 2 abre por conta própria com Brooks.

Tempo: 45s. Fim do Ato 1 (~12min totais).
-->

---
layout: section
background: /images/transition-act-2.png
class: text-white
---

<div class="absolute inset-0 bg-black/55"></div>

<div class="relative z-10">

# A resposta arquitetural

<div class="mt-4 text-xl opacity-70 font-serif italic">
4 falhas previsíveis, 5 contramedidas
</div>

</div>

<!--
Divisor "A resposta arquitetural". Background é o estaleiro ordenado — anuncia disciplina, planejamento, construção metódica.

Tempo: 5s.
-->

---
layout: quote
class: text-center
---

# "Conceptual integrity is the most important consideration in system design."

<div class="mt-6 text-right text-base opacity-70">
— Fred Brooks, <em>The Mythical Man-Month</em>
</div>

<div class="mt-12 text-sm opacity-60 italic">
Em <em>The Design of Design</em>, Brooks chama essa integridade de <strong>Design Concept</strong>: a teoria invisível compartilhada por todo mundo que projeta.
</div>

<!--
Brooks abre o Ato 2. O Design Concept é o conceito-âncora — toda skill de alinhamento (grill-me, grill-with-docs) existe pra forçar essa teoria invisível a ficar explícita.

Não enrolar a definição. A linha de baixo já carrega o peso.

Tempo: 1min.
-->

---
layout: statement
---

# Quatro falhas previsíveis

<div v-click class="mt-8 text-xl opacity-80">
O agente quebra arquitetura por motivos repetidos. Skills atacam cada motivo na raiz.
</div>

<!--
A virada do Ato 2. Em vez de listar skills, vou organizá-las por FALHA do agente — porque cada skill existe pra resistir a uma falha conhecida.

As 4 falhas: desalinhamento, esquecimento entre sessões, escopo gigante, código não-funcional. Mais uma 4.5 transversal (degradação arquitetural) que vai abrir o deep-dive.

A turma técnica vai reconhecer cada falha porque já viveu.

Tempo: 45s.
-->

---

# Falha 1 — Desalinhamento

O agente entrega algo que não é o que você queria. Não porque é burro — porque vocês nunca alinharam.

<div class="mt-6 grid grid-cols-2 gap-6">

<div>

> "No-one knows exactly what they want."

<div class="text-right text-sm opacity-70 mt-2">
— David Thomas &amp; Andrew Hunt, <em>The Pragmatic Programmer</em>
</div>

<div class="mt-4 text-sm opacity-80">
Mesma falha de software clássico, agora com agente. O fix é o de sempre: <strong>obrigar a conversa ANTES do código</strong>.
</div>

</div>

<div>

**Skills que atacam**

<div class="mt-3 space-y-2">
<SkillCard name="/grill-me" description="Insiste, desambigua, puxa cada termo até ficar claro." />
<SkillCard name="/grill-with-docs" description="Mesmo, mas referenciado ao CONTEXT.md e ADRs existentes — gera ADRs ao longo do caminho." />
</div>

</div>

</div>

<!--
Falha 1. Misalignment. A frase do Hunt & Thomas é DA literatura clássica — não inventaram um problema novo, só ressurge sob agente.

O ponto: agente não é "burro", é desalinhado. Mesma falha que sempre existiu entre dev e cliente — só agora o cliente sou eu e o dev é o LLM.

Skills: /grill-me e /grill-with-docs. A segunda também cuida de ADRs que surgem no caminho — vou voltar a ela em vários momentos.

Tempo: 2min.
-->

---

# Por dentro do /grill-with-docs

<div class="mt-4 grid grid-cols-2 gap-10">

<div>

<div class="section-eyebrow">1 · entendimento compartilhado</div>

<blockquote class="quote">
"Interview me <em>relentlessly</em> about every aspect of this plan until we reach a shared understanding. Walk down each branch of the design tree, resolving dependencies between decisions one-by-one."
</blockquote>

<ul class="tight mt-4">
  <li>pergunta uma de cada vez, sempre com recomendação</li>
  <li>se a resposta tá no código, <strong>lê o código</strong> em vez de perguntar</li>
  <li>desambigua termo vago, propõe o canônico</li>
  <li>stress-testa relações com cenários concretos</li>
</ul>

</div>

<div>

<div class="section-eyebrow">2 · CONTEXT.md &amp; ADRs, <em>inline</em></div>

Conforme cada termo se resolve, atualiza <code>CONTEXT.md</code> <strong>ao vivo</strong> — sem batch no fim.

<div class="mt-4 text-sm">ADR só nasce se a decisão é:</div>

<ul class="tight crit mt-2">
  <li><strong>hard to reverse</strong></li>
  <li><strong>surprising without context</strong></li>
  <li>resultado de <strong>real trade-off</strong></li>
</ul>

<div class="mt-3 text-xs opacity-70 italic">
Os três, ou é ruído. Esta apresentação foi feita assim — CONTEXT.md no repo, evoluído por grilling.
</div>

</div>

</div>

<style scoped>
.section-eyebrow {
  font-family: 'JetBrains Mono', ui-monospace, monospace;
  font-size: 0.62rem;
  text-transform: uppercase;
  letter-spacing: 0.18em;
  color: #fbbf24;
  opacity: 0.85;
  margin-bottom: 0.85rem;
}
.quote {
  font-family: 'Fraunces', serif;
  font-size: 0.92rem;
  line-height: 1.45;
  font-style: italic;
  border-left: 2px solid rgba(251, 191, 36, 0.35);
  padding-left: 0.9rem;
  margin: 0;
  opacity: 0.88;
}
ul.tight {
  font-size: 0.78rem;
  line-height: 1.5;
  list-style: none;
  padding-left: 0;
  margin: 0;
}
ul.tight li {
  padding-left: 0.9rem;
  position: relative;
  margin-bottom: 0.4rem;
  opacity: 0.78;
}
ul.tight li::before {
  content: "·";
  position: absolute;
  left: 0.2rem;
  color: #fbbf24;
  font-weight: 700;
}
ul.crit li::before {
  content: "✓";
  font-size: 0.7rem;
  color: #fbbf24;
}
</style>

<!--
Slide pra mostrar O QUE a skill faz por dentro — não só o nome.

Esquerda: o coração — a pergunta-mãe da skill (relentlessly + design tree). Mais 4 táticas operacionais que a skill aplica.

Direita: a saída material — CONTEXT.md vivendo em tempo real, e a heurística dos 3 critérios pra ADR.

Esse slide é o que diferencia /grill-with-docs de "uma sessão de perguntas qualquer". A pirueta meta: esta palestra foi construída assim.

Tempo: 2min.
-->

---

# Falha 2 — Verbosidade

O agente usa vinte palavras onde uma resolveria. Inventa termo novo a cada sessão. Queima contexto sem entregar densidade.

<div class="mt-6 grid grid-cols-2 gap-6">

<div>

> "With a ubiquitous language, conversations among developers and expressions of the code are all derived from the same domain model."

<div class="text-right text-sm opacity-70 mt-2">
— Eric Evans, <em>Domain-Driven Design</em> (2003)
</div>

<div class="mt-4 text-sm opacity-80">
DDD ensinou em 2003 pro time humano. <strong>CONTEXT.md</strong> aplica a mesma ideia ao leitor novo — o agente.
</div>

</div>

<div>

**O artefato + skill que atacam**

<div class="mt-3 space-y-2">
<SkillCard name="CONTEXT.md" description="Glossário versionado. Lido a cada sessão. É o Ubiquitous Language do projeto pra agentes." />
<SkillCard name="/grill-with-docs" description="Mesmo grilling da Falha 1 — e atualiza CONTEXT.md inline conforme termos novos aparecem." />
</div>

<div class="mt-3 text-xs opacity-60 italic">
Esta apresentação tem um CONTEXT.md, construído por grilling.
</div>

</div>

</div>

<!--
Falha 2. Matt frame isso explicitamente como verbosity — agente joga muito token em coisas que um vocabulário compartilhado resolveria.

Antes/depois do CONTEXT.md (exemplo do Matt):
- ANTES: "There's a problem when a lesson inside a section of a course is made 'real' (i.e. given a spot in the file system)"
- DEPOIS: "There's a problem with the materialization cascade"

Mesma ideia, fração dos tokens. E o código que nasce daí usa o mesmo vocabulário — repo fica navegável.

A meta-pirueta: esta palestra TEM um CONTEXT.md (este aqui). Posso abrir no terminal e mostrar — é o glossário desta palestra, construído em grilling.

Tempo: 2min.
-->

---

# Falha 3 — Código não-funcional

Passa nos testes felizes, quebra em produção. Sem feedback, vibecoding com mais passos.

<div class="mt-6 grid grid-cols-2 gap-6">

<div>

> "Always take small, deliberate steps. The rate of feedback is your speed limit."

<div class="text-right text-sm opacity-70 mt-2">
— David Thomas &amp; Andrew Hunt, <em>The Pragmatic Programmer</em>
</div>

<div class="mt-4 text-sm opacity-80">
Sem teste falhando primeiro, o agente <em>alucina</em> spec a partir do código existente. O <strong>red → green → refactor</strong> é o que força a spec a virar contrato.
</div>

</div>

<div>

**Skills que atacam**

<div class="mt-3 space-y-2">
<SkillCard name="/tdd" description="Red → green → refactor. Teste falhando ANTES do código. Não negociável." />
<SkillCard name="/diagnose" description="Loop disciplinado pra bugs difíceis: reproduzir → minimizar → hipotetizar → instrumentar → corrigir." />
</div>

</div>

</div>

<!--
Falha 3. Matt cita Hunt & Thomas de novo — "rate of feedback is your speed limit". Conceito-âncora: TDD não é dogma, é controle de velocidade.

Skills: /tdd e /diagnose. Diagnose é menos óbvia mas Matt frame ela aqui — quando o código não funciona e você não sabe POR QUÊ, é loop de diagnóstico disciplinado.

Tempo: 1min30.
-->

---

# Transversal: os labels do /triage

A skill <code>/triage</code> move toda issue por um pequeno estado-máquina. **Dois desses estados** codificam literalmente a fronteira AFK / HITL.

<div class="states-row">

  <div class="state">
    <div class="badge muted">needs-triage</div>
    <div class="state-desc">maintainer ainda não avaliou</div>
  </div>

  <div class="state">
    <div class="badge muted">needs-info</div>
    <div class="state-desc">esperando reporter responder</div>
  </div>

  <div class="state highlight">
    <TriageLabel type="afk" size="md" />
    <div class="state-name">ready-for-agent</div>
    <div class="state-desc"><strong>AFK</strong> — contrato testável, agente codifica sozinho</div>
  </div>

  <div class="state highlight">
    <TriageLabel type="hitl" size="md" />
    <div class="state-name">ready-for-human</div>
    <div class="state-desc"><strong>HITL</strong> — julgamento, taste, decisão de design</div>
  </div>

  <div class="state">
    <div class="badge muted">wontfix</div>
    <div class="state-desc">vai pro <code>.out-of-scope/</code></div>
  </div>

</div>

<v-click>

<div class="mt-8 text-sm opacity-75">
Cada issue carrega UM state + UMA categoria (<code>bug</code> ou <code>enhancement</code>). Quem aplica mal essa fronteira paga em retrabalho — ou pior, em PR ruim mergeado às 3 da manhã pelo agente.
</div>

</v-click>

<style scoped>
.states-row {
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 0.65rem;
  margin-top: 1.5rem;
  align-items: stretch;
}
.state {
  padding: 0.85rem 0.7rem 0.95rem;
  background: rgba(255, 255, 255, 0.02);
  border: 1px solid rgba(255, 255, 255, 0.06);
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}
.state.highlight {
  background: rgba(255, 255, 255, 0.04);
  border-color: rgba(251, 191, 36, 0.3);
}
.badge {
  font-family: 'JetBrains Mono', ui-monospace, monospace;
  font-size: 0.65rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  padding: 0.18rem 0.45rem;
  border-radius: 0.18rem;
  display: inline-block;
  align-self: flex-start;
  background: rgba(120, 113, 108, 0.25);
  color: rgba(255, 255, 255, 0.5);
}
.state-name {
  font-family: 'JetBrains Mono', ui-monospace, monospace;
  font-size: 0.7rem;
  font-weight: 700;
  opacity: 0.92;
  letter-spacing: 0.01em;
}
.state-desc {
  font-size: 0.66rem;
  line-height: 1.4;
  opacity: 0.65;
}
.state-desc code {
  font-size: 0.95em;
  background: rgba(255, 255, 255, 0.06);
  padding: 0px 3px;
  border-radius: 2px;
}
</style>

<!--
Slide transversal. Mostra os 5 state labels reais de /triage. Os 2 do meio destacados são onde a fronteira AFK/HITL vive.

- needs-triage / needs-info / wontfix: 3 estados administrativos
- ready-for-agent (AFK): tem contrato testável, agente faz sozinho
- ready-for-human (HITL): exige julgamento

Toda issue também ganha UMA categoria (bug | enhancement). A skill cuida de mover entre estados.

Voltamos a esses labels no Ato 3, quando as 5 issues geradas a partir da #46 do Gambi forem classificadas.

Tempo: 1min30.
-->

---

# Falha 4 — Ball of Mud

Cada commit deixa o codebase um pouco mais difícil de mudar. Multiplique pela velocidade do agente.

<div class="mt-6 grid grid-cols-2 gap-6">

<div>

> "Invest in the design of the system <em>every day</em>."

<div class="text-right text-sm opacity-70 mt-2">
— Kent Beck, <em>Extreme Programming Explained</em>
</div>

<div class="mt-5">

> "The best modules are deep. They allow a lot of functionality to be accessed through a simple interface."

<div class="text-right text-sm opacity-70 mt-2">
— John Ousterhout, <em>A Philosophy of Software Design</em>
</div>

</div>

</div>

<div>

**Skills que atacam**

<div class="mt-3 space-y-2">
<SkillCard name="/to-prd" description="Antes de virar PRD, te quizza sobre QUAIS módulos a feature vai tocar." />
<SkillCard name="/zoom-out" description="Pede pro agente explicar um trecho no contexto do sistema inteiro — não só do arquivo." />
<SkillCard name="/improve-codebase-architecture" description="Reescaneia o codebase em busca de deepening, acoplamento, seams perdidos. Deep-dive a seguir." />
</div>

</div>

</div>

<!--
Falha 4. Matt cita Kent Beck E Ousterhout — investir em design DIÁRIO, e a definição de "deep module". A IA acelera entropia; a contramedida é tocar o design TODO DIA, não em sprints arquiteturais.

Skills: /to-prd força você a pensar em módulos ANTES de criar a tarefa. /zoom-out tira o agente do tunnel-vision de arquivo único. /improve-codebase-architecture é a varredura terapêutica — abre o deep-dive nos próximos slides.

Tempo: 2min.
-->

---

# /improve-codebase-architecture

<div class="grid grid-cols-2 gap-8 items-center mt-2">

<div>

A skill que percorre o codebase atrás de quatro coisas:

- **módulos rasos** que vazam complexidade
- **acoplamentos sutis** entre contextos
- **seams** que poderiam ser testados mas não são
- **navegabilidade** quebrada pro próximo agente

Não refatora. **Propõe.** A decisão volta pro humano — e vira ADR se for relevante.

Os próximos slides desempacotam o vocabulário de Ousterhout e Feathers em que a skill se apoia.

</div>

<div class="flex justify-center">

<SketchModule />

</div>

</div>

<!--
Slide intro do deep-dive. Sem catedral — substituída por diagrama Module em estilo whiteboard.

A turma técnica reconhece o vocabulário de imediato (Ousterhout). O diagrama existe pra ANCORAR — todos os próximos slides vão referir a Interface vs Implementation.

Os 4 bullets na esquerda mapeiam pras 4 heurísticas operacionais (a 5ª, AI-navigability, fica como bônus). Sem precisar listar como "1, 2, 3, 4" — fluxo natural.

Tempo: 2min.
-->

---

# Deepening: módulos profundos > rasos

<div class="grid grid-cols-2 gap-8 mt-4">

<div>

**Deep module:** interface pequena, implementação rica.
Caller aprende pouco, ganha muito.

**Shallow module:** interface enorme, implementação fina.
Caller aprende tudo e ganha quase nada.

A skill busca **interfaces que vazam complexidade** — sinais de raso disfarçado de profundo.

<div class="mt-3 text-xs opacity-70 italic">
Ousterhout, <em>A Philosophy of Software Design</em> — depth, locality, leverage. Conceitos de 2018, raízes em 1972.
</div>

</div>

<div class="flex flex-col items-center justify-center gap-6">

<SketchDepth />

<SketchLeverage />

</div>

</div>

<!--
Heurísticas 1 e 3 combinadas — deepening + locality/leverage. Os dois conceitos andam juntos: módulo profundo dá locality pro mantenedor e leverage pro caller.

Diagrama de cima: deep vs shallow side-by-side. O retângulo alto e estreito tem MUITA implementação (área) com POUCA interface (linha horizontal pequena). O retângulo baixo e largo tem o inverso.

Diagrama de baixo: o mesmo módulo deep, com 2 setas — uma apontando "Locality" (visão do mantenedor: mudanças ficam ali), outra "Leverage" (visão do caller: muito poder por pouco custo).

Tempo: 2min30.
-->

---

# Seams + Adapters: a base do testável

<div class="grid grid-cols-2 gap-6 mt-4">

<div>

**Seam** — o lugar onde a interface mora. Onde você consegue cortar a dependência sem editar tudo ao redor.

**Adapter** — algo concreto que satisfaz a interface no seam. Um real e um fake podem ser intercambiáveis ali.

A skill busca **pontos que poderiam ser testados isoladamente — mas não são** porque a dependência foi grudada direto.

<div class="mt-3 text-xs opacity-70 italic">
Michael Feathers, <em>Working Effectively with Legacy Code</em> — seam é o vocabulário pra falar de testabilidade sem mexer no design grande.
</div>

</div>

<div class="flex flex-col items-center gap-4">

<SketchSeam />

<div class="text-xs opacity-70 text-center max-w-xs">
Linhas pontilhadas = seams. Real e fake são <em>adapters</em> intercambiáveis ali.
</div>

</div>

</div>

<!--
Heurística 4 — testable seams. O vocabulário do Feathers.

Diagrama: clássico Clock / Fake Clock → App, com linhas pontilhadas azuis marcando os seams (pontos onde dá pra trocar a dependência sem mexer no App).

Estilo idêntico ao tldraw do video do Matt — propositalmente. A turma técnica que conhece Cursor/Claude Code provavelmente já viu esse vocabulário; aqui só o reapresenta no contexto da skill.

Tempo: 2min.
-->

---

# As 5 heurísticas, lado a lado

Mesmas ferramentas — agora numeradas para o relatório.

<div class="mt-4 grid grid-cols-2 gap-3">

<div class="heuristic">
  <div class="num">1</div>
  <div>
    <div class="title">Deepening opportunities</div>
    <div class="sub">Ousterhout · interface pequena, implementação rica. Busca o oposto.</div>
  </div>
</div>

<div class="heuristic">
  <div class="num">2</div>
  <div>
    <div class="title">Tightly-coupled modules</div>
    <div class="sub">DDD · bounded context violado. Busca módulos que se falam.</div>
  </div>
</div>

<div class="heuristic">
  <div class="num">3</div>
  <div>
    <div class="title">Locality &amp; Leverage</div>
    <div class="sub">Mantenedor concentra mudanças. Caller obtém poder. Busca features espalhadas.</div>
  </div>
</div>

<div class="heuristic">
  <div class="num">4</div>
  <div>
    <div class="title">Testable seams</div>
    <div class="sub">Feathers · onde a interface vive. Busca pontos isoláveis que não são isolados.</div>
  </div>
</div>

<div class="heuristic accent col-span-2">
  <div class="num">5</div>
  <div>
    <div class="title">AI-navigability</div>
    <div class="sub">A única "moderna": domain language explícita, ADRs presentes, CONTEXT.md atualizado. Busca codebases onde o próximo agente vai se perder.</div>
  </div>
</div>

</div>

<style>
.heuristic {
  display: flex;
  gap: 0.7rem;
  padding: 0.5rem 0.7rem;
  border-left: 3px solid rgba(180, 180, 180, 0.5);
  background: rgba(255, 255, 255, 0.04);
  border-radius: 0.3rem;
}
.heuristic.accent {
  border-left-color: #d97706;
  background: linear-gradient(135deg, rgba(251, 191, 36, 0.10), rgba(217, 119, 6, 0.02));
}
.heuristic .num {
  font-family: 'Caveat', cursive;
  font-size: 1.8rem;
  font-weight: 700;
  line-height: 1;
  opacity: 0.45;
  min-width: 1.5rem;
}
.heuristic.accent .num { color: #fbbf24; opacity: 0.9; }
.heuristic .title { font-weight: 600; font-size: 0.85rem; }
.heuristic .sub { font-size: 0.7rem; opacity: 0.7; margin-top: 0.15rem; line-height: 1.35; }
</style>

<!--
Consolidação. As 5 heurísticas mapeadas: 1 e 3 vimos no slide Deepening; 4 vimos no slide Seams; 2 e 5 só apresentadas aqui.

A 5 destacada em amber porque é a única que NÃO vem de literatura clássica — é a heurística "moderna" da skill.

Tempo: 1min30.
-->

---

# A saída se parece com isto

```md
## Deepening opportunities

### `apps/hub/src/lib/observability/events.ts`
Interface `RequestEvent` aceita 9 campos opcionais.
→ Sugestão: introduzir RequestEventBuilder com 3 variantes (start, complete, error).
   Interface menor, implementação fica rica.

## Tightly-coupled modules

### `apps/hub/src/lib/llm/proxy.ts` ↔ `apps/hub/src/lib/rooms/state.ts`
8 imports cruzados, 3 mutações compartilhadas.
→ Sugestão: introduzir InferenceCoordinator entre os dois.

## Testable seams

### `packages/sdk/src/client.ts:142`
Função `dispatchRequest` chama `fetch` direto.
→ Sugestão: aceitar `fetcher` injetado. Abre seam pra contract test.
```

<v-click>

<div class="mt-6 text-sm opacity-70">
Cada sugestão é <strong>proposta</strong>, não imposta. Decisão volta pro humano — e vira ADR se for relevante.
</div>

</v-click>

<!--
Exemplo plausível com paths estilo Gambi. Saída é estruturada por heurística, com paths concretos, sugestões acionáveis.

Crucial: a skill NÃO refatora sozinha. Ela PROPÕE. A decisão arquitetural fica com o humano — e quando vira decisão dura, vira ADR. Loop fechado entre falha 4.5 e falha 2.

Tempo: 2min.
-->

---
layout: quote
background: /images/cathedral-restoration.png
class: text-center text-white
---

<div class="absolute inset-0 bg-black/72"></div>

<div class="relative z-10">

# Anti-veneno arquitetural

<div class="mt-8 text-lg opacity-85 italic">
Lembra do <em>duct-tape-and-baling-wire spaghetti-code jungle</em>?
</div>

<v-click>

<div class="mt-8 text-base opacity-90">
A skill ataca essa entropia <strong>retroativamente</strong>:
encontra os deepening que ninguém viu,
propõe sem impor,
deixa humano + ADR decidirem.
</div>

</v-click>

</div>

<!--
Fechamento do Ato 2. Callback explícito ao Foote & Yoder do slide 10 do Ato 1.

A skill não é só preventiva — é remediativa. Reconhece que já tem codebase assim e oferece um vetor concreto de saída.

"Anti-veneno arquitetural" — deixar no ar. Próximo slide é Ato 3 (live demo).

Tempo: 1min. Fim do Ato 2 (~16min totais).
-->

---
layout: section
background: /images/transition-act-3.png
class: text-white
---

<div class="absolute inset-0 bg-black/55"></div>

<div class="relative z-10">

# Em código vivo

<div class="mt-4 text-xl opacity-70 font-serif italic">
do design ambíguo ao trabalho executável
</div>

</div>

<!--
Divisor "Em código vivo". Background é a oficina warm-lit com artesão — anuncia trabalho real, mãos na massa.

Tempo: 5s.
-->

---

# O caso: uma ideia em conversa

<div class="grid grid-cols-2 gap-6 mt-4">

<div>

**Gambi** — local-first OpenAI-compatible LLM sharing.

- Two-plane architecture (management / inference)
- Monorepo Bun + Turborepo
- Já pratica: `CONTEXT.md`, `AGENTS.md`, `skills-lock.json`

<div class="mt-4 text-xs opacity-60">
github.com/arthurbm/gambi
</div>

<div class="mt-6 text-sm opacity-75 italic">
Nada de issue escrita ainda. Só uma ideia que ronda há uns dias.
</div>

</div>

<div class="idea-card">

<div class="idea-eyebrow">
  <span class="dot"></span>
  ideia em conversa
</div>

<div class="idea-seed">
"Tô pensando em adicionar uma fila quando os participants ficam ocupados — em vez de rejeitar a request de cara."
</div>

<div class="idea-rule"></div>

<div class="idea-tease">
Tem coisa escondida aí. Vou deixar a skill puxar.
</div>

</div>

<style>
.idea-card {
  padding: 1.1rem 1.25rem 1.2rem;
  background: rgba(255, 255, 255, 0.025);
  border: 1px solid rgba(255, 255, 255, 0.08);
}
.idea-eyebrow {
  font-family: 'JetBrains Mono', ui-monospace, monospace;
  font-size: 0.62rem;
  text-transform: uppercase;
  letter-spacing: 0.18em;
  color: #fbbf24;
  opacity: 0.9;
  display: flex;
  align-items: center;
  gap: 0.45rem;
  margin-bottom: 0.85rem;
}
.idea-eyebrow .dot {
  width: 0.4rem;
  height: 0.4rem;
  background: #fbbf24;
  border-radius: 50%;
  flex-shrink: 0;
}
.idea-seed {
  font-family: 'Fraunces', serif;
  font-size: 0.98rem;
  font-weight: 400;
  font-style: italic;
  line-height: 1.4;
  margin-bottom: 0.85rem;
  opacity: 0.92;
}
.idea-rule {
  width: 1.8rem;
  height: 1px;
  background: rgba(255, 255, 255, 0.25);
  margin-bottom: 0.7rem;
}
.idea-tease {
  font-family: 'JetBrains Mono', monospace;
  font-size: 0.7rem;
  letter-spacing: 0.04em;
  opacity: 0.55;
  font-style: italic;
}
.idea-card code {
  font-family: 'JetBrains Mono', monospace;
  font-size: 0.85em;
  background: rgba(251, 191, 36, 0.12);
  padding: 1px 5px;
  border-radius: 2px;
}
</style>

</div>

<!--
Setup do demo. Gambi NÃO é caso ruim — é codebase saudável, com CONTEXT.md, ADRs, skills-lock. Demonstro o fluxo num projeto que já pratica o que prego.

A ideia é DELIBERADAMENTE crua — uma frase que eu diria pra um colega no café. Não cito `PARTICIPANT_BUSY`, não escolho escopo, não estruturo perguntas. Isso tudo é trabalho do grilling — se eu já chegasse pronto, a demo perde o ponto.

Mentalmente eu já sei (do código `packages/core/src/hub.ts`) que hoje o hub rejeita com `PARTICIPANT_BUSY`. Mas isso a SKILL vai descobrir e me mostrar — não eu pra ela.

A demo prova que essa frase vaga vira 5 issues escopadas + ADRs + PRD em ~8min.

Tempo: 1min30.
-->

---

# O fluxo que vamos rodar

<div class="flex justify-center mt-2">

```mermaid {scale: 0.55, theme: 'base', themeVariables: { 'background': 'transparent', 'fontFamily': 'inherit' }}
flowchart TB
  Conv["Conversa<br/>humano + Claude"] --> G["/grill-with-docs"]
  G --> P["/to-prd"]
  P --> I["/to-issues"]
  I --> H["/handoff"]
  G -.-> CTX["CONTEXT.md + ADRs"]
  P -.-> PRD["PRD no tracker"]
  I -.-> Issues["issues escopadas<br/>labels AFK / HITL"]
  H -.-> Next["próxima sessão<br/>humano ou agente AFK"]
  classDef skill fill:#fbbf24,stroke:#92400e,stroke-width:2px,color:#1c1917,font-weight:600
  classDef artifact fill:#f5f5f4,stroke:#a8a29e,stroke-width:1px,color:#44403c
  classDef entry fill:#e7e5e4,stroke:#78716c,stroke-width:1.5px,color:#1c1917
  class G,P,I,H skill
  class CTX,PRD,Issues,Next artifact
  class Conv entry
  linkStyle 0,1,2,3 stroke:#92400e,stroke-width:2.5px
  linkStyle 4,5,6,7 stroke:#a8a29e,stroke-width:1.5px,stroke-dasharray:4 3
```

</div>

<!--
Mapa do que vai acontecer nos próximos 4 slides. As 4 skills em amarelo são os 4 momentos da demo. Cada um produz um artefato concreto (CONTEXT.md, ADR, PRD, issues, handoff doc).

Se a turma se perder durante a demo, esse slide é o "voltei" — basta apontar onde estamos.

Tempo: 45s.
-->

---

# Passo 1 — /grill-with-docs

<div class="absolute top-8 right-8 text-xs uppercase tracking-widest opacity-40">
demo · passo 1 de 4
</div>

A skill lê o CONTEXT.md + ADRs do Gambi, parte da **mesma frase do slide anterior**, e começa a puxar.

```bash
$ /grill-with-docs tô pensando em adicionar uma fila quando os participants ficam ocupados — em vez de rejeitar a request de cara
```

**O que vou destacar ao vivo:**

- ela **não pergunta passivamente** — ela puxa decisões com recomendação
- ela **propõe ADRs** quando uma pergunta bate no triplo critério (escopo da fila é o candidato óbvio)
- ela **atualiza CONTEXT.md inline** ao resolver termos novos (*queue scope*, *queue policy*)

<!--
Fallback screenshot comentado — não vai dar tempo de produzir antes da apresentação.
Se mudar de ideia, descomentar este bloco:

<div class="mt-4 p-3 border-2 border-dashed border-stone-400 rounded text-xs opacity-70 text-center font-mono">
[ screenshot do grill-with-docs em ação — fallback ]
</div>
-->

<!--
Demo ao vivo. O prompt é literalmente a mesma frase do slide "O caso" — sem termos técnicos, sem perguntas pré-formuladas. A skill que vai puxar tudo.

As perguntas que devem aparecer (e que você NÃO trouxe prontas):
- fila no hub ou retry-loop no SDK?
- escopo: sala, modelo ou participante?
- hub é in-memory, fila some no restart, OK?
- eventos novos (llm.queued/dequeued) ou estender llm.request?

Pontos a destacar ao vivo (apontar com o cursor no terminal):
1. As perguntas vêm com RECOMENDAÇÃO — não é entrevista neutra, é design review. "Vou sugerir fila no hub porque X, Y, Z."
2. A pergunta sobre ESCOPO DA FILA bate nos 3 critérios — irreversível, surprising sem contexto, trade-off real. ADR nasce ali, mostro acontecendo.
3. Termos como "queue policy" e "queue scope" só aparecem AGORA — vão pro CONTEXT.md AO RESOLVER, não no final. Abro o arquivo antes/depois.

Tempo: 2min30. Slide mais longo da demo.
-->

---

# Passo 2 — /to-prd

<div class="absolute top-8 right-8 text-xs uppercase tracking-widest opacity-40">
demo · passo 2 de 4
</div>

Conversa do grilling vira PRD estruturado.

```bash
$ /to-prd
```

**O que sai:**

- Goal, Non-goals, Scope (tudo refinado no grilling)
- Decisões já tomadas linkadas aos ADRs
- Deliverables como contratos testáveis
- Publica no tracker (GitHub) como issue raiz

<!--
Fallback screenshot comentado — não vai dar tempo de produzir.
Se mudar de ideia, descomentar:

<div class="mt-4 p-3 border-2 border-dashed border-stone-400 rounded text-xs opacity-70 text-center font-mono">
[ screenshot do PRD gerado no GitHub — fallback ]
</div>
-->

<!--
A skill traduz o estado do grilling em um documento estruturado. Não escreve de cabeça — usa o que JÁ FOI decidido.

Importante: o PRD não é um doc burocrático. É o contrato que as próximas skills vão consumir. Decisões dos ADRs aparecem como referências, não duplicadas.

Tempo: 1min30.
-->

---

# Passo 3 — /to-issues

<div class="absolute top-8 right-8 text-xs uppercase tracking-widest opacity-40">
demo · passo 3 de 4
</div>

PRD vira issues independentes — **vertical slices**.

```bash
$ /to-issues
```

<div class="mt-4 grid grid-cols-2 gap-3 text-xs">

<TriageCard type="hitl" size="sm">
  <TriageLabel type="hitl" />
  <span class="ml-2 font-semibold">Definir escopo da fila (ADR)</span>
  <div class="opacity-60 mt-1">sala vs modelo vs participante</div>
</TriageCard>

<TriageCard type="hitl" size="sm">
  <TriageLabel type="hitl" />
  <span class="ml-2 font-semibold">Atualizar contrato do inference plane + semantics SDK</span>
  <div class="opacity-60 mt-1">wait/cancel — quebra OpenAI compat?</div>
</TriageCard>

<TriageCard type="afk" size="sm">
  <TriageLabel type="afk" />
  <span class="ml-2 font-semibold">Schema: <code>room.defaults.queue</code></span>
  <div class="opacity-60 mt-1">depth + timeout policy em <code>types.ts</code></div>
</TriageCard>

<TriageCard type="afk" size="sm">
  <TriageLabel type="afk" />
  <span class="ml-2 font-semibold">FIFO em-memory no <code>hub.ts</code></span>
  <div class="opacity-60 mt-1">substitui o reject <code>PARTICIPANT_BUSY</code></div>
</TriageCard>

<TriageCard type="afk" size="sm" class="col-span-2">
  <TriageLabel type="afk" />
  <span class="ml-2 font-semibold">Eventos SSE: <code>llm.queued</code> · <code>llm.dequeued</code> + <code>queuedMs</code> em <code>llm.complete</code></span>
  <div class="opacity-60 mt-1">propagação mecânica pela TUI</div>
</TriageCard>

</div>

<!--
A fronteira AFK / HITL no concreto. Note o padrão:
- AFK = contratos pequenos com testes claros
- HITL = decisão de design que pede julgamento

A skill /triage SUGERE o label, mas eu reviso. O mix de AFK e HITL é caso-a-caso — depende de quanto contrato cabe num teste.

Tempo: 1min30.
-->

---

# Passo 4 — /handoff

<div class="absolute top-8 right-8 text-xs uppercase tracking-widest opacity-40">
demo · passo 4 de 4
</div>

A sessão termina. Mas o trabalho não.

```bash
$ /handoff
```

**Produz um documento que comprime tudo que importa:**

- estado atual + decisões já tomadas
- próxima ação concreta
- links pra CONTEXT.md, ADRs, PRD, issues

<v-click>

<div class="mt-6 grid grid-cols-2 gap-4">

<TriageCard type="afk" size="md" class="text-sm">
  <TriageLabel type="afk" />
  <div class="mt-2"><strong>"Schema da fila + FIFO no hub"</strong> → fila do agente noturno</div>
</TriageCard>

<TriageCard type="hitl" size="md" class="text-sm">
  <TriageLabel type="hitl" />
  <div class="mt-2"><strong>"Escopo da fila + contrato do plano"</strong> → fica na minha fila amanhã de manhã</div>
</TriageCard>

</div>

</v-click>

<!--
Handoff é como o estado da sessão vira documento passável. Sem ele, a próxima sessão (você de amanhã, outro agente, outro humano) começa do zero.

A divisão final é arquitetural: AFK vão pra fila de execução automática, HITL ficam na minha fila pra discussão presencial. O agente AFK pode rodar de madrugada — quando eu olhar amanhã, o PR está aberto pronto pra review.

Tempo: 1min30.
-->

---

# O que acabou de acontecer

<div class="mt-6">

```mermaid {scale: 0.9, theme: 'base', themeVariables: { 'background': 'transparent', 'fontFamily': 'inherit' }}
flowchart LR
  I["Uma ideia<br/>numa frase"] --> Out["5 issues escopadas<br/>com labels AFK / HITL<br/>+ CONTEXT.md + ADRs + PRD + handoff doc"]
  classDef before fill:#fee2e2,stroke:#991b1b,stroke-width:2px,color:#7f1d1d,font-weight:600
  classDef after fill:#d1fae5,stroke:#065f46,stroke-width:2px,color:#064e3b,font-weight:600
  class I before
  class Out after
  linkStyle 0 stroke:#78716c,stroke-width:2.5px
```

</div>

<v-clicks>

<div class="mt-6 text-base">
Nada que arquitetura clássica não pediria: linguagem precisa, decisões registradas, escopo testável, continuidade.
</div>

<div class="mt-4 text-lg">
Só que agora <strong>o agente também é leitor</strong> — e o que era boa prática virou pré-requisito.
</div>

</v-clicks>

<!--
Recap visual. Entrada: issue grande e ambígua. Saída: issues escopadas com mix AFK/HITL + 4 artefatos arquiteturais (CONTEXT, ADRs, PRD, handoff).

A frase de fechamento — "o agente também é leitor" — é o resumo de toda a tese. Pausa antes do próximo slide.

Tempo: 1min30.
-->

---
layout: quote
class: text-center
---

# "The greatest limitation in writing software is our ability to understand the systems we are creating."

<div class="mt-6 text-right text-base opacity-70">
— John Ousterhout, <em>A Philosophy of Software Design</em>
</div>

<v-click>

<div class="mt-12 text-lg italic opacity-80">
Aceleramos a escrita. Não aceleramos o entendimento.
</div>

</v-click>

<v-click>

<div class="mt-8 text-base">
Arquitetura é onde o entendimento mora.
</div>

</v-click>

<!--
Fechamento. Ousterhout entra de novo — agora não pra definir complexidade, mas pra nomear o limite real.

A escrita acelerou (LLM cospe código). O ENTENDIMENTO não. Esse é o gap onde toda arquitetura mora — CONTEXT, ADR, PRD, handoff são todas tentativas de tornar o entendimento durável.

Última linha — "Arquitetura é onde o entendimento mora" — é a sua. Pausar. Depois: obrigado, perguntas.

Tempo: 1min30. Total apresentação: ~45min, ainda sobram 5-7min pra Q&A.
-->

---
layout: cover
background: /images/hero-cover.png
class: text-white
---

<div class="absolute inset-0 bg-black/65"></div>

<div class="relative z-10">

# Obrigado

<div class="mt-8 text-sm opacity-80">
Arthur Brito Medeiros &nbsp;·&nbsp; abm5@cin.ufpe.br<br/>
github.com/arthurbm/gambi · github.com/arthurbm
</div>

</div>

<!--
Slide simples de Q&A. Deixar contato pra quem quiser puxar conversa depois.

Esperar perguntas. Se a primeira demorar, jogar uma provocação: "qual camada vocês acham mais difícil de adotar no projeto de vocês?" — força engajamento.
-->


