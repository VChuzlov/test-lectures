<script setup lang="ts">
import { computed } from 'vue'
const props = defineProps<{ step: number }>()
const speed = computed(() => props.step === 1 ? 30 : 0)
</script>
<template>
  <figure class="dial">
    <svg viewBox="0 0 180 114" role="img" :aria-label="'Скорость ' + speed + ' км/ч'">
      <path d="M23 87 A67 67 0 0 1 157 87" fill="none" stroke="var(--ink-muted)" stroke-width="7" />
      <g stroke="var(--ink-2)" stroke-width="2.5"><path d="M24 87 h10 M45 40 l7 7 M90 20 v10 M135 40 l-7 7 M156 87 h-10" /></g>
      <path :d="speed ? 'M90 87 L90 32' : 'M90 87 L37 87'" stroke="var(--brand)" stroke-width="5" stroke-linecap="round"/>
      <circle cx="90" cy="87" r="6" fill="var(--brand)"/>
      <g fill="var(--ink-2)" font-size="12" font-weight="700" text-anchor="middle"><text x="24" y="106">0</text><text x="90" y="15">30</text><text x="156" y="106">60</text></g>
    </svg>
    <figcaption><b>{{ speed }} км/ч</b><br>{{ step === 0 ? 'после создания' : step === 1 ? 'после go(30)' : 'после brake(50)' }}</figcaption>
  </figure>
</template>
<style scoped>
.dial {margin:0;text-align:center} .dial svg text {font-family:system-ui,sans-serif;font-size:12px;font-weight:650;} svg {display:block;width:100%;height:115px} figcaption {color:var(--ink-2);font-size:.84em;line-height:1.4} b {font-size:1.25em;color:var(--ink)}
</style>
