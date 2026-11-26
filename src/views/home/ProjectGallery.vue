<script setup>
import { getImageURL } from '@/helpers/images.js'
import { vReveal } from '@/directives/reveal.js'

defineProps({
  projects: { type: Array, default: () => [] },
})
</script>

<template>
  <section id="work" class="project-gallery">
    <div v-reveal class="section-heading">
      <div class="eyebrow">MORE SELECTED WORK</div>
      <h2>A range of products and platforms.</h2>
    </div>
    <div class="project-grid">
      <article v-for="project in projects" :key="project.title" v-reveal class="project-card">
        <img :src="getImageURL(project.imageName)" :alt="`${project.title} project screenshot`" loading="lazy">
        <div><span>{{ project.type }}</span><h3>{{ project.title }}</h3></div>
      </article>
    </div>
  </section>
</template>
