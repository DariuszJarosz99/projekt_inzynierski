<script setup>
defineProps({
  count: { type: Number, required: true },
})
</script>

<template>
  <span class="count-badge" :aria-label="`Liczba kopii: ${count}`">{{ count }}×</span>
</template>
