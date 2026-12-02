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
