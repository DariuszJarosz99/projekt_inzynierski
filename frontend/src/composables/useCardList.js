import { computed, ref } from 'vue'
import { MANA_COLOR_NAMES, RARITY_ORDER } from '../cards.js'

const COLOR_ORDER = Object.keys(MANA_COLOR_NAMES)

function rarityRank(card) {
  // Im rzadsza karta, tym wyższa liczba, więc "malejąco" daje najpierw Mythic.
  return RARITY_ORDER.length - RARITY_ORDER.indexOf(card.rarity)
}

function colorRank(card) {
  if (card.colors.length === 0) {
    return COLOR_ORDER.length + 1
  }
  if (card.colors.length > 1) {
    return COLOR_ORDER.length
  }
  return COLOR_ORDER.indexOf(card.colors[0])
}

const COMPARE_BY_KEY = {
  rarity: (first, second) => rarityRank(first.card) - rarityRank(second.card),
  name: (first, second) => first.card.name.localeCompare(second.card.name),
  color: (first, second) => colorRank(first.card) - colorRank(second.card),
  manaValue: (first, second) => first.card.manaValue - second.card.manaValue,
  count: (first, second) => first.count - second.count,
}

/** Łączy identyczne karty w jedną pozycję z liczbą kopii. Foil to osobna pozycja. */
function groupDuplicates(cards) {
  const itemsByKey = new Map()
  for (const card of cards) {
    const key = `${card.uuid}-${card.foil ? 'foil' : 'normal'}`
    const item = itemsByKey.get(key)
    if (item) {
      item.count += 1
    } else {
      itemsByKey.set(key, { key, card, count: 1 })
    }
  }
  return [...itemsByKey.values()]
}

function listSeparately(cards) {
  return cards.map((card, index) => ({ key: `${index}`, card, count: 1 }))
}

/**
 * Lista wylosowanych kart do wyświetlenia: grupowanie duplikatów, sortowanie i podsumowanie rzadkości.
 * @param {import('vue').Ref<import('../api.js').Card[]>} cards
 */
export function useCardList(cards) {
  const sortKey = ref('rarity')
  const isDescending = ref(true)
  const isGrouped = ref(true)

  const items = computed(() => {
    const list = isGrouped.value ? groupDuplicates(cards.value) : listSeparately(cards.value)
    const compare = COMPARE_BY_KEY[sortKey.value]
    const direction = isDescending.value ? -1 : 1
    // Przy remisie karty układają się alfabetycznie, żeby kolejność była zawsze ta sama.
    return list.sort((first, second) => direction * compare(first, second) || COMPARE_BY_KEY.name(first, second))
  })

  const uniqueCount = computed(() => groupDuplicates(cards.value).length)

  const rarityCounts = computed(() =>
    RARITY_ORDER.map((rarity) => ({
      rarity,
      count: cards.value.filter((card) => card.rarity === rarity).length,
    })),
  )

  return { sortKey, isDescending, isGrouped, items, uniqueCount, rarityCounts }
}
