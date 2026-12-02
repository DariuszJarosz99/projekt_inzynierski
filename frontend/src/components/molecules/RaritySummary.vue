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

<style scoped>
.rarity-summary {
  display: flex;
  gap: var(--space-4);
  margin: 0;
  padding: 0;
  list-style: none;
  color: var(--color-text-muted);
  font-size: var(--font-size-label);
}

.rarity-summary__item {
  display: inline-flex;
  align-items: center;
  gap: var(--space-2);
}
</style>
