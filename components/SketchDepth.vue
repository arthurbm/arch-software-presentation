<script setup lang="ts"></script>

<template>
  <div class="sketch">
    <div class="row">
      <div class="deep">
        <div class="band-interface" />
        <div class="band-impl" />
        <div class="label">Deep</div>
      </div>
      <div class="anno-mid">
        <div class="arrow">←</div>
        <div class="anno-text">
          muito poder<br>
          por unidade de<br>
          interface
        </div>
      </div>
      <div class="shallow">
        <div class="band-interface" />
        <div class="band-impl-shallow" />
        <div class="label">Shallow</div>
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
  gap: 1rem;
  justify-content: center;
}
.deep, .shallow {
  border: 3px solid currentColor;
  border-radius: 0.5rem;
  display: flex;
  flex-direction: column;
  flex-shrink: 0;
  position: relative;
  box-shadow:
    3px 3px 0 0 rgba(255, 255, 255, 0.06),
    0 4px 16px rgba(0, 0, 0, 0.18);
}
.deep {
  width: 5rem;
  height: 10rem;
}
.shallow {
  width: 7rem;
  height: 3rem;
}
.band-interface {
  border-bottom: 3px solid currentColor;
}
.deep .band-interface { height: 18%; }
.shallow .band-interface { height: 40%; }
.band-impl, .band-impl-shallow { flex: 1; }
.label {
  position: absolute;
  bottom: -1.6rem;
  left: 0;
  right: 0;
  text-align: center;
  font-weight: 700;
  font-size: 0.85rem;
}
.anno-mid {
  display: flex;
  align-items: center;
  gap: 0.4rem;
  max-width: 8rem;
}
.arrow {
  color: #dc2626;
  font-weight: 800;
  font-size: 1.4rem;
  line-height: 1;
}
.anno-text {
  font-size: 0.7rem;
  line-height: 1.35;
  opacity: 0.8;
}
</style>
