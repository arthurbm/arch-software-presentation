<script setup lang="ts">
withDefaults(defineProps<{
  type: 'afk' | 'hitl'
  size?: 'sm' | 'md'
}>(), {
  size: 'md',
})
</script>

<template>
  <div class="triage-card" :class="[type, size]">
    <span class="accent-bar" aria-hidden="true" />
    <span class="corner-glow" aria-hidden="true" />
    <slot />
  </div>
</template>

<style scoped>
.triage-card {
  position: relative;
  border-radius: 0.5rem;
  background:
    linear-gradient(135deg, var(--card-bg-start), var(--card-bg-end));
  border: 1px solid var(--card-border);
  box-shadow:
    inset 0 1px 0 0 var(--card-highlight),
    0 2px 8px -2px var(--card-shadow),
    0 0 0 0.5px var(--card-border-soft);
  overflow: hidden;
  isolation: isolate;
}

.triage-card.md {
  padding: 1rem 1.125rem 1rem 1.5rem;
}
.triage-card.sm {
  padding: 0.625rem 0.75rem 0.625rem 1.125rem;
}

.accent-bar {
  position: absolute;
  left: 0;
  top: 0;
  bottom: 0;
  width: 3px;
  background: var(--accent);
  box-shadow: 0 0 12px var(--accent-glow);
}

.corner-glow {
  position: absolute;
  top: -40%;
  right: -20%;
  width: 60%;
  height: 80%;
  background: radial-gradient(circle, var(--accent-glow) 0%, transparent 70%);
  opacity: 0.35;
  pointer-events: none;
  z-index: -1;
}

.afk {
  --accent: rgb(5, 150, 105);
  --accent-glow: rgba(16, 185, 129, 0.4);
  --card-bg-start: rgba(16, 185, 129, 0.12);
  --card-bg-end: rgba(5, 150, 105, 0.03);
  --card-border: rgba(5, 150, 105, 0.4);
  --card-border-soft: rgba(5, 150, 105, 0.15);
  --card-highlight: rgba(255, 255, 255, 0.08);
  --card-shadow: rgba(5, 150, 105, 0.15);
}

.hitl {
  --accent: rgb(217, 119, 6);
  --accent-glow: rgba(245, 158, 11, 0.45);
  --card-bg-start: rgba(217, 119, 6, 0.13);
  --card-bg-end: rgba(180, 83, 9, 0.03);
  --card-border: rgba(217, 119, 6, 0.4);
  --card-border-soft: rgba(217, 119, 6, 0.15);
  --card-highlight: rgba(255, 255, 255, 0.08);
  --card-shadow: rgba(217, 119, 6, 0.18);
}
</style>
