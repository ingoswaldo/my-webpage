<script setup>

import CardWithUnderlineTitle from "@/components/cards/CardWithUnderlineTitle.vue";
import experience from "@/data/jobs.json";
import TimelineList from "@/components/lists/TimelineList.vue";
import XlContainer from "@/components/containers/XlContainer.vue";

</script>

<template>
  <xl-container class="flex | my-8 md:my-14 | px-2 sm:px-6 lg:px-8">
    <card-with-underline-title title="Experience">
      <timeline-list :jobs="experience" />
    </card-with-underline-title>
  </xl-container>
</template>
