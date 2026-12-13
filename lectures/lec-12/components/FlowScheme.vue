<script setup lang="ts">
import { useId } from 'vue'

withDefaults(defineProps<{
  focus?: 'mix' | 'split'
  showProducts?: boolean
  small?: boolean
}>(), { showProducts: true })

const arrow = 'stream-arrow-' + useId().replace(/[^a-zA-Z0-9_-]/g, '')
</script>

<template>
  <svg viewBox="0 0 860 231" class="flow-scheme" :class="{ small }" role="img"
       aria-label="Потоки A и B поступают в смеситель. Поток C поступает в делитель. Выходные потоки D и E.">
    <defs>
      <marker :id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M0 0 L10 5 L0 10 Z" fill="var(--ink-2)" />
      </marker>
    </defs>
    <g class="pipe" :marker-end="'url(#' + arrow + ')'">
      <path d="M12 60 H146 L193 98" />
      <path d="M12 172 H146 L193 136" />
      <path d="M250 117 H543" />
      <path d="M613 101 L663 60 H844" />
      <path d="M613 133 L663 172 H844" />
    </g>
    <g class="equipment" :class="{ focused: focus === 'mix' }">
      <circle cx="221" cy="117" r="31" />
      <path d="M201 105 L239 129 M201 129 L239 105" />
    </g>
    <g class="equipment" :class="{ focused: focus === 'split' }">
      <rect x="548" y="83" width="64" height="68" rx="15" />
      <path d="M558 117 H574 L600 101 M574 117 L600 133" />
    </g>
    <g text-anchor="middle" class="device-name">
      <text x="221" y="191">Смеситель</text>
      <text x="580" y="191">Делитель</text>
    </g>
    <g class="stream-name">
      <text x="14" y="21">Поток A</text><text x="14" y="134">Поток B</text>
      <text x="399" y="75" text-anchor="middle">Поток C</text>
      <text x="694" y="21">Поток D</text><text x="694" y="134">Поток E</text>
    </g>
    <g class="rates">
      <text x="14" y="48">N₂ 30 · Ar 10</text><text x="14" y="160">N₂ 10 · Ar 10</text>
      <text x="399" y="101" text-anchor="middle">N₂ 40 · Ar 20</text>
      <g v-if="showProducts">
        <text v-for="row in [48, 160]" :key="row" x="694" :y="row">N₂ 20 · Ar 10</text>
      </g>
    </g>
    <text x="430" y="219" text-anchor="middle" class="legend">Массовые расходы, кг/ч · азот (N₂) · аргон (Ar)</text>
  </svg>
</template>

<style scoped>
.pipe, .equipment { fill: none; stroke: var(--ink-2); stroke-width: 2.7; stroke-linecap: round; stroke-linejoin: round; }
.equipment { fill: var(--surface-2); }
.equipment path { fill: none; }
.equipment.focused { stroke: var(--brand); stroke-width: 4; fill: var(--brand-soft); }
.stream-name { fill: var(--brand); font-weight: 700; font-size: 20px; }
.rates, .device-name { fill: var(--ink); font-size: 18px; }
.device-name { font-size: 16px; font-weight: 600; }
.legend { fill: var(--ink-2); font-size: 15px; }
</style>
