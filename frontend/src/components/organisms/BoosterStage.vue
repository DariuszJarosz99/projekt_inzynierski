<script setup>
import PackMockup from '../molecules/PackMockup.vue'

defineProps({
  setCode: { type: String, required: true },
  setName: { type: String, required: true },
  releaseYear: { type: Number, required: true },
  cardsPerPack: { type: Number, required: true },
  productName: { type: String, required: true },
  count: { type: Number, required: true },
})
</script>

<template>
  <div class="booster-stage" :aria-label="`Preview: ${productName}, ${setName}`">
    <div class="booster-stage__rays"></div>
    <div class="booster-stage__glow"></div>
    <div class="booster-stage__ring booster-stage__ring--outer"></div>
    <div class="booster-stage__ring"></div>
    <span class="booster-stage__count">× {{ count }}</span>
    <!-- Rodzic może podać własne paczki (np. PackPile). Bez nich scena pokazuje trzy mockupy jak dotąd. -->
    <slot>
      <div class="booster-stage__stack">
        <PackMockup class="booster-stage__pack booster-stage__pack--back-far" variant="back-far" />
        <PackMockup class="booster-stage__pack booster-stage__pack--back" variant="back" />
        <PackMockup
          class="booster-stage__pack"
          role="img"
          :aria-label="`${productName}, ${setName}`"
          :set-code="setCode"
          :set-name="setName"
          :release-year="releaseYear"
          :cards-per-pack="cardsPerPack"
          :product-name="productName"
        />
      </div>
    </slot>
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
}

/* dwie paczki w tle, przesunięte i obrócone (docs/design.md, sekcja 5) */
.booster-stage__pack--back {
  transform: translate(18px, -14px) rotate(4deg);
}

.booster-stage__pack--back-far {
  transform: translate(34px, -26px) rotate(8deg);
}
</style>
