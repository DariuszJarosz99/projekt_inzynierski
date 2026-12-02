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
