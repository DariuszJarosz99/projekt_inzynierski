<script setup>
defineProps({
  rarity: { type: String, required: true },
})
</script>

<template>
  <span class="rarity-dot" :class="`rarity-dot--${rarity}`" aria-hidden="true"></span>
</template>
