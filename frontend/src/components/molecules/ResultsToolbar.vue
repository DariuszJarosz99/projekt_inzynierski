<script setup>
defineProps({
  sortKey: { type: String, required: true },
  isDescending: { type: Boolean, required: true },
  isGrouped: { type: Boolean, required: true },
})

const emit = defineEmits(['sortKeyChange', 'orderToggle', 'groupedChange'])

const SORT_OPTIONS = [
  { key: 'rarity', label: 'Rarity' },
  { key: 'name', label: 'Name' },
  { key: 'color', label: 'Color' },
  { key: 'manaValue', label: 'Mana value' },
  { key: 'count', label: 'Count' },
]
</script>

<template>
  <div class="results-toolbar">
    <div class="results-toolbar__group">
      <span id="results-sort-label" class="results-toolbar__label">Sort by</span>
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
        {{ isDescending ? 'Descending' : 'Ascending' }}
      </button>
    </div>
    <label class="results-toolbar__grouping">
      <input
        type="checkbox"
        class="results-toolbar__checkbox"
        :checked="isGrouped"
        @change="emit('groupedChange', $event.target.checked)"
      />
      Group duplicates
    </label>
  </div>
</template>

<style scoped>
.results-toolbar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: var(--space-4);
  margin-bottom: var(--space-6);
  padding: var(--space-3) 0;
  border-top: 1px solid var(--color-border);
  border-bottom: 1px solid var(--color-border);
}

.results-toolbar__group {
  display: flex;
  align-items: center;
  gap: var(--space-3);
}

.results-toolbar__label {
  color: var(--color-text-muted);
  font-size: var(--font-size-label);
}

.results-toolbar__sort-list {
  display: flex;
  gap: 2px;
  padding: 3px;
  border-radius: var(--radius-medium);
  background: var(--color-surface);
}

.results-toolbar__sort {
  padding: var(--space-2) var(--space-3);
  border: 0;
  border-radius: var(--radius-small);
  background: none;
  color: var(--color-text-muted);
  font-size: var(--font-size-label);
  cursor: pointer;
}

.results-toolbar__sort--selected {
  background: var(--color-card);
  color: var(--color-text);
  font-weight: 500;
  box-shadow: var(--shadow-small);
}

.results-toolbar__order {
  padding: var(--space-2) var(--space-3);
  border: 1px solid var(--color-border-strong);
  border-radius: var(--radius-medium);
  background: var(--color-card);
  color: var(--color-text);
  font-size: var(--font-size-label);
  cursor: pointer;
}

.results-toolbar__grouping {
  display: inline-flex;
  align-items: center;
  gap: var(--space-2);
  color: var(--color-text);
  font-size: var(--font-size-label);
  cursor: pointer;
}

.results-toolbar__checkbox {
  display: grid;
  place-items: center;
  width: var(--size-checkbox);
  height: var(--size-checkbox);
  margin: 0;
  border: 1px solid var(--color-border-strong);
  border-radius: var(--space-1);
  background: var(--color-card);
  appearance: none;
  cursor: pointer;
}

.results-toolbar__checkbox:checked {
  border-color: transparent;
  background: var(--color-primary-bg);
}

/* znaczek „ptaszek” w zaznaczonym polu */
.results-toolbar__checkbox:checked::after {
  content: "";
  width: var(--space-1);
  height: var(--space-2);
  margin-top: -2px;
  border: solid var(--color-primary-text);
  border-width: 0 2px 2px 0;
  transform: rotate(45deg);
}
</style>
