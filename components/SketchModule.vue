<script setup lang="ts"></script>

<template>
  <div class="sketch">
    <div class="caption">MODULE</div>
    <div class="row">
      <div class="box">
        <div class="band-interface" />
        <div class="band-impl" />
      </div>
      <div class="annotations">
        <div class="anno">
          <span class="anno-arrow">←</span>
          <div>
            <div class="anno-title">Interface</div>
            <div class="anno-sub">o que o caller precisa<br>saber pra usar</div>
          </div>
        </div>
        <div class="anno">
          <span class="anno-arrow">←</span>
          <div>
            <div class="anno-title">Implementation</div>
            <div class="anno-sub">o que está dentro<br>do módulo</div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.sketch {
  color: currentColor;
  font-family: inherit;
}
.caption {
  text-align: center;
  font-family: ui-monospace, Menlo, monospace;
  font-size: 0.65rem;
  letter-spacing: 0.25em;
  opacity: 0.5;
  margin-bottom: 0.85rem;
}
.row {
  display: flex;
  gap: 1.5rem;
  align-items: stretch;
  justify-content: center;
}
.box {
  width: 7.5rem;
  height: 10rem;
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
  height: 22%;
  border-bottom: 3px solid currentColor;
}
.band-impl { flex: 1; }

.annotations {
  display: flex;
  flex-direction: column;
  justify-content: space-around;
  max-width: 12rem;
}
.anno {
  display: flex;
  align-items: flex-start;
  gap: 0.5rem;
}
.anno-arrow {
  color: #dc2626;
  font-weight: 800;
  font-size: 1.2rem;
  line-height: 1;
  margin-top: 0.1rem;
}
.anno-title {
  font-weight: 600;
  font-size: 0.85rem;
  line-height: 1.1;
}
.anno-sub {
  font-size: 0.65rem;
  opacity: 0.7;
  line-height: 1.3;
  margin-top: 0.2rem;
}
</style>
