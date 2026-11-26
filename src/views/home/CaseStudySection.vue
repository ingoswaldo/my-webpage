<script setup>
import { vReveal } from '@/directives/reveal.js'
import { getImageURL } from '@/helpers/images.js'

defineProps({
  study: { type: Object, required: true },
})
</script>

<template>
  <section :class="['case-study', { 'case-study--reverse': study.reverse }]">
    <div v-reveal class="case-study-copy">
      <div class="eyebrow">{{ study.label }}</div>
      <h2>{{ study.name }}</h2>
      <p class="case-study-summary">{{ study.summary }}</p>

      <dl class="case-facts">
        <div><dt>My role</dt><dd>{{ study.role }}</dd></div>
        <div><dt>Stack</dt><dd>{{ study.stack }}</dd></div>
        <div v-if="study.team"><dt>Team</dt><dd>{{ study.team }}</dd></div>
        <div v-if="study.integrations"><dt>Integrations</dt><dd>{{ study.integrations }}</dd></div>
      </dl>

      <h3>The challenge</h3>
      <p>{{ study.challenge }}</p>
      <h3>{{ study.workLabel }}</h3>
      <p>{{ study.work }}</p>
      <h3>Result</h3>
      <p>{{ study.result }}</p>

      <ul class="tag-list" aria-label="Project skills">
        <li v-for="tag in study.tags" :key="tag">{{ tag }}</li>
      </ul>
    </div>
    <img v-reveal class="case-study-image" :src="getImageURL(study.image)" :alt="study.imageAlt" loading="lazy">
  </section>
</template>
