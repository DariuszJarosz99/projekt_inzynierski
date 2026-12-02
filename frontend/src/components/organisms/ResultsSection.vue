<script setup>
import { formatCardCount } from '../../cards.js'
import RaritySummary from '../molecules/RaritySummary.vue'
import ResultsToolbar from '../molecules/ResultsToolbar.vue'
import CardGrid from './CardGrid.vue'

defineProps({
  // np. "3 × Booster Pack · Dominaria United"
  description: { type: String, required: true },
  totalCount: { type: Number, required: true },
  uniqueCount: { type: Number, required: true },
  rarityCounts: { type: Array, required: true },
  items: { type: Array, required: true },
  sortKey: { type: String, required: true },
  isDescending: { type: Boolean, required: true },
  isGrouped: { type: Boolean, required: true },
})

const emit = defineEmits(['sortKeyChange', 'orderToggle', 'groupedChange', 'cardSelect'])
</script>

<template>
  <section class="results-section" aria-labelledby="results-title">
    <div class="results-section__head">
      <div>
        <h2 id="results-title" class="results-section__title">Twoje dropy</h2>
        <p class="results-section__description">
          {{ description }} ·
          <span class="results-section__highlight">{{ formatCardCount(totalCount) }}</span>,
          <span class="results-section__highlight">{{ uniqueCount }} unikalnych</span>
        </p>
      </div>
      <RaritySummary :rarity-counts="rarityCounts" />
    </div>
    <ResultsToolbar
      :sort-key="sortKey"
      :is-descending="isDescending"
      :is-grouped="isGrouped"
      @sort-key-change="emit('sortKeyChange', $event)"
      @order-toggle="emit('orderToggle')"
      @grouped-change="emit('groupedChange', $event)"
    />
    <CardGrid :items="items" @card-select="emit('cardSelect', $event)" />
  </section>
</template>

<style scoped>
.results-section {
  padding: var(--space-6);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-large);
  background: var(--color-results-bg);
  backdrop-filter: blur(10px);
}

.results-section__head {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  gap: var(--space-5);
  margin-bottom: var(--space-5);
}

.results-section__title {
  margin: 0 0 var(--space-2);
  font-size: var(--font-size-results-title);
  font-weight: 600;
  letter-spacing: -.03em;
}

.results-section__description {
  margin: 0;
  color: var(--color-text-muted);
  font-size: var(--font-size-base);
}

.results-section__highlight {
  color: var(--color-text);
  font-weight: 500;
}
</style>
