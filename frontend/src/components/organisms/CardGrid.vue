<script setup>
import CardTile from '../molecules/CardTile.vue'

defineProps({
  // [{ key, card, count }] z useCardList
  items: { type: Array, required: true },
})
</script>

<template>
  <ul class="card-grid">
    <li v-for="item in items" :key="item.key" class="card-grid__item">
      <CardTile :card="item.card" :count="item.count" />
    </li>
  </ul>
</template>
