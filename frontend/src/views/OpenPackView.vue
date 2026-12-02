<script setup>
import { computed, onMounted, ref } from 'vue'
import { getSets, openPack } from '../api.js'
import { formatCardCount } from '../cards.js'
import StatusMessage from '../components/atoms/StatusMessage.vue'
import BoosterStage from '../components/organisms/BoosterStage.vue'
import OpenPackPanel from '../components/organisms/OpenPackPanel.vue'
import ResultsSection from '../components/organisms/ResultsSection.vue'
import MainLayout from '../components/templates/MainLayout.vue'
import { useAction } from '../composables/useAction.js'
import { useCardList } from '../composables/useCardList.js'

// Rodzaje produktu to tylko Booster Pack i Booster Box (docs/frontend.md). Box to 36 zwykłych paczek.
const PRODUCTS = [
  { key: 'pack', name: 'Booster Pack', description: 'pojedyncza paczka', packsPerUnit: 1, counterLabel: 'Liczba paczek' },
  { key: 'box', name: 'Booster Box', description: '36 paczek', packsPerUnit: 36, counterLabel: 'Liczba boxów' },
]
const QUICK_PACK_COUNTS = [1, 3, 6, 12]
const MAX_PACK_COUNT = 36

const sets = ref([])
const selectedSetCode = ref('')
const selectedProductKey = ref('pack')
const count = ref(3)

const { isLoading: isLoadingSets, errorMessage: setsErrorMessage, run: runSetsAction } = useAction()
const { isLoading: isOpening, errorMessage: openErrorMessage, run: runOpenAction } = useAction()

const openedCards = ref([])
const openedDescription = ref('')
const { sortKey, isDescending, isGrouped, items, uniqueCount, rarityCounts } = useCardList(openedCards)

const selectedSet = computed(() => sets.value.find((set) => set.code === selectedSetCode.value))
const selectedProduct = computed(() => PRODUCTS.find((product) => product.key === selectedProductKey.value))
const summaryText = computed(() => `${count.value} × ${selectedProduct.value.name}`)
const totalCardsText = computed(() => {
  const packCount = count.value * selectedProduct.value.packsPerUnit
  return formatCardCount(packCount * selectedSet.value.cardsPerPack)
})

async function loadSets() {
  const loadedSets = await runSetsAction(getSets, 'Nie udało się wczytać listy wydań. Odśwież stronę.')
  if (loadedSets && loadedSets.length > 0) {
    sets.value = loadedSets
    selectedSetCode.value = loadedSets[0].code
  }
}

async function openSelectedProduct() {
  const set = selectedSet.value
  const packCount = count.value * selectedProduct.value.packsPerUnit
  // Na razie API otwiera jedną paczkę na żądanie, więc wołamy je tyle razy, ile paczek wybrano.
  const cards = []
  for (let packNumber = 0; packNumber < packCount; packNumber += 1) {
    const openedPack = await openPack(set.code, set.boosterTypes[0])
    cards.push(...openedPack.cards)
  }
  return cards
}

async function onOpen() {
  const description = `${summaryText.value} · ${selectedSet.value.name}`
  const cards = await runOpenAction(openSelectedProduct, 'Nie udało się otworzyć paczki. Spróbuj ponownie.')
  if (cards) {
    openedCards.value = cards
    openedDescription.value = description
  }
}

function onCountChange(newCount) {
  count.value = Math.min(Math.max(newCount, 1), MAX_PACK_COUNT)
}

onMounted(loadSets)
</script>

<template>
  <MainLayout>
    <div class="open-pack-view">
      <StatusMessage v-if="isLoadingSets" class="open-pack-view__status" text="Wczytywanie wydań…" />
      <StatusMessage
        v-else-if="setsErrorMessage"
        class="open-pack-view__status"
        :text="setsErrorMessage"
        variant="error"
      />
      <StatusMessage
        v-else-if="!selectedSet"
        class="open-pack-view__status"
        text="Brak wczytanych wydań. Pobierz dane poleceniem „python -m app.cli sync KOD” w katalogu backend."
      />
      <template v-else>
        <section class="open-pack-view__stage">
          <BoosterStage
            :set-code="selectedSet.code"
            :set-name="selectedSet.name"
            :release-year="selectedSet.releaseYear"
            :cards-per-pack="selectedSet.cardsPerPack"
            :product-name="selectedProduct.name"
            :count="count"
          />
          <OpenPackPanel
            :sets="sets"
            :selected-set-code="selectedSetCode"
            :products="PRODUCTS"
            :selected-product-key="selectedProductKey"
            :counter-label="selectedProduct.counterLabel"
            :count="count"
            :max-count="MAX_PACK_COUNT"
            :quick-counts="QUICK_PACK_COUNTS"
            :summary-text="summaryText"
            :total-cards-text="totalCardsText"
            :is-opening="isOpening"
            :error-message="openErrorMessage"
            @set-select="selectedSetCode = $event"
            @product-select="selectedProductKey = $event"
            @count-change="onCountChange"
            @open="onOpen"
          />
        </section>
        <ResultsSection
          v-if="openedCards.length > 0"
          class="open-pack-view__results"
          :description="openedDescription"
          :total-count="openedCards.length"
          :unique-count="uniqueCount"
          :rarity-counts="rarityCounts"
          :items="items"
          :sort-key="sortKey"
          :is-descending="isDescending"
          :is-grouped="isGrouped"
          @sort-key-change="sortKey = $event"
          @order-toggle="isDescending = !isDescending"
          @grouped-change="isGrouped = $event"
        />
      </template>
    </div>
  </MainLayout>
</template>

<style scoped>
.open-pack-view__status {
  max-width: var(--size-content);
  margin: 0 auto;
  padding: var(--space-8) var(--space-7);
}

.open-pack-view__stage {
  display: grid;
  grid-template-columns: 1fr var(--size-panel);
  align-items: center;
  gap: var(--space-8);
  max-width: var(--size-content);
  margin: 0 auto;
  padding: var(--space-8) var(--space-7);
}

.open-pack-view__results {
  max-width: calc(var(--size-results) - 2 * var(--space-7));
  margin: 0 auto var(--space-8);
}
</style>
