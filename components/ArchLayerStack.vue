<script setup lang="ts">
const props = withDefaults(defineProps<{
  highlight?: number | string
  compact?: boolean
}>(), {
  compact: false,
})

const layers = [
  { name: 'Linguagem', desc: 'CONTEXT.md, glossário compartilhado, raízes em DDD' },
  { name: 'Decisões',  desc: 'ADR, trade-offs registrados' },
  { name: 'Tarefas',   desc: 'PRD, issues, escopo dado' },
  { name: 'Loop',      desc: 'tdd, handoff, AFK/HITL' },
  { name: 'Saúde',     desc: 'improve-codebase-architecture, manutenção ongoing' },
]

function isHighlighted(idx: number): boolean {
  if (props.highlight == null) return false
  if (typeof props.highlight === 'number') return idx === props.highlight - 1
  return layers[idx].name.toLowerCase() === String(props.highlight).toLowerCase()
}
</script>

<template>
  <div class="arch-layer-stack" :class="{ compact }">
    <div
      v-for="(layer, idx) in layers"
      :key="layer.name"
      class="layer"
      :class="{ highlighted: isHighlighted(idx), dimmed: highlight != null && !isHighlighted(idx) }"
    >
      <div class="layer-tag">Camada {{ idx + 1 }}</div>
      <div class="layer-body">
        <div class="layer-name">{{ layer.name }}</div>
        <div v-if="!compact" class="layer-desc">{{ layer.desc }}</div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.arch-layer-stack {
  display: grid;
  gap: 0.5rem;
  max-width: 36rem;
  margin: 0 auto;
}
.layer {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 0.6rem 0.9rem;
  border-left: 4px solid rgb(68, 64, 60);
  background: rgba(245, 245, 244, 0.35);
  transition: opacity 200ms ease, background 200ms ease, border-color 200ms ease;
}
.layer.highlighted {
  border-left-color: rgb(217, 119, 6);
  background: rgba(254, 243, 199, 0.45);
}
.layer.dimmed {
  opacity: 0.35;
}
.layer-tag {
  font-size: 0.7rem;
  text-transform: uppercase;
  letter-spacing: 0.1em;
  opacity: 0.5;
  width: 5.5rem;
  flex-shrink: 0;
}
.layer-body { flex: 1; }
.layer-name { font-weight: 600; }
.layer-desc { font-size: 0.72rem; opacity: 0.65; margin-top: 0.1rem; }

.compact .layer { padding: 0.35rem 0.6rem; }
.compact .layer-tag { font-size: 0.6rem; width: 4.5rem; }
.compact .layer-name { font-size: 0.85rem; }
</style>
