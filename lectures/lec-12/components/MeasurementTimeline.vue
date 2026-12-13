<script setup lang="ts">
const { step } = defineProps<{ step: number }>()
const duration = 300
const readings = Array.from({ length: Math.floor(duration / step) + 1 }, (_, i) => step * i)
const last = readings[readings.length - 1]
const position = (seconds: number) => 50 + seconds * 2.5
</script>

<template>
  <svg class="timeline" viewBox="0 0 860 144" role="img"
       :aria-label="'Моменты измерений в секундах: ' + readings.join(', ') + '. Конец опыта через 300 секунд.'">
    <path d="M50 72 H800" stroke="var(--line)" stroke-width="6" />
    <g v-for="(time, i) in readings" :key="time">
      <g v-if="i">
        <line :x1="position(time - step)" :x2="position(time)" y1="72" y2="72" stroke="var(--brand)" stroke-width="5" />
        <text :x="position(time - step / 2)" y="56" class="gap">{{ step }} с</text>
      </g>
      <text :x="position(time)" y="26">Замер {{ i + 1 }}</text>
      <circle :cx="position(time)" cy="72" r="8" fill="var(--brand)" />
      <text :x="position(time)" y="103">{{ time }} с</text>
    </g>
    <g v-if="last < duration">
      <line :x1="position(last) + 10" x2="800" y1="72" y2="72" stroke="var(--accent-warn)" stroke-dasharray="7 6" stroke-width="4" />
      <text :x="position((last + duration) / 2)" y="56" class="rest">{{ duration - last }} с</text>
      <path d="M800 61 V83" stroke="var(--ink)" stroke-width="3" />
      <text x="800" y="103">300 с</text>
    </g>
    <text x="50" y="132" class="gap">Начало</text>
    <text x="800" y="132" class="gap">Конец</text>
  </svg>
</template>

<style scoped>
.timeline { display: block; width: 100%; margin: 12px 0; }
text { text-anchor: middle; font-weight: 600; fill: var(--ink); font-size: 17px; }
.gap { fill: var(--ink-2); font-weight: 400; }
.rest { fill: var(--accent-warn); }
</style>
