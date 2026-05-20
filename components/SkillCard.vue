<script setup lang="ts">
defineProps<{
  name: string
  description?: string
  layer?: string
}>()
</script>

<template>
  <div class="skill-card group">
    <div class="flex items-baseline gap-2">
      <span class="prompt">›</span>
      <span class="name">{{ name }}</span>
      <span
        v-if="layer"
        class="layer-tag"
      >{{ layer }}</span>
    </div>
    <div v-if="description" class="desc">
      {{ description }}
    </div>
    <div class="extra">
      <slot />
    </div>
  </div>
</template>

<style scoped>
.skill-card {
  padding: 0.85rem 1rem 0.95rem;
  background: rgba(255, 255, 255, 0.025);
  border: 1px solid rgba(255, 255, 255, 0.08);
  transition: background 220ms ease, border-color 220ms ease;
  position: relative;
}
.skill-card:hover {
  background: rgba(255, 255, 255, 0.05);
  border-color: rgba(251, 191, 36, 0.4);
}
.skill-card:hover .prompt {
  color: #fbbf24;
  opacity: 1;
}

.prompt {
  font-family: 'JetBrains Mono', ui-monospace, Menlo, monospace;
  font-weight: 700;
  color: rgba(251, 191, 36, 0.65);
  font-size: 1rem;
  line-height: 1;
  transition: color 220ms ease, opacity 220ms ease;
}
.name {
  font-family: 'JetBrains Mono', ui-monospace, Menlo, monospace;
  font-size: 0.92rem;
  font-weight: 600;
  color: rgb(244, 244, 245);
  letter-spacing: -0.005em;
}
.layer-tag {
  font-size: 0.58rem;
  text-transform: uppercase;
  letter-spacing: 0.14em;
  opacity: 0.4;
  margin-left: auto;
}
.desc {
  font-size: 0.76rem;
  line-height: 1.5;
  opacity: 0.72;
  margin-top: 0.45rem;
  max-width: 32rem;
}
.extra {
  font-size: 0.76rem;
  opacity: 0.8;
  line-height: 1.5;
  margin-top: 0.35rem;
}
</style>
