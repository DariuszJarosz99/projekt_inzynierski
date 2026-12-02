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

<style scoped>
.status-message {
  margin: 0;
  font-size: var(--font-size-base);
  line-height: 1.5;
  color: var(--color-text-muted);
}

.status-message--error {
  color: var(--color-error);
}
</style>
