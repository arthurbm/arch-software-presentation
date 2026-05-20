<script setup lang="ts"></script>

<template>
  <div class="sketch">
    <div class="grid">
      <div class="box pos-clock">
        <div class="band-interface" />
        <div class="band-impl" />
        <div class="label">Clock</div>
      </div>

      <div class="box pos-fake">
        <div class="band-interface" />
        <div class="band-impl" />
        <div class="label">Fake Clock</div>
      </div>

      <div class="box pos-app">
        <div class="band-interface" />
        <div class="band-impl" />
        <div class="label">App</div>
      </div>

      <!-- arrows down from Clock and Fake Clock to App -->
      <svg class="overlay" viewBox="0 0 300 220" preserveAspectRatio="none">
        <defs>
          <marker id="seamArrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
            <path d="M 0 0 L 10 5 L 0 10 z" fill="currentColor"/>
          </marker>
        </defs>
        <line x1="75" y1="80" x2="135" y2="160" stroke="currentColor" stroke-width="2.5" marker-end="url(#seamArrow)" />
        <line x1="225" y1="80" x2="165" y2="160" stroke="currentColor" stroke-width="2.5" marker-end="url(#seamArrow)" />
        <line x1="80" y1="110" x2="125" y2="135" stroke="#3b82f6" stroke-width="3" stroke-dasharray="6 5" />
        <line x1="220" y1="110" x2="175" y2="135" stroke="#3b82f6" stroke-width="3" stroke-dasharray="6 5" />
      </svg>

      <div class="seam-tag">
        <span class="dot" />
        seam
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
.grid {
  position: relative;
  width: 18rem;
  height: 13rem;
  margin: 0 auto;
}
.box {
  position: absolute;
  width: 5rem;
  height: 3.5rem;
  border: 3px solid currentColor;
  border-radius: 0.4rem;
  display: flex;
  flex-direction: column;
  box-shadow:
    3px 3px 0 0 rgba(255, 255, 255, 0.06),
    0 4px 14px rgba(0, 0, 0, 0.18);
}
.band-interface {
  height: 25%;
  border-bottom: 3px solid currentColor;
}
.band-impl { flex: 1; }
.label {
  position: absolute;
  bottom: -1.3rem;
  left: 0;
  right: 0;
  text-align: center;
  font-size: 0.75rem;
  font-weight: 600;
}
.pos-clock { top: 0; left: 0; }
.pos-fake { top: 0; right: 0; }
.pos-app  { bottom: 0; left: 50%; transform: translateX(-50%); }
.overlay {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  pointer-events: none;
}
.seam-tag {
  position: absolute;
  bottom: 5.5rem;
  left: -3rem;
  font-size: 0.8rem;
  font-weight: 700;
  color: #3b82f6;
  display: flex;
  align-items: center;
  gap: 0.3rem;
}
.dot {
  width: 0.4rem;
  height: 0.4rem;
  background: #3b82f6;
  border-radius: 50%;
}
</style>
