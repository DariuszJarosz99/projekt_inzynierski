<script setup>
defineProps({
  variant: {
    type: String,
    default: 'primary',
    validator: (value) => ['primary', 'text', 'outline'].includes(value),
  },
  type: { type: String, default: 'button' },
  isDisabled: { type: Boolean, default: false },
})
</script>

<template>
  <button class="base-button" :class="`base-button--${variant}`" :type="type" :disabled="isDisabled">
    <slot />
  </button>
</template>
