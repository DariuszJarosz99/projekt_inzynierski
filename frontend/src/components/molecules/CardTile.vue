<script setup>
import { computed, ref } from 'vue'
import { RARITY_LABELS, cardColorName, parseManaCost } from '../../cards.js'
import CountBadge from '../atoms/CountBadge.vue'
import ManaSymbol from '../atoms/ManaSymbol.vue'
import RarityDot from '../atoms/RarityDot.vue'

const props = defineProps({
  card: { type: Object, required: true },
  count: { type: Number, default: 1 },
})

// Gdy obraz się nie wczyta (np. brak sieci), pokazujemy kartę zastępczą z nazwą.
const hasImageError = ref(false)

const hasImage = computed(() => Boolean(props.card.imageUrl) && !hasImageError.value)
const manaSymbols = computed(() => parseManaCost(props.card.manaCost))
const rarityText = computed(() => {
  const label = RARITY_LABELS[props.card.rarity]
  return props.card.foil ? `${label} · Foil` : label
})
</script>

<template>
  <article class="card-tile">
    <div
      class="card-tile__frame"
      :class="[`card-tile__frame--rarity-${card.rarity}`, { 'card-tile__frame--foil': card.foil }]"
    >
      <img
        v-if="hasImage"
        class="card-tile__image"
        :src="card.imageUrl"
        :alt="card.name"
        loading="lazy"
        @error="hasImageError = true"
      />
      <template v-else>
        <div class="card-tile__head">
          <span class="card-tile__name">{{ card.name }}</span>
          <span class="card-tile__cost">
            <ManaSymbol v-for="(symbol, index) in manaSymbols" :key="index" :symbol="symbol" />
          </span>
        </div>
        <div class="card-tile__art" :class="`card-tile__art--${cardColorName(card)}`"></div>
        <div class="card-tile__type">{{ card.type }}</div>
        <div class="card-tile__text" aria-hidden="true">
          <span class="card-tile__text-line"></span>
          <span class="card-tile__text-line"></span>
          <span class="card-tile__text-line card-tile__text-line--short"></span>
        </div>
      </template>
      <span v-if="card.foil" class="card-tile__foil-tag">Foil</span>
      <CountBadge v-if="count > 1" class="card-tile__badge" :count="count" />
    </div>
    <p class="card-tile__caption">{{ card.name }}</p>
    <p class="card-tile__meta"><RarityDot :rarity="card.rarity" />{{ rarityText }}</p>
  </article>
</template>

<style scoped>
.card-tile {
  min-width: 0;
  margin: 0;
}

.card-tile__frame {
  --card-glow: transparent;
  position: relative;
  display: flex;
  flex-direction: column;
  gap: var(--space-2);
  aspect-ratio: 63 / 88;
  padding: var(--space-2);
  border: 1px solid var(--color-rarity-common-border);
  border-radius: var(--radius-card);
  background: var(--color-card-face);
  color: var(--color-card-text);
  box-shadow: 0 0 0 1px var(--card-glow), 0 0 22px 2px var(--card-glow), var(--shadow-card);
}

.card-tile__frame--rarity-uncommon {
  --card-glow: var(--color-rarity-uncommon-glow);
  border-color: var(--color-rarity-uncommon-border);
}

.card-tile__frame--rarity-rare {
  --card-glow: var(--color-rarity-rare-glow);
  border-color: var(--color-rarity-rare-border);
}

.card-tile__frame--rarity-mythic {
  --card-glow: var(--color-rarity-mythic-glow);
  border-color: var(--color-rarity-mythic-border);
}

/* tęczowy połysk karty foil */
.card-tile__frame--foil::after {
  content: "";
  position: absolute;
  inset: 0;
  border-radius: var(--radius-card);
  background: var(--color-foil-sheen);
  mix-blend-mode: multiply;
  pointer-events: none;
}

.card-tile__image {
  display: block;
  width: 100%;
  height: 100%;
  object-fit: cover;
  border-radius: var(--radius-small);
}

.card-tile__head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: var(--space-2);
  padding: var(--space-1) var(--space-2);
  border: 1px solid var(--color-card-panel-border);
  border-radius: var(--radius-small);
  background: var(--color-card-panel);
}

.card-tile__name {
  overflow: hidden;
  font-size: var(--font-size-card-name);
  font-weight: 600;
  letter-spacing: -.01em;
  white-space: nowrap;
  text-overflow: ellipsis;
}

.card-tile__cost {
  display: flex;
  flex: none;
  gap: 2px;
}

.card-tile__art {
  position: relative;
  flex: 1;
  overflow: hidden;
  border-radius: var(--radius-small);
}

/* słońce i wzgórze na zastępczej ilustracji */
.card-tile__art::before {
  content: "";
  position: absolute;
  top: 14%;
  right: 14%;
  width: 38%;
  aspect-ratio: 1;
  border-radius: 50%;
  background: var(--color-art-sun);
}

.card-tile__art::after {
  content: "";
  position: absolute;
  right: -10%;
  bottom: -30%;
  left: -10%;
  height: 65%;
  border-radius: 50% 50% 0 0;
  background: var(--color-art-hill);
}

.card-tile__art--white { background: linear-gradient(170deg, var(--color-art-white-top), var(--color-art-white-bottom)); }
.card-tile__art--blue { background: linear-gradient(170deg, var(--color-art-blue-top), var(--color-art-blue-bottom)); }
.card-tile__art--black { background: linear-gradient(170deg, var(--color-art-black-top), var(--color-art-black-bottom)); }
.card-tile__art--red { background: linear-gradient(170deg, var(--color-art-red-top), var(--color-art-red-bottom)); }
.card-tile__art--green { background: linear-gradient(170deg, var(--color-art-green-top), var(--color-art-green-bottom)); }
.card-tile__art--colorless { background: linear-gradient(170deg, var(--color-art-colorless-top), var(--color-art-colorless-bottom)); }

.card-tile__type {
  overflow: hidden;
  padding: var(--space-1) var(--space-2);
  border: 1px solid var(--color-card-panel-border);
  border-radius: var(--radius-small);
  background: var(--color-card-panel);
  color: var(--color-card-type-text);
  font-size: var(--font-size-2xs);
  white-space: nowrap;
  text-overflow: ellipsis;
}

.card-tile__text {
  display: grid;
  align-content: start;
  gap: var(--space-1);
  height: 24%;
  padding: var(--space-2);
  border: 1px solid var(--color-card-panel-border);
  border-radius: var(--radius-small);
  background: var(--color-card-panel);
}

.card-tile__text-line {
  display: block;
  height: var(--space-1);
  border-radius: 2px;
  background: var(--color-card-text-line);
}

.card-tile__text-line--short {
  width: 60%;
}

.card-tile__foil-tag {
  position: absolute;
  top: calc(-1 * var(--space-2));
  left: var(--space-3);
  padding: 2px var(--space-2);
  border: 1px solid var(--color-rarity-common-border);
  border-radius: var(--radius-pill);
  background: var(--color-card-panel);
  color: var(--color-card-text);
  font-family: var(--font-mono);
  font-size: var(--font-size-2xs);
  letter-spacing: .08em;
  text-transform: uppercase;
}

.card-tile__badge {
  position: absolute;
  top: calc(-1 * var(--space-3));
  right: calc(-1 * var(--space-3));
}

.card-tile__caption {
  overflow: hidden;
  margin: var(--space-3) 0 2px;
  font-size: var(--font-size-base);
  font-weight: 500;
  text-align: center;
  white-space: nowrap;
  text-overflow: ellipsis;
}

.card-tile__meta {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: var(--space-2);
  margin: 0;
  color: var(--color-text-muted);
  font-size: var(--font-size-sm);
}
</style>
