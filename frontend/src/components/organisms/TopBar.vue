<script setup>
import BaseButton from '../atoms/BaseButton.vue'
import BrandLogo from '../atoms/BrandLogo.vue'
</script>

<!-- Historia, Statystyki i konta są widoczne, ale wyłączone, dopóki nie powstaną. -->
<template>
  <header class="top-bar">
    <RouterLink class="top-bar__brand" to="/">
      <BrandLogo class="top-bar__logo" />
      <span class="top-bar__name">MTG PACK <span class="top-bar__name-suffix">SIMULATOR</span></span>
    </RouterLink>
    <nav class="top-bar__nav" aria-label="Główna nawigacja">
      <RouterLink class="top-bar__link" exact-active-class="top-bar__link--active" to="/">Otwieranie</RouterLink>
      <span class="top-bar__link top-bar__link--disabled" aria-disabled="true">Historia</span>
      <span class="top-bar__link top-bar__link--disabled" aria-disabled="true">Statystyki</span>
    </nav>
    <div class="top-bar__account" title="Konta użytkowników pojawią się później">
      <BaseButton variant="text" is-disabled>Zaloguj</BaseButton>
      <BaseButton variant="outline" is-disabled>Załóż konto</BaseButton>
      <span class="top-bar__avatar" aria-label="Gość">G</span>
    </div>
  </header>
</template>
