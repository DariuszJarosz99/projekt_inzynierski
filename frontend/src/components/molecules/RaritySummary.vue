<script setup>
import { RARITY_LABELS } from '../../cards.js'
import RarityDot from '../atoms/RarityDot.vue'

defineProps({
  // [{ rarity: 'mythic', count: 1 }, ...]
  rarityCounts: { type: Array, required: true },
})
</script>

<template>
  <ul class="rarity-summary">
    <li v-for="entry in rarityCounts" :key="entry.rarity" class="rarity-summary__item">
      <RarityDot :rarity="entry.rarity" />{{ entry.count }} {{ RARITY_LABELS[entry.rarity] }}
    </li>
  </ul>
</template>
