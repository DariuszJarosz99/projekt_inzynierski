<script setup>
import BaseButton from '../atoms/BaseButton.vue'
import StatusMessage from '../atoms/StatusMessage.vue'
import PackCounter from '../molecules/PackCounter.vue'
import ProductOption from '../molecules/ProductOption.vue'
import SetSelect from '../molecules/SetSelect.vue'

defineProps({
  sets: { type: Array, required: true },
  selectedSetCode: { type: String, required: true },
  // [{ key, name, description }]
  products: { type: Array, required: true },
  selectedProductKey: { type: String, required: true },
  counterLabel: { type: String, required: true },
  count: { type: Number, required: true },
  maxCount: { type: Number, required: true },
  quickCounts: { type: Array, required: true },
  summaryText: { type: String, required: true },
  totalCardsText: { type: String, required: true },
  isOpening: { type: Boolean, default: false },
  errorMessage: { type: String, default: '' },
})

const emit = defineEmits(['setSelect', 'productSelect', 'countChange', 'open'])
</script>

<template>
  <form class="open-pack-panel" @submit.prevent="emit('open')">
    <p class="open-pack-panel__eyebrow">Symulator boosterów</p>
    <h1 class="open-pack-panel__title">Otwórz paczkę</h1>
    <p class="open-pack-panel__lead">Wybierz dodatek i rodzaj produktu. Karty losuje serwer według reguł wydania.</p>

    <div class="open-pack-panel__field">
      <SetSelect :sets="sets" :selected-code="selectedSetCode" @select="emit('setSelect', $event)" />
    </div>

    <div class="open-pack-panel__field">
      <span id="product-label" class="open-pack-panel__label">Rodzaj produktu</span>
      <div class="open-pack-panel__products" role="radiogroup" aria-labelledby="product-label">
        <ProductOption
          v-for="product in products"
          :key="product.key"
          :title="product.name"
          :description="product.description"
          :is-selected="product.key === selectedProductKey"
          @select="emit('productSelect', product.key)"
        />
      </div>
    </div>

    <div class="open-pack-panel__field">
      <PackCounter
        :label="counterLabel"
        :count="count"
        :max-count="maxCount"
        :quick-counts="quickCounts"
        @count-change="emit('countChange', $event)"
      />
    </div>

    <div class="open-pack-panel__summary">
      <span>{{ summaryText }}</span>
      <span class="open-pack-panel__summary-total">{{ totalCardsText }}</span>
    </div>
    <BaseButton class="open-pack-panel__submit" type="submit" :is-disabled="isOpening">
      {{ isOpening ? 'Otwieranie…' : 'Otwórz' }}
    </BaseButton>
    <StatusMessage v-if="errorMessage" class="open-pack-panel__error" :text="errorMessage" variant="error" />
  </form>
</template>

<style scoped>
.open-pack-panel__eyebrow {
  display: inline-flex;
  margin: 0 0 var(--space-4);
  padding: var(--space-1) var(--space-3);
  border-radius: var(--radius-pill);
  background: var(--color-sun-soft);
  color: var(--color-eyebrow-text);
  font-family: var(--font-mono);
  font-size: var(--font-size-sm);
}

.open-pack-panel__title {
  margin: 0 0 var(--space-3);
  font-size: var(--font-size-title);
  font-weight: 600;
  letter-spacing: -.035em;
  line-height: 1.05;
}

.open-pack-panel__lead {
  max-width: var(--size-lead-width);
  margin: 0 0 var(--space-7);
  color: var(--color-text-muted);
  font-size: var(--font-size-lead);
  line-height: 1.5;
}

.open-pack-panel__field {
  margin-bottom: var(--space-6);
}

.open-pack-panel__label {
  display: block;
  margin-bottom: var(--space-2);
  font-size: var(--font-size-label);
  font-weight: 500;
}

.open-pack-panel__products {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: var(--space-2);
}

.open-pack-panel__summary {
  display: flex;
  justify-content: space-between;
  padding: var(--space-4) 0;
  border-top: 1px solid var(--color-border);
  color: var(--color-text-muted);
  font-size: var(--font-size-base);
}

.open-pack-panel__summary-total {
  color: var(--color-text);
  font-weight: 500;
}

.open-pack-panel__error {
  margin-top: var(--space-3);
}
</style>
