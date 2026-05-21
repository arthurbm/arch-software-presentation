<script setup lang="ts">
withDefaults(defineProps<{
  type: 'afk' | 'hitl'
  size?: 'sm' | 'md'
}>(), {
  size: 'sm',
})
</script>

<template>
  <span
    class="triage-label"
    :class="[type, size]"
  >{{ type }}</span>
</template>

<style scoped>
.triage-label {
  display: inline-block;
  font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  font-weight: 700;
  color: white;
  border-radius: 0.2rem;
  vertical-align: middle;
  box-shadow:
    inset 0 1px 0 rgba(255, 255, 255, 0.2),
    inset 0 -1px 0 rgba(0, 0, 0, 0.15),
    0 1px 2px rgba(0, 0, 0, 0.1);
  text-shadow: 0 1px 0 rgba(0, 0, 0, 0.15);
}
.triage-label.sm {
  font-size: 0.625rem;
  padding: 0.12rem 0.45rem;
}
.triage-label.md {
  font-size: 0.75rem;
  padding: 0.22rem 0.65rem;
}
.triage-label.afk {
  background: linear-gradient(180deg, rgb(16, 185, 129), rgb(5, 150, 105));
}
.triage-label.hitl {
  background: linear-gradient(180deg, rgb(245, 158, 11), rgb(217, 119, 6));
}
</style>
