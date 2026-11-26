<script setup>
import jobsData from '@/data/jobs.json'
import portfolioData from '@/data/portfolio.json'
import HomeNavigation from '@/views/home/HomeNavigation.vue'
import HomeHero from '@/views/home/HomeHero.vue'
import CaseStudySection from '@/views/home/CaseStudySection.vue'
import ProjectGallery from '@/views/home/ProjectGallery.vue'
import ToolkitSection from '@/views/home/ToolkitSection.vue'
import CareerSection from '@/views/home/CareerSection.vue'
import ContactSection from '@/views/home/ContactSection.vue'
import { caseStudies } from '@/data/caseStudies.js'

const projects = portfolioData.slice(0, 6)
const jobs = jobsData
</script>

<template>
  <main class="profile">
    <HomeNavigation />
    <HomeHero />
    <CaseStudySection v-for="study in caseStudies" :key="study.name" :study="study" />
    <ProjectGallery :projects="projects" />
    <ToolkitSection />
    <CareerSection :jobs="jobs" />
    <ContactSection />
  </main>
</template>
