<script setup>
import { computed } from 'vue'
import PackMockup from '../molecules/PackMockup.vue'

// Stos paczek na scenie boostera (projekt: design/home/main-view-v1-pack-image.html).
// Włączany przełącznikiem IS_PACK_PILE_ENABLED w src/features.js.
//  - wachlarz: najwyżej 3 paczki; przednia stoi zawsze w tym samym miejscu, kolejne lekko w prawo, w górę i obrócone,
//  - paczki 4..36: mniejsze, rzucone w nieładzie po całej scenie na stałych miejscach (SCATTER_SLOTS),
//  - powyżej 36 paczek nic nie przybywa; dokładną liczbę pokazuje znacznik „× N” sceny.
// Gdy wydanie ma zdjęcie paczki (imageUrl), wszystkie paczki to to zdjęcie; bez zdjęcia pokazuje się mockup.
const props = defineProps({
  setCode: { type: String, required: true },
  setName: { type: String, required: true },
  releaseYear: { type: Number, required: true },
  cardsPerPack: { type: Number, required: true },
  // liczba paczek do pokazania (Booster Box = 36 paczek na box)
  packCount: { type: Number, required: true },
  // adres zdjęcia paczki; pusty tekst = mockup
  imageUrl: { type: String, default: '' },
})

const FAN_PACK_COUNT = 3
const MAX_VISIBLE_PACKS = 36

// Miejsca paczek rzuconych w tle: [przesunięcie od środka sceny w poziomie (px), w pionie (px), obrót (°), skala].
// Lista wygenerowana raz (siatka 6 × 6 na całej scenie z losowym przesunięciem, obrotem i skalą) i wpisana na stałe,
// żeby paczka nie zmieniała miejsca przy każdej zmianie licznika. Kolejne miejsce to zawsze to, gdzie na scenie jest
// najwięcej wolnego miejsca, więc przy każdej liczbie paczki są rozłożone po całej scenie.
// 33 miejsca + 3 paczki w wachlarzu = 36 paczek.
const SCATTER_SLOTS = [
  [226, -215, 151, 0.79], [-215, -225, 168, 0.82], [-229, 182, -35, 0.81], [180, 216, 162, 0.76],
  [-203, -49, 56, 0.76], [51, -209, 132, 0.73], [209, -43, -150, 0.75], [-66, 189, -33, 0.74],
  [-119, 35, -54, 0.77], [97, 132, 74, 0.73], [-52, -105, 49, 0.77], [-61, -226, -38, 0.83],
  [224, 66, 40, 0.82], [42, 226, -38, 0.8], [150, -144, 3, 0.8], [-144, -138, 14, 0.83],
  [-38, 99, -103, 0.73], [-230, 41, -103, 0.75], [118, -27, -61, 0.72], [31, -118, 121, 0.74],
  [57, 52, -36, 0.72], [136, -217, 34, 0.78], [216, -118, 132, 0.79], [27, 127, -116, 0.8],
  [204, 132, 83, 0.83], [-59, -36, 155, 0.8], [38, -52, -153, 0.77], [-231, 119, 168, 0.82],
  [-96, 98, 20, 0.77], [-197, -147, 21, 0.73], [-116, -16, 144, 0.77], [-127, -187, -83, 0.73],
  [104, 40, -74, 0.77],
]

// Nazwy paczek w wachlarzu według głębokości (0 = przednia). Mockup: przód z opisem, potem dwie gładkie paczki;
// zdjęcie: przednia z cieniem, dalsze coraz ciemniejsze.
const FAN_VARIANTS = ['front', 'back', 'back-far']

const visiblePackCount = computed(() => Math.min(props.packCount, MAX_VISIBLE_PACKS))

// Głębokości paczek w wachlarzu od najdalszej do przedniej (0), bo w HTML późniejszy element leży na wierzchu.
const fanDepths = computed(() => {
  const fanCount = Math.min(visiblePackCount.value, FAN_PACK_COUNT)
  return Array.from({ length: fanCount }, (_, index) => fanCount - 1 - index)
})

const scatterSlots = computed(() => SCATTER_SLOTS.slice(0, visiblePackCount.value - fanDepths.value.length))

const label = computed(() => `${props.packCount} × Booster Pack, ${props.setName}`)

// Położenie paczki w tle przekazane do CSS przez zmienne; transformację składa klasa pack-pile__scatter-pack.
function scatterStyle([x, y, rotation, scale]) {
  return { '--pack-x': `${x}px`, '--pack-y': `${y}px`, '--pack-rotation': `${rotation}deg`, '--pack-scale': scale }
}
</script>

<template>
  <div class="pack-pile">
    <!-- zmiana wydania: cała scena znika, potem pojawia się nowa -->
    <Transition name="pack-pile-swap" mode="out-in">
      <div :key="setCode" class="pack-pile__scene">
        <!-- paczki w tle; nowa paczka „spada” na swoje miejsce, usunięta unosi się i znika -->
        <TransitionGroup v-if="imageUrl" tag="div" class="pack-pile__scatter" name="pack-pile-throw" aria-hidden="true">
          <img
            v-for="(slot, index) in scatterSlots"
            :key="index"
            class="pack-pile__scatter-pack pack-pile__scatter-pack--photo"
            :style="scatterStyle(slot)"
            :src="imageUrl"
            alt=""
            draggable="false"
          />
        </TransitionGroup>
        <TransitionGroup v-else tag="div" class="pack-pile__scatter" name="pack-pile-throw" aria-hidden="true">
          <PackMockup
            v-for="(slot, index) in scatterSlots"
            :key="index"
            class="pack-pile__scatter-pack pack-pile__scatter-pack--mockup"
            :style="scatterStyle(slot)"
            :set-code="setCode"
            :set-name="setName"
            :release-year="releaseYear"
            :cards-per-pack="cardsPerPack"
            product-name="Booster Pack"
          />
        </TransitionGroup>

        <!-- wachlarz na środku sceny -->
        <TransitionGroup
          v-if="imageUrl"
          tag="div"
          class="pack-pile__fan"
          name="pack-pile-fan"
          role="img"
          :aria-label="label"
        >
          <img
            v-for="depth in fanDepths"
            :key="depth"
            class="pack-pile__fan-pack"
            :class="[`pack-pile__fan-pack--depth-${depth}`, `pack-pile__fan-pack--photo-${FAN_VARIANTS[depth]}`]"
            :src="imageUrl"
            alt=""
            draggable="false"
          />
        </TransitionGroup>
        <TransitionGroup
          v-else
          tag="div"
          class="pack-pile__fan"
          name="pack-pile-fan"
          role="img"
          :aria-label="label"
        >
          <PackMockup
            v-for="depth in fanDepths"
            :key="depth"
            class="pack-pile__fan-pack"
            :class="`pack-pile__fan-pack--depth-${depth}`"
            :variant="FAN_VARIANTS[depth]"
            :set-code="setCode"
            :set-name="setName"
            :release-year="releaseYear"
            :cards-per-pack="cardsPerPack"
            product-name="Booster Pack"
          />
        </TransitionGroup>

        <span v-if="!imageUrl" class="pack-pile__caption">Placeholder pack · no image for this set yet</span>
      </div>
    </Transition>
  </div>
</template>

<style scoped>
.pack-pile {
  position: absolute;
  inset: 0;
}

.pack-pile__scene {
  position: absolute;
  inset: 0;
  display: grid;
  place-items: center;
}

/* ----- paczki rzucone w tle ----- */
.pack-pile__scatter {
  position: absolute;
  inset: 0;
}

.pack-pile__scatter-pack {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%) translate(var(--pack-x), var(--pack-y)) rotate(var(--pack-rotation))
    scale(var(--pack-scale));
}

.pack-pile__scatter-pack--photo {
  height: var(--size-pack-photo-height);
  aspect-ratio: var(--pack-photo-aspect-ratio);
  filter: var(--filter-pack-pile-photo);
  user-select: none;
}

/* mockup ma ten sam rozmiar co zdjęcie paczki */
.pack-pile__scatter-pack--mockup {
  width: calc(var(--size-pack-photo-height) * var(--pack-photo-aspect-ratio));
  height: var(--size-pack-photo-height);
  box-shadow: var(--shadow-pack-pile-mockup);
  filter: var(--filter-pack-pile-mockup);
}

/* nowa paczka startuje nad środkiem sceny, mniejsza i obrócona, i opada na swoje miejsce;
   usuwana paczka robi to samo w odwrotną stronę: unosi się nad środek sceny i znika */
.pack-pile-throw-enter-active {
  transition:
    transform var(--pack-throw-duration) cubic-bezier(.2, .8, .3, 1.1),
    opacity var(--pack-throw-duration) ease;
}

.pack-pile-throw-leave-active {
  transition:
    transform var(--pack-throw-duration) ease-in,
    opacity var(--pack-throw-duration) ease-in;
}

.pack-pile-throw-enter-from,
.pack-pile-throw-leave-to {
  opacity: 0;
  transform: translate(-50%, -50%) translate(0, -40px) rotate(calc(var(--pack-rotation) - 25deg)) scale(.75);
}

/* ----- wachlarz ----- */
/* przesunięcie całego wachlarza: środek trzech paczek wypada na środku sceny, a przednia nie zmienia miejsca;
   zdjęcie i mockup mają ten sam rozmiar */
.pack-pile__fan {
  position: relative;
  z-index: 1;
  width: calc(var(--size-pack-photo-height) * var(--pack-photo-aspect-ratio));
  height: var(--size-pack-photo-height);
  transform: translate(-17px, 13px);
}

.pack-pile__fan-pack {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  object-fit: contain;
  user-select: none;
}

/* przesunięcia i obroty jak w dotychczasowej scenie (BoosterStage) */
.pack-pile__fan-pack--depth-1 {
  transform: translate(18px, -14px) rotate(4deg);
}

.pack-pile__fan-pack--depth-2 {
  transform: translate(34px, -26px) rotate(8deg);
}

.pack-pile__fan-pack--photo-front {
  filter: var(--shadow-pack-photo);
}

.pack-pile__fan-pack--photo-back {
  filter: var(--filter-pack-fan-back);
}

.pack-pile__fan-pack--photo-back-far {
  filter: var(--filter-pack-fan-back-far);
}

.pack-pile-fan-enter-active,
.pack-pile-fan-leave-active {
  transition: opacity var(--pack-fan-duration) ease;
}

.pack-pile-fan-enter-from,
.pack-pile-fan-leave-to {
  opacity: 0;
}

/* ----- podpis przy mockupie ----- */
.pack-pile__caption {
  position: absolute;
  z-index: 2;
  bottom: var(--space-5);
  left: var(--space-5);
  padding: var(--space-1) var(--space-3);
  border-radius: var(--radius-pill);
  background: var(--color-stage-caption-bg);
  color: var(--color-pack-detail);
  font-family: var(--font-mono);
  font-size: var(--font-size-xs);
}

/* ----- zmiana wydania ----- */
.pack-pile-swap-enter-active,
.pack-pile-swap-leave-active {
  transition:
    opacity var(--pack-swap-duration) ease,
    transform var(--pack-swap-duration) ease;
}

.pack-pile-swap-enter-from,
.pack-pile-swap-leave-to {
  opacity: 0;
  transform: translateY(10px) scale(.98);
}
</style>
