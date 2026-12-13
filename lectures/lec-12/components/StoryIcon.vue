<script setup lang="ts">
import { computed, useId } from 'vue'
import coupe from '../pics/sport-coupe.png'
import roadster from '../pics/tesla-roadster.png'
const props = withDefaults(defineProps<{
  kind: 'cat' | 'parrot' | 'car' | 'electric'
  caption?: string
  coat?: 'orange' | 'gray'
  paint?: string
}>(), { caption: '', coat: 'orange', paint: '#ff0000' })
const fur = computed(() => props.coat === 'orange' ? '#ec9856' : '#94a6b0')
const stripe = computed(() => props.coat === 'orange' ? '#b85d32' : '#5e7788')
// Red bodywork can change colour while the neutral glass, rims and tyres keep their shading.
const paintFilter = 'body-paint-' + useId().replace(/[^a-zA-Z0-9_-]/g, '')
const paintMatrix = computed(() => {
  const rgb = props.paint.slice(1).match(/../g)!.map(channel => parseInt(channel, 16) / 255)
  return rgb.map(k => [k, 1 - k, 0, 0, 0].join(' ')).join(' ') + ' 0 0 0 1 0'
})
const labels = {cat:'Кот спит, свернувшись в клубок',parrot:'Попугай дремлет на жёрдочке',car:'Спортивное купе',electric:'Бирюзовый электромобиль Tesla Roadster'}
</script>
<template>
  <figure class="story-icon">
    <svg viewBox="0 0 240 140" role="img" :aria-label="labels[kind]">
      <ellipse cx="120" cy="124" rx="87" ry="5" fill="var(--surface-2)" />
      <g v-if="kind === 'cat'" stroke="#503827" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round">
        <path d="M45 103 Q35 79 56 59 Q79 34 118 43 Q157 43 179 68 Q199 92 179 111 Q155 127 110 121 Q60 128 45 103Z" :fill="fur"/>
        <path d="M90 51 q3 10 11 16 M108 48 q2 8 9 13 M124 51 q1 7 6 12" fill="none" :stroke="stripe" stroke-width="6"/>
        <path d="M140 82 L141 53 L157 64 Q168 59 178 66 L194 59 L190 86 Q191 104 174 111 Q151 118 140 103Z" :fill="fur"/>
        <path d="M145 61 l2 13 8-7 M183 70 l7-5 -2 12" fill="#e5a8a0" stroke="none"/>
        <path d="M152 88 q5 5 10 0 M173 86 q5 5 10 0" fill="none"/>
        <path d="M166 92 l5 0 -3 4Z" fill="#754637"/>
        <path d="M149 96 l-12 -2 M149 101 l-12 2 M181 94 l12 -4 M182 98 l12 0" fill="none" stroke-width="1.6"/>
        <path d="M53 83 Q49 114 89 114 Q124 115 135 98 Q141 86 130 82 Q120 80 117 90 Q114 96 103 96" :fill="fur" :stroke="stripe" stroke-width="6"/>
      </g>
      <g v-else-if="kind === 'parrot'" stroke="#344534" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round">
        <path d="M49 113 Q99 106 178 111 L196 103" fill="none" stroke="#8f6648" stroke-width="8"/>
        <path d="M113 83 L88 123 L108 114 L126 89" fill="#447d8c"/>
        <path d="M108 56 Q100 40 114 29 Q133 13 153 29 Q167 40 159 57 L151 68 Q155 96 136 105 Q111 114 103 95 Q97 81 108 56Z" fill="#80b588"/>
        <path d="M109 61 Q138 49 143 69 Q143 83 111 100 Q107 78 109 61Z" fill="#51969c"/>
        <path d="M153 40 Q173 43 168 57 Q164 52 155 53Z" fill="#f5b35e"/>
        <path d="M137 42 q6 5 12 -1" fill="none"/>
        <path d="M120 103 l-2 7 -7 2 M135 104 l-1 7 8 1" fill="none" stroke="#8a6748"/>
        <path d="M113 31 q-8 -9 -6 -14 q11 2 16 10" fill="#80b588"/>
      </g>
      <g v-else>
        <defs>
          <filter :id="paintFilter" color-interpolation-filters="sRGB">
            <feColorMatrix type="matrix" :values="paintMatrix" />
          </filter>
        </defs>
        <image v-if="kind === 'electric'" :href="roadster" x="1" y="16" width="238" height="114" />
        <image v-else :href="coupe" x="1" y="16" width="238" height="114"
               :filter="paint === '#ff0000' ? undefined : 'url(#' + paintFilter + ')'" />
      </g>
    </svg>
    <figcaption v-if="caption">{{ caption }}</figcaption>
  </figure>
</template>
<style scoped>
.story-icon {margin:0;text-align:center;min-width:0}
svg {display:block;width:100%;height:var(--figure-height,136px);margin:auto}
figcaption {color:var(--ink);font-weight:600;font-size:.88em;line-height:1.3}
</style>
