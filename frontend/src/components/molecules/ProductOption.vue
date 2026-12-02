<script setup>
defineProps({
  title: { type: String, required: true },
  description: { type: String, required: true },
  isSelected: { type: Boolean, default: false },
})

const emit = defineEmits(['select'])
</script>

<template>
  <button
    type="button"
    class="product-option"
    :class="{ 'product-option--selected': isSelected }"
    role="radio"
    :aria-checked="isSelected"
    @click="emit('select')"
  >
    <span class="product-option__title">{{ title }}</span>
    <span class="product-option__description">{{ description }}</span>
  </button>
</template>

<style scoped>
.product-option {
  position: relative;
  display: flex;
  flex-direction: column;
  gap: var(--space-1);
  padding: var(--space-4);
  border: 1px solid var(--color-border);
  border-radius: var(--radius);
  background: var(--color-card);
  text-align: left;
  cursor: pointer;
}

.product-option--selected {
  border-color: var(--color-sun);
  background: var(--color-option-selected-bg);
  box-shadow: inset 0 0 0 1px var(--color-sun), 0 0 0 4px var(--color-option-selected-ring);
}

/* kropka wybranej opcji w prawym górnym rogu */
.product-option--selected::after {
  content: "";
  position: absolute;
  top: var(--space-3);
  right: var(--space-3);
  width: var(--size-rarity-dot);
  height: var(--size-rarity-dot);
  border-radius: 50%;
  background: var(--color-sun);
  box-shadow: 0 0 0 3px var(--color-option-dot-ring);
}

.product-option__title {
  font-size: var(--font-size-base);
  font-weight: 500;
  color: var(--color-text);
}

.product-option__description {
  font-size: var(--font-size-label);
  color: var(--color-text-muted);
}
</style>
