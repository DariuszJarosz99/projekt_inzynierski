<script setup>
defineProps({
  rarity: { type: String, required: true },
})
</script>

<template>
  <span class="rarity-dot" :class="`rarity-dot--${rarity}`" aria-hidden="true"></span>
</template>

<style scoped>
.rarity-dot {
  display: inline-block;
  flex: none;
  width: var(--size-rarity-dot);
  height: var(--size-rarity-dot);
  border-radius: 50%;
}

.rarity-dot--common { background: var(--color-rarity-common); }
.rarity-dot--uncommon { background: var(--color-rarity-uncommon); }
.rarity-dot--rare { background: var(--color-rarity-rare); }
.rarity-dot--mythic { background: var(--color-rarity-mythic); }
</style>
