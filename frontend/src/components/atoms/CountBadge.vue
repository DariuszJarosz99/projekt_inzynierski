<script setup>
defineProps({
  count: { type: Number, required: true },
})
</script>

<template>
  <span class="count-badge" :aria-label="`Liczba kopii: ${count}`">{{ count }}×</span>
</template>

<style scoped>
.count-badge {
  display: grid;
  place-items: center;
  min-width: var(--size-count-badge);
  height: var(--size-count-badge);
  padding: 0 var(--space-2);
  border-radius: var(--radius-pill);
  background: var(--color-card-badge-bg);
  color: var(--color-card-badge-text);
  font-size: var(--font-size-label);
  font-weight: 600;
  box-shadow: 0 0 0 3px var(--color-bg);
}
</style>
