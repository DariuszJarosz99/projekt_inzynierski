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

<style scoped>
.mana-symbol {
  display: grid;
  place-items: center;
  width: var(--size-mana-symbol);
  height: var(--size-mana-symbol);
  border-radius: 50%;
  box-shadow: inset 0 0 0 1px var(--color-mana-outline);
}

.mana-symbol--white { background: var(--color-mana-white); }
.mana-symbol--blue { background: var(--color-mana-blue); }
.mana-symbol--black { background: var(--color-mana-black); }
.mana-symbol--red { background: var(--color-mana-red); }
.mana-symbol--green { background: var(--color-mana-green); }

.mana-symbol--generic {
  background: var(--color-mana-colorless);
  color: var(--color-mana-generic-text);
  font-size: var(--font-size-mana);
  font-weight: 600;
}
</style>
