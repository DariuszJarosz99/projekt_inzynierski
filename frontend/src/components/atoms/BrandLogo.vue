<!-- Logo „gwiazda many” (design/logo/logo-star-a-*). Kolor obwódki zmienia się z motywem przez token. -->
<template>
  <svg class="brand-logo" viewBox="-52 -52 104 104" role="img" aria-label="MTG Pack Simulator logo">
    <g class="brand-logo__outline" transform="translate(0 4)">
      <polygon class="brand-logo__petal brand-logo__petal--white" points="0,0 -11.17,-15.37 0.00,-46.00 11.17,-15.37" />
      <polygon class="brand-logo__petal brand-logo__petal--blue" points="0,0 11.17,-15.37 43.75,-14.21 18.07,5.87" />
      <polygon class="brand-logo__petal brand-logo__petal--black" points="0,0 18.07,5.87 27.04,37.21 0.00,19.00" />
      <polygon class="brand-logo__petal brand-logo__petal--red" points="0,0 0.00,19.00 -27.04,37.21 -18.07,5.87" />
      <polygon class="brand-logo__petal brand-logo__petal--green" points="0,0 -18.07,5.87 -43.75,-14.21 -11.17,-15.37" />
      <circle class="brand-logo__center" r="5" />
    </g>
  </svg>
</template>

<style scoped>
.brand-logo {
  width: var(--size-logo);
  height: var(--size-logo);
}

.brand-logo__outline {
  stroke: var(--color-logo-outline);
  stroke-width: 2.2;
  stroke-linejoin: round;
}

.brand-logo__petal--white { fill: var(--color-mana-white); }
.brand-logo__petal--blue { fill: var(--color-mana-blue); }
.brand-logo__petal--black { fill: var(--color-mana-black); }
.brand-logo__petal--red { fill: var(--color-mana-red); }
.brand-logo__petal--green { fill: var(--color-mana-green); }

.brand-logo__center {
  fill: var(--color-logo-outline);
  stroke: none;
}
</style>
