<script setup>
defineProps({
  sets: { type: Array, required: true },
  selectedCode: { type: String, required: true },
})

const emit = defineEmits(['select'])

function onChange(event) {
  emit('select', event.target.value)
}
</script>

<template>
  <div class="set-select">
    <label class="set-select__label" for="set-select">Dodatek</label>
    <select id="set-select" class="set-select__field" :value="selectedCode" @change="onChange">
      <option v-for="set in sets" :key="set.code" :value="set.code">{{ set.name }} · {{ set.code }}</option>
    </select>
  </div>
</template>
