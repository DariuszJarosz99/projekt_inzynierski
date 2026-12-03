<script setup>
import { formatCardCount } from '../../cards.js'

// Mockup paczki (kość słoniowa, słońce, kod wydania), gdy wydanie nie ma zdjęcia paczki.
// variant: 'front' = przód z opisem; 'back' i 'back-far' = gładkie paczki w tle (bliższa i dalsza).
// Rozmiar ustala rodzic (BoosterStage: 250 × 420 px, PackPile: rozmiar zdjęcia paczki).
defineProps({
  variant: { type: String, default: 'front' },
  setCode: { type: String, default: '' },
  setName: { type: String, default: '' },
  releaseYear: { type: Number, default: 0 },
  cardsPerPack: { type: Number, default: 0 },
  productName: { type: String, default: '' },
})

// Promienie słońca: osiem trójkątów obróconych co 45°.
const RAY_ANGLES = [0, 45, 90, 135, 180, 225, 270, 315]
</script>

<template>
  <div class="pack-mockup" :class="`pack-mockup--${variant}`">
    <template v-if="variant === 'front'">
      <div class="pack-mockup__crimp pack-mockup__crimp--top"></div>
      <div class="pack-mockup__body">
        <span class="pack-mockup__product">{{ productName }}</span>
        <div class="pack-mockup__art">
          <svg class="pack-mockup__sun" viewBox="-32 -32 64 64" aria-hidden="true">
            <circle class="pack-mockup__sun-core" r="11" />
            <path
              v-for="angle in RAY_ANGLES"
              :key="angle"
              class="pack-mockup__sun-core"
              d="M0 -29 L3.5 -17 L-3.5 -17 Z"
              :transform="`rotate(${angle})`"
            />
            <circle class="pack-mockup__sun-center" r="6" />
          </svg>
          <span class="pack-mockup__code">{{ setCode }}</span>
        </div>
        <span class="pack-mockup__set-name">{{ setName }}</span>
        <div class="pack-mockup__meta">
          <span>{{ formatCardCount(cardsPerPack) }}</span>
          <span>{{ releaseYear }}</span>
        </div>
      </div>
      <div class="pack-mockup__crimp pack-mockup__crimp--bottom"></div>
    </template>
  </div>
</template>

<style scoped>
.pack-mockup {
  position: relative;
  overflow: hidden;
  border: 1px solid var(--color-pack-border);
  border-radius: var(--radius-pack);
  background: var(--color-pack-front);
  box-shadow: var(--shadow-pack);
}

.pack-mockup--back {
  border-color: var(--color-pack-back-border);
  background: var(--color-pack-back);
  box-shadow: none;
}

.pack-mockup--back-far {
  border-color: var(--color-pack-back-border);
  background: var(--color-pack-back-far);
  box-shadow: none;
}

.pack-mockup__crimp {
  position: absolute;
  right: 0;
  left: 0;
  height: var(--size-pack-crimp);
  background: repeating-linear-gradient(90deg, var(--color-pack-crimp) 0 2px, transparent 2px 6px);
}

.pack-mockup__crimp--top { top: 0; }
.pack-mockup__crimp--bottom { bottom: 0; }

.pack-mockup__body {
  position: absolute;
  inset: var(--size-pack-crimp) 0;
  display: flex;
  flex-direction: column;
  padding: var(--space-5);
}

.pack-mockup__product {
  color: var(--color-pack-detail);
  font-family: var(--font-mono);
  font-size: var(--font-size-xs);
  letter-spacing: .12em;
  text-transform: uppercase;
}

.pack-mockup__art {
  display: grid;
  place-items: center;
  gap: var(--space-4);
  margin: auto 0;
}

.pack-mockup__sun {
  width: var(--size-pack-sun);
  height: var(--size-pack-sun);
}

.pack-mockup__sun-core {
  fill: var(--color-sun);
}

.pack-mockup__sun-center {
  fill: var(--color-primary-text);
}

.pack-mockup__code {
  color: var(--color-pack-title);
  font-size: var(--font-size-pack-code);
  font-weight: 700;
  letter-spacing: -.05em;
  line-height: 1;
}

.pack-mockup__set-name {
  color: var(--color-pack-title);
  font-size: var(--font-size-pack-name);
  font-weight: 500;
  letter-spacing: -.01em;
}

.pack-mockup__meta {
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
