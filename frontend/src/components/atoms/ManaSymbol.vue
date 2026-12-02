<script setup>
import { computed } from 'vue'
import { MANA_COLOR_NAMES } from '../../cards.js'

const props = defineProps({
  // Jeden symbol z kosztu many, np. "W" albo "3".
  symbol: { type: String, required: true },
})

const colorName = computed(() => MANA_COLOR_NAMES[props.symbol])
</script>

<template>
  <span v-if="colorName" class="mana-symbol" :class="`mana-symbol--${colorName}`" :title="symbol"></span>
  <span v-else class="mana-symbol mana-symbol--generic" :title="symbol">{{ symbol }}</span>
</template>
