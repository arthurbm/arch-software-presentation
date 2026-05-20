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
  letter-spacing: 0.06em;
  font-weight: 600;
  color: white;
  border-radius: 0.25rem;
  vertical-align: middle;
}
.triage-label.sm {
  font-size: 0.625rem;
  padding: 0.1rem 0.4rem;
}
.triage-label.md {
  font-size: 0.75rem;
  padding: 0.2rem 0.6rem;
}
.triage-label.afk { background: rgb(5, 150, 105); }
.triage-label.hitl { background: rgb(217, 119, 6); }
</style>
