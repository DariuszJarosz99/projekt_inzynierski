// Jedyne miejsce z zapytaniami do backendu (ADR-003).
// W trybie deweloperskim serwer Vite przekazuje /api do backendu (vite.config.js).

const API_PREFIX = '/api'

/**
 * @typedef {Object} CardSet
 * @property {string} code
 * @property {string} name
 * @property {number} releaseYear
 * @property {number} cardsPerPack
 * @property {string[]} boosterTypes
 */

/**
 * @typedef {Object} Card
 * @property {string} uuid
 * @property {string} name
 * @property {string} rarity     common, uncommon, rare, mythic (MTGJSON zna też rzadsze wartości, np. special)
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

/** Wysyła zapytanie i zwraca odpowiedź JSON. Błąd zamienia na wyjątek z komunikatem po angielsku. */
async function request(path, options = {}) {
  let response
  try {
    response = await fetch(`${API_PREFIX}${path}`, { headers: { Accept: 'application/json' }, ...options })
  } catch {
    throw new Error('Cannot connect to the server.')
  }
  if (!response.ok) {
    throw new Error(await readErrorMessage(response))
  }
  return response.json()
}

/** Backend opisuje błąd w polu detail (FastAPI). Gdy go nie ma, podajemy sam kod odpowiedzi. */
async function readErrorMessage(response) {
  try {
    const body = await response.json()
    if (typeof body.detail === 'string') {
      return body.detail
    }
  } catch {
    // odpowiedź nie jest JSON-em, zostaje komunikat ogólny
  }
  return `The server returned an error (${response.status}).`
}

/** @returns {Promise<CardSet[]>} */
export function getSets() {
  return request('/sets')
}

/**
 * Otwiera `count` paczek jednym zapytaniem. Serwer przyjmuje od 1 do 1296 paczek (36 boxów), inaczej odpowiada 422.
 * @returns {Promise<OpenedPack[]>} jedna pozycja na każdą paczkę
 */
export function openPacks(setCode, boosterType, count) {
  const path = `/sets/${encodeURIComponent(setCode)}/boosters/${encodeURIComponent(boosterType)}/open?count=${count}`
  return request(path, { method: 'POST' })
}
