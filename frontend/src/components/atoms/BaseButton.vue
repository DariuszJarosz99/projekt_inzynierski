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

<style scoped>
.base-button {
  font-size: var(--font-size-base);
  cursor: pointer;
}

.base-button:disabled {
  cursor: not-allowed;
}

.base-button--primary {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 100%;
  height: var(--size-open-button-height);
  border: 0;
  border-radius: var(--radius);
  background: var(--color-primary-bg);
  color: var(--color-primary-text);
  font-size: var(--font-size-button);
  font-weight: 500;
  box-shadow: var(--shadow-primary);
}

.base-button--primary:disabled {
  opacity: .6;
}

.base-button--text {
  padding: var(--space-2) var(--space-3);
  border: 0;
  background: none;
  color: var(--color-text);
}

.base-button--outline {
  padding: var(--space-2) var(--space-3);
  border: 1px solid var(--color-border-strong);
  border-radius: var(--radius-medium);
  background: none;
  color: var(--color-text);
}

.base-button--text:disabled,
.base-button--outline:disabled {
  border-color: var(--color-border);
  color: var(--color-text-faint);
}
</style>
