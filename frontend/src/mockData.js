// Tymczasowe dane zamiast backendu. Używa ich wyłącznie api.js.
// Karty są fikcyjne (z projektu design/home/main-view-v1-results.html). Paczki są z góry ułożone,
// bo losowanie ma się odbywać tylko na serwerze (ADR-008), a nie w przeglądarce.

/** @type {import('./api.js').CardSet[]} */
export const MOCK_SETS = [
  { code: 'DMU', name: 'Dominaria United', releaseYear: 2022, cardsPerPack: 14, boosterTypes: ['default'] },
  { code: 'SAM', name: 'Wydanie przykładowe', releaseYear: 2026, cardsPerPack: 14, boosterTypes: ['default'] },
]

function card(uuid, name, rarity, manaCost, manaValue, colors, type) {
  return { uuid, name, rarity, manaCost, manaValue, colors, type, imageUrl: null }
}

const CARDS = [
  card('m-01', 'Seraph of the Dawnspire', 'mythic', '{3}{W}{W}', 5, ['W'], 'Creature — Angel'),
  card('r-01', 'Archive of Lost Tides', 'rare', '{1}{U}{U}', 3, ['U'], 'Artifact'),
  card('r-02', 'Thornwood Colossus', 'rare', '{4}{G}{G}', 6, ['G'], 'Creature — Giant'),
  card('u-01', 'Ashen Reliquary', 'uncommon', '{2}', 2, [], 'Artifact'),
  card('u-02', 'Ember Duelist', 'uncommon', '{1}{R}{R}', 3, ['R'], 'Creature — Human Warrior'),
  card('u-03', 'Gravebloom Witch', 'uncommon', '{1}{B}{B}', 3, ['B'], 'Creature — Human Warlock'),
  card('u-04', 'Ironbark Sentinel', 'uncommon', '{2}{G}{G}', 4, ['G'], 'Creature — Treefolk'),
  card('u-05', 'Skyward Herald', 'uncommon', '{1}{W}', 2, ['W'], 'Creature — Bird Soldier'),
  card('u-06', 'Storm Choir', 'uncommon', '{2}{R}{R}', 4, ['R'], 'Sorcery'),
  card('u-07', 'Tidecaller Adept', 'uncommon', '{1}{U}', 2, ['U'], 'Creature — Merfolk Wizard'),
  card('c-01', 'Cinder Pup', 'common', '{R}', 1, ['R'], 'Creature — Elemental Dog'),
  card('c-02', 'Bog Lurker', 'common', '{1}{B}', 2, ['B'], 'Creature — Horror'),
  card('c-03', 'Carrion Pecker', 'common', '{B}', 1, ['B'], 'Creature — Bird'),
  card('c-04', 'Dawnfield Squire', 'common', '{W}', 1, ['W'], 'Creature — Human Soldier'),
  card('c-05', 'Drowned Whisper', 'common', '{U}', 1, ['U'], 'Instant'),
  card('c-06', 'Fernstalk Ranger', 'common', '{1}{G}', 2, ['G'], 'Creature — Elf Scout'),
  card('c-07', 'Mistbound Scholar', 'common', '{1}{U}', 2, ['U'], 'Creature — Human Wizard'),
  card('c-08', 'Mossback Elk', 'common', '{1}{G}{G}', 3, ['G'], 'Creature — Elk'),
  card('c-09', 'Quarry Brawler', 'common', '{1}{R}{R}', 3, ['R'], 'Creature — Human Warrior'),
  card('c-10', 'Plains', 'common', '', 0, [], 'Basic Land — Plains'),
]

const CARDS_BY_UUID = new Map(CARDS.map((card) => [card.uuid, card]))

// Każda paczka to 14 pozycji: [uuid, foil].
const PACKS = [
  [
    ['m-01', false], ['u-03', false], ['u-07', false], ['u-01', false],
    ['c-02', false], ['c-04', false], ['c-04', false], ['c-07', false], ['c-08', false],
    ['c-01', false], ['c-05', false], ['c-09', false], ['c-01', true], ['c-10', false],
  ],
  [
    ['r-01', false], ['u-02', false], ['u-03', false], ['u-05', false],
    ['c-02', false], ['c-03', false], ['c-04', false], ['c-06', false], ['c-07', false],
    ['c-08', false], ['c-09', false], ['c-05', false], ['c-04', false], ['c-10', false],
  ],
  [
    ['r-02', false], ['u-04', false], ['u-06', false], ['u-07', false],
    ['c-01', false], ['c-03', false], ['c-05', false], ['c-06', false], ['c-08', false],
    ['c-09', false], ['c-02', false], ['c-07', false], ['c-04', true], ['c-10', false],
  ],
]

let nextPackIndex = 0

/** Zwraca kolejną z przygotowanych paczek (po kolei, w kółko). */
export function takeNextMockPack() {
  const pack = PACKS[nextPackIndex]
  nextPackIndex = (nextPackIndex + 1) % PACKS.length
  return pack.map(([uuid, foil]) => ({ ...CARDS_BY_UUID.get(uuid), foil }))
}
