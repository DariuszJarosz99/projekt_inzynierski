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
