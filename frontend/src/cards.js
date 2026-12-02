// Wspólne stałe i małe funkcje dotyczące kart, używane przez komponenty i composable.

/** Od najrzadszej do najczęstszej. */
export const RARITY_ORDER = ['mythic', 'rare', 'uncommon', 'common']

// Nazwy rzadkości zostają po angielsku, tak jak w grze (docs/design.md, sekcja 1).
export const RARITY_LABELS = {
  common: 'Common',
  uncommon: 'Uncommon',
  rare: 'Rare',
  mythic: 'Mythic',
}

/** "Rare" albo "Rare · Foil"; używają tego kafelek karty i podgląd karty. */
export function cardRarityText(card) {
  const label = RARITY_LABELS[card.rarity] ?? card.rarity
  return card.foil ? `${label} · Foil` : label
}

/** Kolejność kolorów jak w grze (WUBRG); nazwy odpowiadają tokenom --color-mana-*. */
export const MANA_COLOR_NAMES = {
  W: 'white',
  U: 'blue',
  B: 'black',
  R: 'red',
  G: 'green',
}

/** "{3}{W}{W}" → ["3", "W", "W"] */
export function parseManaCost(manaCost) {
  return [...manaCost.matchAll(/\{([^}]+)\}/g)].map((match) => match[1])
}

/** Nazwa koloru do tła ilustracji. Karta wielokolorowa bierze pierwszy kolor. */
export function cardColorName(card) {
  if (card.colors.length === 0) {
    return 'colorless'
  }
  return MANA_COLOR_NAMES[card.colors[0]]
}

/** 1 card, 2 cards, 112 cards (po angielsku liczba pojedyncza jest tylko dla 1) */
export function formatCardCount(count) {
  return count === 1 ? '1 card' : `${count} cards`
}
