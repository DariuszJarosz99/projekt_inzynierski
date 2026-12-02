<script setup>
import CardTile from '../molecules/CardTile.vue'

defineProps({
  // [{ key, card, count }] z useCardList
  items: { type: Array, required: true },
})

const emit = defineEmits(['cardSelect'])
</script>

<template>
  <ul class="card-grid">
    <li v-for="item in items" :key="item.key" class="card-grid__item">
      <CardTile :card="item.card" :count="item.count" @select="emit('cardSelect', item.card)" />
    </li>
  </ul>
</template>

<style scoped>
.card-grid {
  display: grid;
  grid-template-columns: repeat(5, minmax(0, 1fr));
  gap: var(--space-7) var(--space-5);
  margin: 0;
  padding: 0;
  list-style: none;
}

.card-grid__item {
  min-width: 0;
}
</style>
