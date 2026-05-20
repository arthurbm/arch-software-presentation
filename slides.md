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
class: text-center
---

# Vibe coding

<div class="mt-6 text-2xl font-serif italic opacity-80">
rodar o gerador, embarcar nas vibes,<br>esquecer que o código existe.
</div>

<v-click>

<div class="mt-10 text-base opacity-70 max-w-2xl mx-auto">
Funciona pra throwaway. <strong>Em código que precisa durar, a entropia se acumula — cada mudança nova fica mais cara que a anterior.</strong>
</div>

</v-click>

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

<div v-click class="mt-6 text-sm opacity-60">
(É o pitch implícito de skills, system prompts, CONTEXT.md, claude.md, .cursorrules — todos.)
</div>

<!--
Setup pra dissensão. A pergunta é a do Matt: "como conserto o compilador?".

A resposta padrão (slide com v-click) é: ensina o LLM o que é código bom. Toda a infraestrutura de skills/system prompts/CONTEXT.md/cursorrules é a mesma resposta variante.

Esse slide é a ponte. Próximo slide é onde EU discordo do framing.

Tempo: 1min.
-->

---
layout: default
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

O agente entrega algo que não é o que você queria. Não porque é burro — porque o **Design Concept não está compartilhado**.

<div class="mt-6 grid grid-cols-2 gap-6">

<div>

**A raiz: linguagem fragmentada.**

> "Use the model as the backbone of a language. Commit the team to exercising that language relentlessly in all communication."

<div class="text-right text-sm opacity-70 mt-2">
— Eric Evans, <em>Domain-Driven Design</em> (2003)
</div>

<div class="mt-4 text-sm opacity-80">
DDD ensinou em 2003: linguagem é decisão de arquitetura. <strong>CONTEXT.md</strong> é a Ubiquitous Language com leitor novo — o agente.
</div>

</div>

<div>

**Skills que atacam**

<div class="mt-3 space-y-2">
<SkillCard name="/grill-me" description="Insiste, desambigua, puxa cada termo até ficar claro." />
<SkillCard name="/grill-with-docs" description="Mesmo, mas referenciado ao CONTEXT.md e ADRs existentes." />
</div>

<div class="mt-3 text-xs opacity-60 italic">
Esta apresentação tem um CONTEXT.md, construído por grilling.
</div>

</div>

</div>

<!--
Falha 1. Não é "agente burro" — é "Design Concept fragmentado" (callback Brooks).

DDD nomeou isso em 2003. A frase do Evans tem "relentlessly" — linguagem não é doc, é prática cobrada.

A meta-pirueta: esta palestra tem CONTEXT.md, construído por grilling. Posso abrir no terminal e mostrar pra turma.

Tempo: 2min.
-->

---

# Falha 2 — Esquecimento entre sessões

A sessão fecha. O contexto evapora. Amanhã o agente começa do zero — e refaz decisões que você já tomou.

<div class="mt-6 grid grid-cols-2 gap-6">

<div>

**O que precisa durar:**

- **decisões** → ADR (Nygard, 2011)
- **estado de trabalho** → /handoff doc
- **terminologia** → CONTEXT.md

Tudo versionado. Tudo lido pela próxima sessão. Tudo é **input pro próximo prompt** — não doc seca pra humano futuro.

</div>

<div>

**Skills que atacam**

<div class="mt-3 space-y-2">
<SkillCard name="ADR" description="Contexto · Decisão · Consequências. Hard-to-reverse + surprising + real trade-off — os três, ou é ruído." />
<SkillCard name="/handoff" description="Comprime sessão em doc passável a outra sessão, outro agente, ou você de amanhã." />
</div>

</div>

</div>

<!--
Falha 2. Memória do projeto, não do agente. Tudo que precisa durar entre sessões vira artefato versionado.

ADR existe desde 2011 (Nygard). O que mudou: agora o LEITOR primário é o agente futuro. ADR não é mais doc burocrática — é instrução pro próximo prompt.

A heurística dos 3 critérios pra ADR (irreversível + surpreendente + trade-off real) é o que separa repo organizado de cemitério de ADRs.

Tempo: 1min30.
-->

---

# Falha 3 — Escopo gigante

Issue grande gera código ruim. O agente otimiza local, não vê o todo.

<div class="mt-6">

**A resposta:** quebrar em **vertical slices** — tracer bullets (Hunt &amp; Thomas).

<div class="mt-4 grid grid-cols-3 gap-3">
<SkillCard name="/to-prd" description="Conversa → PRD estruturado, publicado no tracker." />
<SkillCard name="/to-issues" description="PRD → issues independentes, cada uma um vertical slice." />
<SkillCard name="/triage" description="Issues entram em fila, ganham labels, viram trabalho real." />
</div>

<v-click>

<div class="mt-6 text-sm opacity-70 italic">
Cada issue completa funciona ponta-a-ponta, mesmo que primitivamente. É o oposto de "criar a tabela X".
</div>

</v-click>

</div>

<!--
Falha 3. Onde a maioria das equipes engasga: design grande vira backlog inadministrável.

A trinca to-prd → to-issues → triage é o pipeline do design pra ação. PRD é o contrato que o agente vai EXECUTAR.

Vertical slice / tracer bullet vem do Pragmatic Programmer (mesmo Hunt&Thomas que cunhou software entropy). Cada issue completa funciona ponta-a-ponta.

Tempo: 1min30.
-->

---

# Falha 4 — Código não-funcional

Passa nos testes felizes, quebra em produção. **Sem feedback loop, vibecoding.**

<div class="mt-6 grid grid-cols-2 gap-6 items-start">

<div>

**A raiz:** sem teste falhando primeiro, o agente *alucina* spec a partir do código existente.

A pressão do red-green-refactor é o que força a spec a sair da cabeça e virar contrato.

</div>

<div>

<SkillCard name="/tdd" description="Red → green → refactor. Teste falhando ANTES do código. Não negociável." />

</div>

</div>

<v-click>

<div class="mt-8 text-center text-base italic opacity-80">
"Things tend to disaster." — e o teste é a fricção que reverte a tendência.
</div>

</v-click>

<!--
Falha 4. Sem teste falhando primeiro, o agente alucina spec a partir do código. Isso é vibecoding — callback explícito ao Ato 1.

A frase final é Hunt & Thomas de novo. Software entropy. O teste é a única fricção que reverte a queda.

Tempo: 1min30.
-->

---

# Transversal: a fronteira AFK / HITL

Cada artefato carrega um label. O label é **decisão arquitetural** sobre nível de autonomia.

<div class="mt-6 grid grid-cols-2 gap-6">

<div class="p-4 border-2 border-emerald-600 rounded bg-emerald-50/30">
  <TriageLabel type="afk" size="md" />
  <div class="mt-3 text-sm"><strong>Quando:</strong> escopo claro, contrato testável</div>
  <div class="mt-2 text-sm"><strong>Risco se errar:</strong> merge ruim sem ninguém ver</div>
</div>

<div class="p-4 border-2 border-amber-600 rounded bg-amber-50/30">
  <TriageLabel type="hitl" size="md" />
  <div class="mt-3 text-sm"><strong>Quando:</strong> requer julgamento, taste, domínio</div>
  <div class="mt-2 text-sm"><strong>Risco se errar:</strong> ciclo lento sem necessidade</div>
</div>

</div>

<v-click>

<div class="mt-6 text-sm opacity-70">
Atravessa as 4 falhas. Cada PRD, issue, ADR ou handoff doc ganha um desses — e quem desenha mal essa fronteira paga em retrabalho.
</div>

</v-click>

<!--
Slide transversal. Vale pra todas as 4 falhas anteriores — cada artefato que sai delas é classificável como AFK ou HITL.

A regra prática: se o contrato cabe num teste, é AFK. Se precisa de "essa frase faz sentido?", é HITL.

Voltamos a essa fronteira no Ato 3 ao classificar as issues geradas a partir da #46 do Gambi.

Tempo: 1min30.
-->

---
layout: section
---

# Falha 4.5
## A degradação chega mesmo assim.

<!--
Virada pro deep-dive. As 4 falhas anteriores são PREVENTIVAS. Mas mesmo aplicando todas, codebase vivo degrada. Por isso existe uma 5ª resposta, RETROATIVA.

Próximos 4 slides são deep-dive na /improve-codebase-architecture.

Tempo: 30s.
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
class: text-center
---

# Anti-veneno arquitetural

<div class="mt-8 text-lg opacity-80 italic">
Lembra do <em>duct-tape-and-baling-wire spaghetti-code jungle</em>?
</div>

<v-click>

<div class="mt-8 text-base">
A skill ataca essa entropia <strong>retroativamente</strong>:
encontra os deepening que ninguém viu,
propõe sem impor,
deixa humano + ADR decidirem.
</div>

</v-click>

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
fluxo real na Issue #46 do Gambi
</div>

</div>

<!--
Divisor "Em código vivo". Background é a oficina warm-lit com artesão — anuncia trabalho real, mãos na massa.

Tempo: 5s.
-->

---

# O caso: Gambi, Issue #46

<div class="grid grid-cols-2 gap-6 mt-4">

<div>

**Gambi** — local-first OpenAI-compatible LLM sharing.

- Two-plane architecture (management / inference)
- Monorepo Bun + Turborepo
- Já pratica: `CONTEXT.md`, `AGENTS.md`, `skills-lock.json`

<div class="mt-4 text-xs opacity-60">
github.com/arthurbm/gambi
</div>

</div>

<div class="issue-card">

<div class="issue-eyebrow">
  <span class="dot"></span>
  issue #46 · gambi
</div>

<div class="issue-title">
feat(observability): phase 2 tracing, persistence, and aggregate metrics
</div>

<div class="issue-body">
Promover requestId como correlation key, persistir eventos por sala, agregar p50/p95 TTFT e duração, preparar tracing pra <code>gambi agents</code>.
</div>

<div class="issue-rule"></div>

<div class="issue-meta">
  <span class="meta-label">Escopo</span>
  <span class="meta-value">arquitetural puro · event model · persistence layer · correlation contract · aggregate views</span>
</div>

</div>

<style>
.issue-card {
  padding: 1.1rem 1.25rem 1.2rem;
  background: rgba(255, 255, 255, 0.025);
  border: 1px solid rgba(255, 255, 255, 0.08);
}
.issue-eyebrow {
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
.issue-eyebrow .dot {
  width: 0.4rem;
  height: 0.4rem;
  background: #fbbf24;
  border-radius: 50%;
  flex-shrink: 0;
}
.issue-title {
  font-family: 'Fraunces', serif;
  font-size: 1.05rem;
  font-weight: 500;
  letter-spacing: -0.01em;
  line-height: 1.3;
  margin-bottom: 0.85rem;
}
.issue-body {
  font-size: 0.78rem;
  line-height: 1.5;
  opacity: 0.72;
  margin-bottom: 1rem;
}
.issue-rule {
  width: 1.8rem;
  height: 1px;
  background: rgba(255, 255, 255, 0.25);
  margin-bottom: 0.7rem;
}
.issue-meta {
  display: flex;
  flex-direction: column;
  gap: 0.3rem;
  font-size: 0.72rem;
}
.issue-meta .meta-label {
  font-family: 'JetBrains Mono', monospace;
  text-transform: uppercase;
  letter-spacing: 0.14em;
  opacity: 0.45;
  font-size: 0.6rem;
}
.issue-meta .meta-value {
  opacity: 0.72;
  line-height: 1.45;
}
.issue-card code {
  font-family: 'JetBrains Mono', monospace;
  font-size: 0.88em;
  background: rgba(251, 191, 36, 0.12);
  padding: 1px 5px;
  border-radius: 2px;
}
</style>

</div>

<!--
Setup do demo. O Gambi NÃO é o "caso ruim" — é um codebase que já segue os princípios. Por isso a demo é convincente: mostramos o fluxo num projeto saudável, não em um lixão.

A Issue #46 é real, foi escrita por mim, já passou por triage. Ela é GRANDE — observability phase 2 envolve persistence, aggregates, tracing. Cabe muito mais do que cabe num demo de 8min. Por isso ela é IDEAL pra demoar grilling + decomposição: não dá pra simplesmente "ler a issue e codar" — precisa quebrar.

Tempo: 1min30.
-->

---

# O fluxo que vamos rodar

```mermaid {scale: 0.7, theme: 'base', themeVariables: { 'background': 'transparent', 'fontFamily': 'inherit' }}
flowchart LR
  Conv["Conversa<br/>humano + Claude"] --> G["/grill-with-docs"]
  G --> P["/to-prd"]
  P --> I["/to-issues"]
  I --> H["/handoff"]
  G -.-> CTX["CONTEXT.md<br/>+ ADRs"]
  P -.-> PRD["PRD no tracker"]
  Issues["issues escopadas<br/>com labels AFK / HITL"]
  I -.-> Issues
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

A skill abre a issue, lê CONTEXT.md + ADRs do Gambi, e começa a perguntar.

```bash
$ /grill-with-docs leia a Issue #46 e me ajude a decompor
```

**O que vou destacar ao vivo:**

- ela **não pergunta passivamente** — ela puxa decisões
- ela **propõe ADRs** quando atinge o triplo critério
- ela **atualiza CONTEXT.md inline** ao resolver termos

<!--
Fallback screenshot comentado — não vai dar tempo de produzir antes da apresentação.
Se mudar de ideia, descomentar este bloco:

<div class="mt-4 p-3 border-2 border-dashed border-stone-400 rounded text-xs opacity-70 text-center font-mono">
[ screenshot do grill-with-docs em ação — fallback ]
</div>
-->

<!--
Demo ao vivo. Se o LLM lentar ou travar, eu corto e mostro o screenshot.

Pontos a destacar ao vivo (apontar com o cursor no terminal):
1. Perguntas que vêm com RECOMENDAÇÃO ("vou sugerir SQLite por X, Y, Z"). Não é entrevista neutra — é design review.
2. Quando uma pergunta atinge "irreversível + surpreendente + trade-off", ela propõe ADR. Mostro nascendo.
3. Termos novos (correlation key, event envelope) vão pro CONTEXT.md AO RESOLVER, não no final. Abro o arquivo antes/depois.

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

<div class="p-2 border rounded bg-stone-50/40">
  <TriageLabel type="afk" />
  <span class="ml-2 font-semibold">Define `RequestEvent` envelope</span>
  <div class="opacity-60 mt-1">contrato pequeno, testável</div>
</div>

<div class="p-2 border rounded bg-stone-50/40">
  <TriageLabel type="afk" />
  <span class="ml-2 font-semibold">SQLite persistence layer</span>
  <div class="opacity-60 mt-1">esquema fixado em ADR</div>
</div>

<div class="p-2 border rounded bg-stone-50/40">
  <TriageLabel type="hitl" />
  <span class="ml-2 font-semibold">Aggregate views (p50/p95)</span>
  <div class="opacity-60 mt-1">precisa olho humano nos cortes</div>
</div>

<div class="p-2 border rounded bg-stone-50/40">
  <TriageLabel type="afk" />
  <span class="ml-2 font-semibold">requestId em CLI/SDK/TUI</span>
  <div class="opacity-60 mt-1">propagação mecânica</div>
</div>

<div class="p-2 border rounded bg-stone-50/40 col-span-2">
  <TriageLabel type="hitl" />
  <span class="ml-2 font-semibold">Tracing shape pra `gambi agents`</span>
  <div class="opacity-60 mt-1">decisão arquitetural — não delegar</div>
</div>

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

<div class="p-3 border-2 border-emerald-600 rounded bg-emerald-50/30 text-sm">
  <TriageLabel type="afk" />
  <div class="mt-2"><strong>"Define RequestEvent envelope"</strong> → fila do agente noturno</div>
</div>

<div class="p-3 border-2 border-amber-600 rounded bg-amber-50/30 text-sm">
  <TriageLabel type="hitl" />
  <div class="mt-2"><strong>"Tracing shape"</strong> → fica na minha fila amanhã de manhã</div>
</div>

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
  I["Issue grande<br/>e ambígua"] --> Out["issues escopadas<br/>com labels AFK / HITL<br/>+ CONTEXT.md + ADRs + PRD + handoff doc"]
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


