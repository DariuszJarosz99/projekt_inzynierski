<script setup>
defineProps({
  label: { type: String, required: true },
  count: { type: Number, required: true },
  minCount: { type: Number, default: 1 },
  maxCount: { type: Number, required: true },
  quickCounts: { type: Array, default: () => [] },
})

const emit = defineEmits(['countChange'])
</script>

<template>
  <div class="pack-counter">
    <span id="pack-counter-label" class="pack-counter__label">{{ label }}</span>
    <div class="pack-counter__row">
      <div class="pack-counter__stepper" role="group" aria-labelledby="pack-counter-label">
        <button
          type="button"
          class="pack-counter__step"
          aria-label="Mniej"
          :disabled="count <= minCount"
          @click="emit('countChange', count - 1)"
        >
          −
        </button>
        <output class="pack-counter__value" aria-live="polite">{{ count }}</output>
        <button
          type="button"
          class="pack-counter__step"
          aria-label="Więcej"
          :disabled="count >= maxCount"
          @click="emit('countChange', count + 1)"
        >
          +
        </button>
      </div>
      <div class="pack-counter__quick-list">
        <button
          v-for="quickCount in quickCounts"
          :key="quickCount"
          type="button"
          class="pack-counter__quick"
          :class="{ 'pack-counter__quick--selected': quickCount === count }"
          :aria-pressed="quickCount === count"
          @click="emit('countChange', quickCount)"
        >
          {{ quickCount }}
        </button>
      </div>
    </div>
  </div>
</template>

<style scoped>
.pack-counter__label {
  display: block;
  margin-bottom: var(--space-2);
  font-size: var(--font-size-label);
  font-weight: 500;
}

.pack-counter__row {
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.pack-counter__stepper {
  display: flex;
  align-items: center;
  height: var(--size-field-height);
  border: 1px solid var(--color-border-strong);
  border-radius: var(--radius);
  background: var(--color-card);
}

.pack-counter__step {
  width: var(--size-stepper-button);
  height: 100%;
  border: 0;
  background: none;
  color: var(--color-text);
  font-size: var(--font-size-pack-name);
  cursor: pointer;
}

.pack-counter__step:disabled {
  color: var(--color-text-faint);
  cursor: not-allowed;
}

.pack-counter__value {
  width: var(--size-stepper-value);
  font-size: var(--font-size-button);
  font-weight: 500;
  font-variant-numeric: tabular-nums;
  text-align: center;
}

.pack-counter__quick-list {
  display: flex;
  gap: var(--space-1);
}

.pack-counter__quick {
  min-width: var(--size-quick-width);
  height: var(--size-quick-height);
  border: 0;
  border-radius: var(--radius-medium);
  background: none;
  color: var(--color-text-muted);
  font-size: var(--font-size-base);
  cursor: pointer;
}

.pack-counter__quick--selected {
  background: var(--color-sun-soft);
  color: var(--color-accent-text);
  font-weight: 500;
}
</style>
