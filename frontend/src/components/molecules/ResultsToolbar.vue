<script setup>
defineProps({
  sortKey: { type: String, required: true },
  isDescending: { type: Boolean, required: true },
  isGrouped: { type: Boolean, required: true },
})

const emit = defineEmits(['sortKeyChange', 'orderToggle', 'groupedChange'])

const SORT_OPTIONS = [
  { key: 'rarity', label: 'Rzadkość' },
  { key: 'name', label: 'Nazwa' },
  { key: 'color', label: 'Kolor' },
  { key: 'manaValue', label: 'Koszt many' },
  { key: 'count', label: 'Liczba' },
]
</script>

<template>
  <div class="results-toolbar">
    <div class="results-toolbar__group">
      <span id="results-sort-label" class="results-toolbar__label">Sortuj</span>
      <div class="results-toolbar__sort-list" role="radiogroup" aria-labelledby="results-sort-label">
        <button
          v-for="option in SORT_OPTIONS"
          :key="option.key"
          type="button"
          class="results-toolbar__sort"
          :class="{ 'results-toolbar__sort--selected': option.key === sortKey }"
          role="radio"
          :aria-checked="option.key === sortKey"
          @click="emit('sortKeyChange', option.key)"
        >
          {{ option.label }}
        </button>
      </div>
      <button type="button" class="results-toolbar__order" @click="emit('orderToggle')">
        {{ isDescending ? 'Malejąco' : 'Rosnąco' }}
      </button>
    </div>
    <label class="results-toolbar__grouping">
      <input
        type="checkbox"
        class="results-toolbar__checkbox"
        :checked="isGrouped"
        @change="emit('groupedChange', $event.target.checked)"
      />
      Sumuj duplikaty
    </label>
  </div>
</template>
