<script setup>
import { computed, onMounted, ref } from 'vue'
import { getSets, openPacks } from '../api.js'
import { formatCardCount } from '../cards.js'
import StatusMessage from '../components/atoms/StatusMessage.vue'
import BoosterStage from '../components/organisms/BoosterStage.vue'
import CardPreviewDialog from '../components/organisms/CardPreviewDialog.vue'
import OpenPackPanel from '../components/organisms/OpenPackPanel.vue'
import PackPile from '../components/organisms/PackPile.vue'
import ResultsSection from '../components/organisms/ResultsSection.vue'
import MainLayout from '../components/templates/MainLayout.vue'
import { useAction } from '../composables/useAction.js'
import { useCardList } from '../composables/useCardList.js'
import { IS_PACK_PILE_ENABLED } from '../features.js'
import { getPackImage } from '../packImages.js'

// Rodzaje produktu to tylko Booster Pack i Booster Box (docs/frontend.md). Box to 36 zwykłych paczek.
// Najwięcej można zamówić 36 boxów. Paczek pojedynczo można tyle samo, co w 36 boxach (36 × 36 = 1296),
// żeby dało się otworzyć np. półtora boxu (54 paczki). 1296 to też limit serwera (ADR-017).
const PACKS_PER_BOX = 36
const MAX_BOX_COUNT = 36
const PRODUCTS = [
  {
    key: 'pack',
    name: 'Booster Pack',
    description: 'single pack',
    packsPerUnit: 1,
    maxCount: MAX_BOX_COUNT * PACKS_PER_BOX,
    counterLabel: 'Number of packs',
  },
  {
    key: 'box',
    name: 'Booster Box',
    description: `${PACKS_PER_BOX} packs`,
    packsPerUnit: PACKS_PER_BOX,
    maxCount: MAX_BOX_COUNT,
    counterLabel: 'Number of boxes',
  },
]
const QUICK_PACK_COUNTS = [1, 3, 6, 12]

const sets = ref([])
const selectedSetCode = ref('')
const selectedProductKey = ref('pack')
const count = ref(3)

const { isLoading: isLoadingSets, errorMessage: setsErrorMessage, run: runSetsAction } = useAction()
const { isLoading: isOpening, errorMessage: openErrorMessage, run: runOpenAction } = useAction()

const openedCards = ref([])
const openedDescription = ref('')
// karta pokazana w podglądzie na środku ekranu; null, gdy podgląd jest zamknięty
const previewCard = ref(null)
const { sortKey, isDescending, isGrouped, items, uniqueCount, rarityCounts } = useCardList(openedCards)

const selectedSet = computed(() => sets.value.find((set) => set.code === selectedSetCode.value))
const selectedProduct = computed(() => PRODUCTS.find((product) => product.key === selectedProductKey.value))
const summaryText = computed(() => `${count.value} × ${selectedProduct.value.name}`)
// liczba paczek na scenie: Booster Box pokazuje paczki, z których się składa (1 box = 36 paczek)
const stagePackCount = computed(() => count.value * selectedProduct.value.packsPerUnit)
const totalCardsText = computed(() => {
  const packCount = count.value * selectedProduct.value.packsPerUnit
  return formatCardCount(packCount * selectedSet.value.cardsPerPack)
})

async function loadSets() {
  const loadedSets = await runSetsAction(getSets, 'Could not load the list of sets. Refresh the page.')
  if (loadedSets && loadedSets.length > 0) {
    sets.value = loadedSets
    selectedSetCode.value = loadedSets[0].code
  }
}

async function openSelectedProduct() {
  const set = selectedSet.value
  const packCount = count.value * selectedProduct.value.packsPerUnit
  // Jedno zapytanie na wszystkie paczki; serwer zwraca listę paczek, a wynik pokazuje wszystkie karty razem.
  const packs = await openPacks(set.code, set.boosterTypes[0], packCount)
  return packs.flatMap((pack) => pack.cards)
}

async function onOpen() {
  const description = `${summaryText.value} · ${selectedSet.value.name}`
  const cards = await runOpenAction(openSelectedProduct, 'Could not open the pack. Please try again.')
  if (cards) {
    openedCards.value = cards
    openedDescription.value = description
  }
}

function clampCount(newCount, product) {
  return Math.min(Math.max(newCount, 1), product.maxCount)
}

function onCountChange(newCount) {
  count.value = clampCount(newCount, selectedProduct.value)
}

// Przy zmianie z paczek na boxy np. 54 paczki zamieniają się w 36 boxów (maksimum), a nie w 54 boxy.
function onProductSelect(productKey) {
  selectedProductKey.value = productKey
  count.value = clampCount(count.value, selectedProduct.value)
}

onMounted(loadSets)
</script>

<template>
  <MainLayout>
    <div class="open-pack-view">
      <StatusMessage v-if="isLoadingSets" class="open-pack-view__status" text="Loading sets…" />
      <StatusMessage
        v-else-if="setsErrorMessage"
        class="open-pack-view__status"
        :text="setsErrorMessage"
        variant="error"
      />
      <StatusMessage
        v-else-if="!selectedSet"
        class="open-pack-view__status"
        text="No sets loaded. Download the data with “python -m app.cli sync CODE” in the backend folder."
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
          >
            <!-- stos paczek; wyłącza się go w src/features.js, wtedy scena pokazuje trzy mockupy jak dawniej -->
            <PackPile
              v-if="IS_PACK_PILE_ENABLED"
              :set-code="selectedSet.code"
              :set-name="selectedSet.name"
              :release-year="selectedSet.releaseYear"
              :cards-per-pack="selectedSet.cardsPerPack"
              :pack-count="stagePackCount"
              :image-url="getPackImage(selectedSet.code)"
            />
          </BoosterStage>
          <OpenPackPanel
            :sets="sets"
            :selected-set-code="selectedSetCode"
            :products="PRODUCTS"
            :selected-product-key="selectedProductKey"
            :counter-label="selectedProduct.counterLabel"
            :count="count"
            :max-count="selectedProduct.maxCount"
            :quick-counts="QUICK_PACK_COUNTS"
            :summary-text="summaryText"
            :total-cards-text="totalCardsText"
            :is-opening="isOpening"
            :error-message="openErrorMessage"
            @set-select="selectedSetCode = $event"
            @product-select="onProductSelect"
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
          @card-select="previewCard = $event"
        />
      </template>
      <CardPreviewDialog :card="previewCard" @close="previewCard = null" />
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
