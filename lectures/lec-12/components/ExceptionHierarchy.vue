<template>
  <figure class="exceptions" role="img" aria-label="У BaseException есть подкласс Exception. У него есть подклассы ValueError, ArithmeticError и TypeError. От ArithmeticError наследуется ZeroDivisionError.">
    <code>BaseException</code>
    <i></i>
    <code>Exception</code>
    <div class="family">
      <code>ValueError</code>
      <code class="focus">ArithmeticError</code>
      <code>TypeError</code>
    </div>
    <i class="link"></i>
    <code class="focus">ZeroDivisionError</code>
  </figure>
</template>
<style scoped>
.exceptions { display: grid; justify-items: center; margin: 12px auto; width: 92%; }
.exceptions code { text-align: center; border: 1px solid var(--line); padding: 4px 12px; width: 212px; font-size: 16px; }
.exceptions .focus { background: var(--brand-soft); border-color: var(--brand); }
.exceptions i, .family::before, .family code::before { content: ""; height: 12px; width: 2px; background: var(--ink-2); }
.exceptions .link { background: var(--brand); }
.family { display: grid; grid-template-columns: repeat(3, 1fr); justify-items: center; position: relative; width: 100%; padding-top: 24px; }
.family code { position: relative; }
.family::after { content: ""; position: absolute; left: 16.667%; right: 16.667%; top: 11px; height: 2px; background: var(--ink-2); }
.family::before, .family code::before { position: absolute; left: calc(50% - 1px); top: 0; }
.family code::before { top: -13px; }
</style>
