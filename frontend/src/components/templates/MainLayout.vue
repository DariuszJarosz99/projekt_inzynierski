<script setup>
import TopBar from '../organisms/TopBar.vue'
</script>

<template>
  <div class="main-layout">
    <div class="main-layout__background" aria-hidden="true"></div>
    <TopBar class="main-layout__top-bar" />
    <main class="main-layout__content">
      <slot />
    </main>
    <footer class="main-layout__footer">
      Projekt nieoficjalny: Fan Content dozwolony przez Fan Content Policy. Nie jest zatwierdzony ani wspierany
      przez Wizards of the Coast. Obrazy kart i symbole many należą do Wizards of the Coast, LLC.
      Obrazy kart pochodzą ze Scryfall, dane kart z MTGJSON.
    </footer>
  </div>
</template>

<style scoped>
/* Obraz w tle zaczyna się pod górnym paskiem i zostaje w miejscu przy przewijaniu.
   overflow: hidden przycina rozmyte krawędzie obrazu, żeby nie wchodziły na pasek. */
.main-layout__background {
  position: fixed;
  z-index: -1;
  top: var(--size-topbar-height);
  right: 0;
  bottom: 0;
  left: 0;
  overflow: hidden;
  pointer-events: none;
}

/* Sam obraz: większy od obszaru o dwa promienie rozmycia, żeby przy krawędziach nie było jasnej poświaty.
   Szerokość obrazu to 125% obszaru (czyli widać środkowe 80%, po 10% ucięte z każdej strony).
   Gdy obszar jest wyższy niż obraz w tej skali, max() powiększa obraz tak, żeby z góry i z dołu też ucinało
   co najmniej 10%. Proporcje obrazu się nie zmieniają, więc nic się nie rozciąga. */
.main-layout__background::before {
  content: "";
  position: absolute;
  inset: calc(-2 * var(--background-art-blur));
  background-image: url("../../assets/background-landscape.png");
  background-repeat: no-repeat;
  background-position: center;
  background-size: max(
    calc(100% * var(--background-art-crop-scale)),
    calc((100vh - var(--size-topbar-height)) * var(--background-art-crop-scale) * var(--background-art-aspect-ratio))
  ) auto;
  opacity: var(--background-art-opacity);
  filter: blur(var(--background-art-blur));
}

/* Pasek zostaje u góry przy przewijaniu, więc zawsze zakrywa pas nad obrazem w tle. */
.main-layout__top-bar {
  position: sticky;
  z-index: 1;
  top: 0;
}

.main-layout__footer {
  max-width: var(--size-content);
  margin: 0 auto;
  padding: 0 var(--space-7) var(--space-7);
  /* tekst leży bezpośrednio na obrazie w tle, więc potrzebuje mocniejszego koloru niż --color-text-faint */
  color: var(--color-text-muted);
  font-size: var(--font-size-sm);
}
</style>
