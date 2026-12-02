<script setup>
import { computed, ref, watch } from 'vue'
import { cardRarityText, parseManaCost } from '../../cards.js'
import BaseButton from '../atoms/BaseButton.vue'
import ManaSymbol from '../atoms/ManaSymbol.vue'
import RarityDot from '../atoms/RarityDot.vue'

const props = defineProps({
  // karta do pokazania albo null, gdy podgląd jest zamknięty
  card: { type: Object, default: null },
})

const emit = defineEmits(['close'])

// Natywny element <dialog> otwarty przez showModal() sam przyciemnia tło, zamyka się klawiszem Esc
// i trzyma fokus w środku, więc nie piszemy tego ręcznie.
const dialog = ref(null)

const manaSymbols = computed(() => (props.card ? parseManaCost(props.card.manaCost) : []))

watch(
  () => props.card,
  (card) => {
    if (card && !dialog.value.open) {
      dialog.value.showModal()
    } else if (!card && dialog.value.open) {
      dialog.value.close()
    }
  },
)

// Kliknięcie w przyciemnione tło trafia w sam element <dialog>, a nie w jego zawartość.
function onDialogClick(event) {
  if (event.target === dialog.value) {
    emit('close')
  }
}
</script>

<template>
  <dialog
    ref="dialog"
    class="card-preview-dialog"
    :aria-label="card ? `Podgląd karty ${card.name}` : 'Podgląd karty'"
    @click="onDialogClick"
    @close="emit('close')"
  >
    <div v-if="card" class="card-preview-dialog__content">
      <img v-if="card.imageUrl" class="card-preview-dialog__image" :src="card.imageUrl" :alt="card.name" />
      <div v-else class="card-preview-dialog__placeholder">
        <span class="card-preview-dialog__cost">
          <ManaSymbol v-for="(symbol, index) in manaSymbols" :key="index" :symbol="symbol" />
        </span>
        <span>{{ card.type }}</span>
      </div>
      <div class="card-preview-dialog__footer">
        <div>
          <p class="card-preview-dialog__name">{{ card.name }}</p>
          <p class="card-preview-dialog__meta"><RarityDot :rarity="card.rarity" />{{ cardRarityText(card) }}</p>
        </div>
        <BaseButton variant="outline" @click="emit('close')">Zamknij</BaseButton>
      </div>
    </div>
  </dialog>
</template>

<style scoped>
.card-preview-dialog {
  width: var(--size-card-preview);
  max-width: calc(100vw - 2 * var(--space-5));
  padding: var(--space-4);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-large);
  background: var(--color-surface);
  color: var(--color-text);
  box-shadow: var(--shadow-card-preview);
}

.card-preview-dialog::backdrop {
  background: var(--color-backdrop);
}

.card-preview-dialog__content {
  display: grid;
  gap: var(--space-4);
}

/* Obraz nie może być wyższy niż ok. 80% okna, żeby pod nim zmieściły się nazwa i przycisk. */
.card-preview-dialog__image {
  display: block;
  width: 100%;
  max-height: 80vh;
  object-fit: contain;
  border-radius: var(--radius-card);
}

.card-preview-dialog__placeholder {
  display: grid;
  place-items: center;
  gap: var(--space-3);
  aspect-ratio: 63 / 88;
  max-height: 80vh;
  border-radius: var(--radius-card);
  background: var(--color-card-face);
  color: var(--color-card-type-text);
  font-size: var(--font-size-base);
}

.card-preview-dialog__cost {
  display: flex;
  gap: var(--space-1);
}

.card-preview-dialog__footer {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: var(--space-4);
}

.card-preview-dialog__name {
  margin: 0 0 var(--space-1);
  font-size: var(--font-size-button);
  font-weight: 600;
}

.card-preview-dialog__meta {
  display: flex;
  align-items: center;
  gap: var(--space-2);
  margin: 0;
  color: var(--color-text-muted);
  font-size: var(--font-size-sm);
}
</style>
