<template>
  <figure class="inheritance" aria-label="Базовый класс Car и два его подкласса">
    <div class="parent"><b>Car</b><code>brand, color, speed, brake(), engine_info()</code></div>
    <svg viewBox="0 0 800 32" aria-hidden="true">
      <path d="M194 32 V19 H606 V32 M400 19 V10" />
      <path d="M390 11 L400 1 L410 11 Z" />
    </svg>
    <div class="subclasses">
      <div><b>GasolineCar</b><span>Использует <code>Car.engine_info()</code></span></div>
      <div><b>ElectricCar</b><span>Свой метод <code>engine_info()</code></span></div>
    </div>
  </figure>
</template>
<style scoped>
.inheritance { width: 800px; max-width: 100%; margin: 10px auto; text-align: center; }
.parent, .subclasses div {
  border: 1px solid var(--line);
  background: var(--surface-2);
  padding: 5px 8px;
  display: grid;
  gap: 2px;
  justify-items: center;
  font-size: 0.92em;
}
.parent { width: 455px; margin: auto; border-color: var(--brand); background: var(--brand-soft); }
.inheritance svg { display: block; width: 100%; height: 32px; fill: none; stroke: var(--ink-2); stroke-width: 2; }
.subclasses { display: grid; grid-template-columns: 1fr 1fr; gap: 24px; }
</style>
