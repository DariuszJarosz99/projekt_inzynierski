<script setup>
defineProps({
  text: { type: String, required: true },
  variant: {
    type: String,
    default: 'info',
    validator: (value) => ['info', 'error'].includes(value),
  },
})
</script>

<template>
  <p class="status-message" :class="`status-message--${variant}`" :role="variant === 'error' ? 'alert' : 'status'">
    {{ text }}
  </p>
</template>
