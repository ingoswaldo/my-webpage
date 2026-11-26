<script setup>
import { vReveal } from '@/directives/reveal.js'

defineProps({
  jobs: { type: Array, default: () => [] },
})
</script>

<template>
  <section id="career" class="career-section content-column">
    <div v-reveal class="career-heading">
      <div class="eyebrow">CAREER</div>
      <h2>Experience that spans products and teams.</h2>
    </div>
    <div class="career-list">
      <article v-for="job in jobs" :key="`${job.organization}-${job.title}-${job.start_year}`" v-reveal class="career-row">
        <span>{{ job.start_year }} — {{ job.end_year }}</span>
        <div><h3>{{ job.title }}</h3><p>{{ job.organization }}</p></div>
      </article>
    </div>
  </section>
</template>
