// Jedyne miejsce z zapytaniami do backendu (ADR-003).
// Backend jeszcze nie istnieje, więc funkcje zwracają dane z mockData.js. Kształt danych jest taki,
// jaki ma zwracać backend; po jego powstaniu zmienia się tylko wnętrze tych funkcji.

import { MOCK_SETS, takeNextMockPack } from './mockData.js'

/**
 * @typedef {Object} CardSet
 * @property {string} code
 * @property {string} name
 * @property {number} releaseYear
 * @property {number} cardsPerPack
 * @property {string[]} boosterTypes
 */

/**
 * Pola manaCost, manaValue, colors i type trzeba potwierdzić na prawdziwym pliku MTGJSON.
 * @typedef {Object} Card
 * @property {string} uuid
 * @property {string} name
 * @property {'common' | 'uncommon' | 'rare' | 'mythic'} rarity
 * @property {boolean} foil
 * @property {string | null} imageUrl
 * @property {string} manaCost   np. "{3}{W}{W}"
 * @property {number} manaValue
 * @property {string[]} colors   np. ["W"]
 * @property {string} type
 */

/**
 * @typedef {Object} OpenedPack
 * @property {string} setCode
 * @property {string} boosterType
 * @property {Card[]} cards
 */

/** Docelowo: GET /api/sets. */
export async function getSets() {
  return MOCK_SETS.map((set) => ({ ...set }))
}

/**
 * Docelowo: POST /api/sets/{setCode}/boosters/{boosterType}/open.
 * @returns {Promise<OpenedPack>}
 */
export async function openPack(setCode, boosterType) {
  return { setCode, boosterType, cards: takeNextMockPack() }
}
