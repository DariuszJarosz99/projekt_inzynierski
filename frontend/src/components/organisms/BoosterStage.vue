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
