<script setup>
import { formatCardCount } from '../../cards.js'

defineProps({
  setCode: { type: String, required: true },
  setName: { type: String, required: true },
  releaseYear: { type: Number, required: true },
  cardsPerPack: { type: Number, required: true },
  productName: { type: String, required: true },
  count: { type: Number, required: true },
})

// Promienie słońca: osiem trójkątów obróconych co 45°.
const RAY_ANGLES = [0, 45, 90, 135, 180, 225, 270, 315]
</script>

<template>
  <div class="booster-stage" :aria-label="`Podgląd: ${productName}, ${setName}`">
    <div class="booster-stage__rays"></div>
    <div class="booster-stage__glow"></div>
    <div class="booster-stage__ring booster-stage__ring--outer"></div>
    <div class="booster-stage__ring"></div>
    <span class="booster-stage__count">× {{ count }}</span>
    <div class="booster-stage__stack">
      <div class="booster-stage__pack booster-stage__pack--back-far"></div>
      <div class="booster-stage__pack booster-stage__pack--back"></div>
      <div class="booster-stage__pack" role="img" :aria-label="`${productName}, ${setName}`">
        <div class="booster-stage__crimp booster-stage__crimp--top"></div>
        <div class="booster-stage__pack-body">
          <span class="booster-stage__product">{{ productName }}</span>
          <div class="booster-stage__art">
            <svg class="booster-stage__sun" viewBox="-32 -32 64 64" aria-hidden="true">
              <circle class="booster-stage__sun-core" r="11" />
              <path
                v-for="angle in RAY_ANGLES"
                :key="angle"
                class="booster-stage__sun-core"
                d="M0 -29 L3.5 -17 L-3.5 -17 Z"
                :transform="`rotate(${angle})`"
              />
              <circle class="booster-stage__sun-center" r="6" />
            </svg>
            <span class="booster-stage__code">{{ setCode }}</span>
          </div>
          <span class="booster-stage__set-name">{{ setName }}</span>
          <div class="booster-stage__meta">
            <span>{{ formatCardCount(cardsPerPack) }}</span>
            <span>{{ releaseYear }}</span>
          </div>
        </div>
        <div class="booster-stage__crimp booster-stage__crimp--bottom"></div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.booster-stage {
  position: relative;
  display: grid;
  place-items: center;
  min-height: var(--size-stage-min-height);
  overflow: hidden;
  border: 1px solid var(--color-border);
  border-radius: var(--radius-large);
  background: var(--color-stage-bg);
}

.booster-stage__rays {
  position: absolute;
  width: var(--size-sun-rays);
  height: var(--size-sun-rays);
  border-radius: 50%;
  background: repeating-conic-gradient(from 0deg, var(--color-stage-ray) 0deg 3deg, transparent 3deg 15deg);
  mask: radial-gradient(circle, black 0%, transparent 62%);
}

.booster-stage__glow {
  position: absolute;
  width: var(--size-sun-glow);
  height: var(--size-sun-glow);
  border-radius: 50%;
  background: radial-gradient(circle, var(--color-stage-glow) 0%, var(--color-stage-glow-fade) 45%, transparent 70%);
}

.booster-stage__ring {
  position: absolute;
  width: var(--size-sun-ring);
  height: var(--size-sun-ring);
  border: 1px solid var(--color-stage-ring);
  border-radius: 50%;
}

.booster-stage__ring--outer {
  width: var(--size-sun-ring-outer);
  height: var(--size-sun-ring-outer);
  border-style: dashed;
  border-color: var(--color-stage-ring-outer);
}

.booster-stage__count {
  position: absolute;
  z-index: 2;
  top: var(--space-5);
  right: var(--space-5);
  padding: var(--space-1) var(--space-3);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-pill);
  background: var(--color-card);
  color: var(--color-text);
  font-family: var(--font-mono);
  font-size: var(--font-size-sm);
}

.booster-stage__stack {
  position: relative;
  width: var(--size-pack-width);
  height: var(--size-pack-height);
}

.booster-stage__pack {
  position: absolute;
  inset: 0;
  overflow: hidden;
  border: 1px solid var(--color-pack-border);
  border-radius: var(--radius-pack);
  background: var(--color-pack-front);
  box-shadow: var(--shadow-pack);
}

/* dwie paczki w tle, przesunięte i obrócone (docs/design.md, sekcja 5) */
.booster-stage__pack--back {
  border-color: var(--color-pack-back-border);
  background: var(--color-pack-back);
  box-shadow: none;
  transform: translate(18px, -14px) rotate(4deg);
}

.booster-stage__pack--back-far {
  border-color: var(--color-pack-back-border);
  background: var(--color-pack-back-far);
  box-shadow: none;
  transform: translate(34px, -26px) rotate(8deg);
}

.booster-stage__crimp {
  position: absolute;
  right: 0;
  left: 0;
  height: var(--size-pack-crimp);
  background: repeating-linear-gradient(90deg, var(--color-pack-crimp) 0 2px, transparent 2px 6px);
}

.booster-stage__crimp--top { top: 0; }
.booster-stage__crimp--bottom { bottom: 0; }

.booster-stage__pack-body {
  position: absolute;
  inset: var(--size-pack-crimp) 0;
  display: flex;
  flex-direction: column;
  padding: var(--space-5);
}

.booster-stage__product {
  color: var(--color-pack-detail);
  font-family: var(--font-mono);
  font-size: var(--font-size-xs);
  letter-spacing: .12em;
  text-transform: uppercase;
}

.booster-stage__art {
  display: grid;
  place-items: center;
  gap: var(--space-4);
  margin: auto 0;
}

.booster-stage__sun {
  width: var(--size-pack-sun);
  height: var(--size-pack-sun);
}

.booster-stage__sun-core {
  fill: var(--color-sun);
}

.booster-stage__sun-center {
  fill: var(--color-primary-text);
}

.booster-stage__code {
  color: var(--color-pack-title);
  font-size: var(--font-size-pack-code);
  font-weight: 700;
  letter-spacing: -.05em;
  line-height: 1;
}

.booster-stage__set-name {
  color: var(--color-pack-title);
  font-size: var(--font-size-pack-name);
  font-weight: 500;
  letter-spacing: -.01em;
}

.booster-stage__meta {
  display: flex;
  justify-content: space-between;
  margin-top: var(--space-4);
  padding-top: var(--space-3);
  border-top: 1px solid var(--color-pack-divider);
  color: var(--color-pack-detail);
  font-family: var(--font-mono);
  font-size: var(--font-size-xs);
}
</style>
