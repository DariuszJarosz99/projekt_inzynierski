<script setup>
import TopBar from '../organisms/TopBar.vue'
</script>

<template>
  <div class="main-layout">
    <TopBar />
    <main class="main-layout__content">
      <slot />
    </main>
    <footer class="main-layout__footer">Projekt nieoficjalny, niezwiązany z Wizards of the Coast.</footer>
  </div>
</template>
