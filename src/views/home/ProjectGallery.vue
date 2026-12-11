<script setup>
import { getImageSrcSet, getImageURL } from '@/helpers/images.js'

defineProps({
  projects: { type: Array, default: () => [] },
})
</script>

<template>
  <section id="work" class="project-gallery">
    <div class="section-heading">
      <div class="eyebrow">MORE SELECTED WORK</div>
      <h2>A range of products and platforms.</h2>
    </div>
    <div class="project-grid">
      <article v-for="project in projects" :key="project.title" class="project-card">
        <img
          :src="getImageURL(project.imageName)"
          :srcset="getImageSrcSet(project.imageName)"
          sizes="(max-width: 760px) 45vw, (max-width: 1180px) 30vw, 360px"
          :alt="`${project.title} project screenshot`"
          loading="lazy"
          decoding="async"
        >
        <div><span>{{ project.type }}</span><h3>{{ project.title }}</h3></div>
      </article>
    </div>
  </section>
</template>
