<script setup>
import portfolio from "@/data/portfolio.json";
import SlideImageList from "@/components/lists/SlideImageList.vue";
import CardWithBlueBackground from "@/components/cards/CardWithBlueBackground.vue";

</script>

<template>
  <card-with-blue-background >
    <h3 class="text-4xl text-white font-medium">Portfolio</h3>
    <slide-image-list :slides="portfolio" />
  </card-with-blue-background>
</template>
