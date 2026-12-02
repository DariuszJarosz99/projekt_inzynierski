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

<style scoped>
.set-select__label {
  display: block;
  margin-bottom: var(--space-2);
  font-size: var(--font-size-label);
  font-weight: 500;
}

.set-select__field {
  width: 100%;
  height: var(--size-field-height);
  padding: 0 var(--space-3);
  border: 1px solid var(--color-border-strong);
  border-radius: var(--radius);
  background: var(--color-card);
  color: var(--color-text);
  font-size: var(--font-size-lead);
  cursor: pointer;
}
</style>
