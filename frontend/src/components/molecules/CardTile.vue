<script setup>
import { computed, ref } from 'vue'
import { cardColorName, cardRarityText, parseManaCost } from '../../cards.js'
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
const rarityText = computed(() => cardRarityText(props.card))

const emit = defineEmits(['select'])
</script>

<template>
  <article class="card-tile">
    <div class="card-tile__stage">
      <!-- poświata pod kartą w kolorze rzadkości (common jej nie ma) -->
      <span
        v-if="card.rarity !== 'common'"
        class="card-tile__aura"
        :class="`card-tile__aura--rarity-${card.rarity}`"
        aria-hidden="true"
      ></span>
      <div
        class="card-tile__frame"
        :class="{
          'card-tile__frame--foil': card.foil,
          'card-tile__frame--with-image': hasImage,
          'card-tile__frame--zoomable': hasImage,
        }"
        role="button"
        tabindex="0"
        :aria-label="`Podgląd karty ${card.name}`"
        @click="emit('select')"
        @keydown.enter.prevent="emit('select')"
        @keydown.space.prevent="emit('select')"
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

/* Scena karty: poświata i ramka. isolation tworzy osobną warstwę, dzięki czemu poświata (z-index: -1) leży pod kartą,
   ale nad tłem sekcji wyników. Przy najechaniu cała scena idzie nad sąsiednie karty (potrzebne przy powiększeniu). */
.card-tile__stage {
  position: relative;
  isolation: isolate;
}

.card-tile__stage:hover {
  z-index: 3;
}

/* Światło dookoła karty: element w kształcie karty, leżący pod nią, z czterema warstwami cienia (box-shadow)
   w kolorze rzadkości. Pierwsza warstwa jest wąska i pełna, każda następna szersza i bardziej przezroczysta
   (color-mix miesza kolor z przezroczystością), więc najmocniej świeci przy samej krawędzi, a dalej słabnie. */
.card-tile__aura {
  --aura-color: transparent;
  position: absolute;
  z-index: -1;
  inset: 0;
  border-radius: var(--radius-card);
  box-shadow:
    0 0 calc(var(--card-aura-reach) * .15) calc(var(--card-aura-reach) * .1) var(--aura-color),
    0 0 calc(var(--card-aura-reach) * .4) calc(var(--card-aura-reach) * .15) color-mix(in srgb, var(--aura-color) 70%, transparent),
    0 0 calc(var(--card-aura-reach) * .75) calc(var(--card-aura-reach) * .2) color-mix(in srgb, var(--aura-color) 40%, transparent),
    0 0 var(--card-aura-reach) calc(var(--card-aura-reach) * .25) color-mix(in srgb, var(--aura-color) 15%, transparent);
  pointer-events: none;
}

.card-tile__aura--rarity-uncommon {
  --aura-color: var(--color-rarity-uncommon);
}

/* Rare i mythic lekko pulsują: zmienia się tylko jasność światła, jego rozmiar zostaje ten sam. */
.card-tile__aura--rarity-rare {
  --aura-color: var(--color-rarity-rare);
  animation: card-aura-pulse var(--card-aura-pulse-duration) ease-in-out infinite;
}

.card-tile__aura--rarity-mythic {
  --aura-color: var(--color-rarity-mythic);
  animation: card-aura-pulse var(--card-aura-pulse-duration) ease-in-out infinite;
}

@keyframes card-aura-pulse {
  0%,
  100% {
    opacity: .45;
  }

  50% {
    opacity: 1;
  }
}

@media (prefers-reduced-motion: reduce) {
  .card-tile__aura--rarity-rare,
  .card-tile__aura--rarity-mythic {
    animation: none;
  }
}

/* Karta bez obramowania: rzadkość pokazuje tylko poświata (.card-tile__aura). */
.card-tile__frame {
  position: relative;
  display: flex;
  flex-direction: column;
  gap: var(--space-2);
  aspect-ratio: 63 / 88;
  padding: var(--space-2);
  border-radius: var(--radius-card);
  background: var(--color-card-face);
  color: var(--color-card-text);
  box-shadow: var(--shadow-card);
  cursor: pointer;
}

.card-tile__frame:focus-visible {
  outline: 2px solid var(--color-sun);
  outline-offset: 3px;
}

/* Powiększenie po najechaniu: karta rośnie w miejscu i przykrywa sąsiadów (z-index sceny), a po zjechaniu myszą wraca.
   Tylko karty z obrazem. Obraz ze Scryfall (488 × 680 px) jest na tyle duży, że po powiększeniu się nie rozmywa. */
.card-tile__frame--zoomable {
  transition: transform var(--card-preview-duration) ease-out, box-shadow var(--card-preview-duration) ease-out;
}

.card-tile__frame--zoomable:hover {
  transform: scale(var(--card-preview-scale));
  box-shadow: var(--shadow-card-preview);
}

@media (prefers-reduced-motion: reduce) {
  .card-tile__frame--zoomable {
    transition: none;
  }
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

/* Karta z obrazem: obraz wypełnia całą ramkę. Odstęp (padding) zostaje
   tylko w karcie zastępczej, która układa nazwę, ilustrację i tekst jak na prawdziwej karcie. */
.card-tile__frame--with-image {
  padding: 0;
}

.card-tile__image {
  display: block;
  width: 100%;
  height: 100%;
  object-fit: cover;
  border-radius: var(--radius-card);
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
  border: 1px solid var(--color-border-strong);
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
