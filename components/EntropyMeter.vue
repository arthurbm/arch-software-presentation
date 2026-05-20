<script setup lang="ts">
import { computed } from 'vue'

const props = withDefaults(defineProps<{
  value?: number
  max?: number
  label?: string
}>(), {
  value: 0,
  max: 100,
  label: 'entropy',
})

const percent = computed(() =>
  Math.min(100, Math.max(0, (props.value / props.max) * 100))
)

const tone = computed(() => {
  if (percent.value < 33) return 'low'
  if (percent.value < 66) return 'mid'
  return 'high'
})
</script>

<template>
  <div class="entropy-meter" :class="tone">
    <div class="label">{{ label }}</div>
    <div class="track">
      <div class="fill" :style="{ width: percent + '%' }" />
    </div>
    <div class="value">{{ Math.round(percent) }}%</div>
  </div>
</template>

<style scoped>
.entropy-meter {
  display: inline-flex;
  align-items: center;
  gap: 0.6rem;
  font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
}
.label {
  font-size: 0.65rem;
  text-transform: uppercase;
  letter-spacing: 0.12em;
  opacity: 0.55;
}
.track {
  width: 10rem;
  height: 0.5rem;
  background: rgba(120, 113, 108, 0.2);
  border-radius: 9999px;
  overflow: hidden;
}
.fill {
  height: 100%;
  border-radius: 9999px;
  transition: width 700ms cubic-bezier(0.22, 0.61, 0.36, 1), background 400ms ease;
}
.low .fill { background: linear-gradient(to right, #34d399, #fbbf24); }
.mid .fill { background: linear-gradient(to right, #fbbf24, #f97316); }
.high .fill { background: linear-gradient(to right, #f97316, #dc2626); }

.value {
  font-size: 0.7rem;
  opacity: 0.7;
  min-width: 2.5rem;
}
</style>
