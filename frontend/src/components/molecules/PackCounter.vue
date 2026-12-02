<script setup>
const props = defineProps({
  label: { type: String, required: true },
  count: { type: Number, required: true },
  minCount: { type: Number, default: 1 },
  maxCount: { type: Number, required: true },
  quickCounts: { type: Array, default: () => [] },
})

const emit = defineEmits(['countChange'])

/** Liczba z pola tekstowego, zaokrąglona i ograniczona do zakresu; null, gdy pole jest puste lub to nie liczba. */
function parseTypedCount(text) {
  const typed = Number(text)
  if (text.trim() === '' || !Number.isFinite(typed)) {
    return null
  }
  return Math.min(Math.max(Math.round(typed), props.minCount), props.maxCount)
}

// Podczas pisania zgłaszamy każdą poprawną liczbę, żeby „Open” zawsze używał tego, co widać w polu.
function onInput(event) {
  const typedCount = parseTypedCount(event.target.value)
  if (typedCount !== null) {
    emit('countChange', typedCount)
  }
}

// Po wyjściu z pola poprawiamy jego treść: pusta lub zła wartość wraca do bieżącej liczby, zbyt duża do maksimum.
function onChange(event) {
  const typedCount = parseTypedCount(event.target.value) ?? props.count
  event.target.value = String(typedCount)
  emit('countChange', typedCount)
}
</script>

<template>
  <div class="pack-counter">
    <span id="pack-counter-label" class="pack-counter__label">{{ label }}</span>
    <div class="pack-counter__row">
      <div class="pack-counter__stepper" role="group" aria-labelledby="pack-counter-label">
        <button
          type="button"
          class="pack-counter__step"
          aria-label="Decrease"
          :disabled="count <= minCount"
          @click="emit('countChange', count - 1)"
        >
          −
        </button>
        <input
          class="pack-counter__value"
          type="number"
          inputmode="numeric"
          :min="minCount"
          :max="maxCount"
          step="1"
          :value="count"
          aria-labelledby="pack-counter-label"
          @input="onInput"
          @change="onChange"
        />
        <button
          type="button"
          class="pack-counter__step"
          aria-label="Increase"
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
  height: 100%;
  padding: 0;
  border: 0;
  background: none;
  color: var(--color-text);
  font-size: var(--font-size-button);
  font-weight: 500;
  font-variant-numeric: tabular-nums;
  text-align: center;
  /* bez strzałek przeglądarki: zmianę o jeden dają przyciski − i + */
  appearance: textfield;
  -moz-appearance: textfield;
}

.pack-counter__value::-webkit-inner-spin-button,
.pack-counter__value::-webkit-outer-spin-button {
  margin: 0;
  -webkit-appearance: none;
}

.pack-counter__value:focus-visible {
  outline: 2px solid var(--color-sun);
  outline-offset: -2px;
  border-radius: var(--radius-small);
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
