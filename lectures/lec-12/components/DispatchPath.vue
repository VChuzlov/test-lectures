<script setup lang="ts">
import StoryIcon from './StoryIcon.vue'
</script>

<template>
  <div class="dispatch" role="group" aria-label="Два прохода одного цикла">
    <span>Объект в pet</span><span>Вызов метода</span><span>Результат print</span>
    <StoryIcon kind="parrot" caption="bird" />
    <div class="method"><code>Parrot.sleep(bird)</code><small>self указывает на bird</small></div>
    <div>Попугай закрыл глаза</div>
    <StoryIcon kind="cat" caption="cat" />
    <div class="method"><code>Cat.sleep(cat)</code><small>self указывает на cat</small></div>
    <div>Кот свернулся в клубок</div>
  </div>
</template>

<style scoped>
.dispatch {
  --figure-height: 58px;
  display: grid;
  grid-template-columns: 23% 32% 45%;
  align-items: center;
  text-align: center;
  font-size: 0.94em;
  margin: 15px 0;
  row-gap: 6px;
}
.dispatch span {
  color: var(--ink-2);
  border-bottom: 1px solid var(--line);
  padding-bottom: 6px;
  font-size: 0.94em;
}
.method {
  position: relative;
  padding: 6px;
  background: var(--brand-soft);
}
.method small {
  display: block;
  margin-top: 4px;
  color: var(--ink-2);
}
.method::before, .method::after {
  content: '→';
  position: absolute;
  top: calc(50% - 0.82em);
  font-size: 1.45em;
  color: var(--brand);
}
.method::before { left: -32px; }
.method::after { right: -32px; }
</style>
