<script setup lang="ts"></script>

<template>
  <div class="sketch">
    <div class="row">
      <div class="anno left">
        <div class="anno-title">Locality</div>
        <div class="anno-sub">mantenedor<br>concentra mudanças</div>
        <span class="anno-arrow">→</span>
      </div>
      <div class="box">
        <div class="band-interface" />
        <div class="band-impl" />
      </div>
      <div class="anno right">
        <span class="anno-arrow">←</span>
        <div>
          <div class="anno-title">Leverage</div>
          <div class="anno-sub">caller obtém<br>poder por interface</div>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.sketch {
  color: currentColor;
  font-family: inherit;
  padding: 0.5rem;
}
.row {
  display: flex;
  align-items: center;
  gap: 0.8rem;
  justify-content: center;
}
.box {
  width: 5rem;
  height: 9rem;
  border: 3px solid currentColor;
  border-radius: 0.5rem;
  display: flex;
  flex-direction: column;
  flex-shrink: 0;
  box-shadow:
    3px 3px 0 0 rgba(255, 255, 255, 0.06),
    0 4px 16px rgba(0, 0, 0, 0.18);
}
.band-interface {
  height: 18%;
  border-bottom: 3px solid currentColor;
}
.band-impl { flex: 1; }
.anno {
  display: flex;
  align-items: center;
  gap: 0.4rem;
  max-width: 8rem;
}
.anno.left {
  text-align: right;
  justify-content: flex-end;
}
.anno-arrow {
  color: #dc2626;
  font-weight: 800;
  font-size: 1.4rem;
  line-height: 1;
}
.anno-title {
  font-weight: 700;
  font-size: 0.95rem;
}
.anno-sub {
  font-size: 0.65rem;
  opacity: 0.7;
  line-height: 1.35;
  margin-top: 0.15rem;
}
</style>
