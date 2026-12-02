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

<style scoped>
.top-bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: var(--space-4);
  height: var(--size-topbar-height);
  padding: 0 var(--space-7);
  border-bottom: 1px solid var(--color-border);
  background: var(--color-topbar-bg);
  backdrop-filter: blur(8px);
}

.top-bar__brand {
  display: flex;
  align-items: center;
  gap: var(--space-3);
  color: var(--color-text);
  text-decoration: none;
}

.top-bar__name {
  font-size: var(--font-size-base);
  font-weight: 700;
  letter-spacing: .14em;
}

.top-bar__name-suffix {
  color: var(--color-text-muted);
  font-weight: 500;
}

.top-bar__nav {
  display: flex;
  gap: var(--space-1);
}

.top-bar__link {
  padding: var(--space-2) var(--space-3);
  border-radius: var(--radius-small);
  color: var(--color-text-muted);
  font-size: var(--font-size-base);
  text-decoration: none;
}

.top-bar__link--active {
  background: var(--color-accent-bg);
  color: var(--color-accent-text);
  font-weight: 500;
}

.top-bar__link--disabled {
  color: var(--color-text-faint);
  cursor: not-allowed;
}

.top-bar__account {
  display: flex;
  align-items: center;
  gap: var(--space-2);
}

.top-bar__avatar {
  display: grid;
  place-items: center;
  width: var(--size-avatar);
  height: var(--size-avatar);
  border: 1px solid var(--color-border);
  border-radius: 50%;
  background: var(--color-surface);
  color: var(--color-text-muted);
  font-size: var(--font-size-sm);
}
</style>
