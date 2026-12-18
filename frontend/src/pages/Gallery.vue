<template>
  <div>
    <section class="page-hero">
      <div class="container">
        <div class="breadcrumb"><RouterLink to="/">Home</RouterLink><span>/</span><span>Gallery</span></div>
        <span class="tag">// Moments captured</span>
        <h1 class="page-hero-title">Gallery</h1>
        <p class="page-hero-sub">Workshops, robot builds, competitions, and team memories from Yantra.</p>
      </div>
    </section>

    <section class="section">
      <div class="container">

        <div class="content-section-head">
          <span class="tag">// Yantra visual archive</span>
          <h2 class="section-title">Builds, people, moments</h2>
          <p class="section-subtitle">A closer look at the workshops, robots, and community behind Yantra.</p>
        </div>

        <div class="filter-tabs">
          <button
            v-for="tab in galleryTabs"
            :key="tab.value"
            class="filter-tab"
            :class="{ active: activeFilter === tab.value }"
            @click="activeFilter = tab.value"
          >{{ tab.label }}</button>
        </div>

        <RoboticsLoader v-if="galleryLoading" compact label="Syncing gallery" />
        <StatusBadge v-else-if="galleryError" tone="error" :label="galleryError" />
        <EmptyState v-else-if="activeFilter !== 'all' && !visibleManagedImages.length && galleryTabs.some((tab) => tab.value === activeFilter && !['workshops', 'robots', 'competitions', 'team'].includes(tab.value))" title="No images in this collection" message="Choose another category or check back after the next Yantra event." />
        <template v-if="visibleManagedImages.length">
          <span class="tag">// Added by Yantra</span>
          <h2 class="section-title reveal" style="margin-bottom:24px">{{ activeFilter === 'all' ? 'Latest moments' : activeFilter }}</h2>
          <div class="gallery-grid-main" style="margin-bottom:48px">
            <div class="gallery-item-main reveal" v-for="image in visibleManagedImages" :key="image.id">
              <img :src="image.image_url" :alt="image.caption || 'Yantra gallery image'">
              <div class="gallery-overlay"><div class="gallery-overlay-title">{{ image.caption }}</div><div class="gallery-overlay-sub">{{ image.category }}</div></div>
            </div>
          </div>
        </template>

        <template v-if="activeFilter === 'all' || activeFilter === 'workshops'">
          <span class="tag">// Workshops</span>
          <h2 class="section-title reveal" style="margin-bottom:24px;">Workshop Sessions</h2>
          <div class="gallery-grid-main" style="margin-bottom:48px;">
            <div class="gallery-item-main large reveal">
              <img :src="mediaUrl('/img/gallery/workshop_1.jpeg')" alt="Drone Workshop">
              <div class="gallery-overlay">
                <div class="gallery-overlay-title">Drone Workshop at 8 maratha LI</div>
                <div class="gallery-overlay-sub">2025 · 20 participants</div>
              </div>
            </div>
            <div class="gallery-item-main reveal">
              <img :src="mediaUrl('/img/gallery/Workshop_4.png')" alt="The ePlane Company CDO">
              <div class="gallery-overlay">
                <div class="gallery-overlay-title">The ePlane Company CDO</div>
                <div class="gallery-overlay-sub">2026 · Discussion</div>
              </div>
            </div>
            <div class="gallery-item-main reveal">
              <img :src="mediaUrl('/img/gallery/Workshop_3.jpeg')" alt="Online Workshop">
              <div class="gallery-overlay">
                <div class="gallery-overlay-title">Online Workshop</div>
                <div class="gallery-overlay-sub">2025 · Intro to</div>
              </div>
            </div>
            <div class="gallery-item-main reveal">
              <img :src="mediaUrl('/img/gallery/Workshop_2(1).jpeg')" alt="Workshop @paradox">
              <div class="gallery-overlay">
                <div class="gallery-overlay-title">Workshop @paradox</div>
                <div class="gallery-overlay-sub">2025 · Brainstorm</div>
              </div>
            </div>
            <div class="gallery-item-main reveal">
              <img :src="mediaUrl('/img/gallery/Workshop_5.jpeg')" alt="Robotics for students">
              <div class="gallery-overlay">
                <div class="gallery-overlay-title">Robotics for students</div>
                <div class="gallery-overlay-sub">2025 · Hands-on</div>
              </div>
            </div>
          </div>
        </template>

        <template v-if="activeFilter === 'all' || activeFilter === 'robots'">
          <span class="tag">// Robots</span>
          <h2 class="section-title reveal" style="margin-bottom:24px;">Robot Builds</h2>
          <div class="gallery-grid-main" style="margin-bottom:48px;">
            <div class="gallery-item-main reveal">
              <img :src="mediaUrl('/img/gallery/proj_1.jpg')" alt="Dice Ball">
              <div class="gallery-overlay">
                <div class="gallery-overlay-title">Dice Ball</div>
                <div class="gallery-overlay-sub">IIT Kanpur HIVE lab</div>
              </div>
            </div>
            <div class="gallery-item-main large reveal">
              <img :src="mediaUrl('/img/gallery/proj_3.jpg')" alt="Working on swarings">
              <div class="gallery-overlay">
                <div class="gallery-overlay-title">Working on swarings</div>
                <div class="gallery-overlay-sub">IIT Kanpur HIVE lab</div>
              </div>
            </div>
            <div class="gallery-item-main reveal">
              <img :src="mediaUrl('/img/gallery/proj_2.jpg')" alt="VR mouth Tracker">
              <div class="gallery-overlay">
                <div class="gallery-overlay-title">VR mouth Tracker</div>
                <div class="gallery-overlay-sub">IIT Kanpur HIVE lab</div>
              </div>
            </div>
            <div class="gallery-item-main reveal">
              <img :src="mediaUrl('/img/gallery/proj_4.jpg')" alt="Custom PCB v2">
              <div class="gallery-overlay">
                <div class="gallery-overlay-title">Custom PCB v2</div>
                <div class="gallery-overlay-sub">IIT Kanpur HIVE lab</div>
              </div>
            </div>
          </div>
        </template>

        <template v-if="activeFilter === 'all' || activeFilter === 'competitions'">
          <span class="tag">// Competitions</span>
          <div style="margin-bottom:48px;">
            <h2 class="section-title reveal" style="margin-bottom:16px;">Robo Dominion</h2>
            <div class="competition-showcase reveal">
              <div class="competition-panel">
                <div class="competition-text">
                  <span class="competition-eyebrow">Competition Highlights</span>
                  <p>Moments from Robo Dominion, featuring key photos and action-packed videos.</p>
                </div>
                <div class="competition-media-grid">
                  <div class="media-card reveal" v-for="image in roboDominionImages" :key="image.name">
                    <img :src="image.src" :alt="image.alt">
                  </div>
                  <div class="media-card reveal" v-for="video in roboDominionVideos" :key="video.name">
                    <video :src="video.src" :poster="roboDominionPoster" controls playsinline preload="metadata"></video>
                  </div>
                </div>
              </div>
            </div>
          </div>

          <div>
            <h3 class="section-title reveal" style="margin-bottom:16px;">Other Highlights</h3>
            <div class="gallery-grid-main reveal">
              <div class="gallery-item-main reveal" v-for="image in otherCompetitionImages" :key="image.src">
                <img :src="image.src" :alt="image.alt">
                <div class="gallery-overlay">
                  <div class="gallery-overlay-title">{{ image.title }}</div>
                </div>
              </div>
            </div>
          </div>
        </template>

        <template v-if="activeFilter === 'all' || activeFilter === 'team'">
          <span class="tag">// Team</span>
          <h2 class="section-title reveal" style="margin-bottom:24px;">Team Activities</h2>
          <div class="gallery-grid-main">
            <div class="gallery-item-main reveal">
              <img :src="mediaUrl('/img/gallery/Team_2.jpeg')" alt="Meetup with Ms Bharti @ IITK">
              <div class="gallery-overlay">
                <div class="gallery-overlay-title">Meetup with Ms Bharti @ IITK</div>
                <div class="gallery-overlay-sub"></div>
              </div>
            </div>
            <div class="gallery-item-main reveal">
              <img :src="mediaUrl('/img/gallery/Team_3.jpeg')" alt="Meetup @ paradox">
              <div class="gallery-overlay">
                <div class="gallery-overlay-title">Meetup @ paradox</div>
                <div class="gallery-overlay-sub"></div>
              </div>
            </div>
            <div class="gallery-item-main large reveal">
              <img :src="mediaUrl('/img/gallery/Team_1.jpeg')" alt="RRCC Backend">
              <div class="gallery-overlay">
                <div class="gallery-overlay-title">RRCC Backend</div>
                <div class="gallery-overlay-sub">updating backend</div>
              </div>
            </div>
            <div class="gallery-item-main reveal">
              <img :src="mediaUrl('/img/gallery/Team_4.jpeg')" alt="Meetup with Prof Jankiraman">
              <div class="gallery-overlay">
                <div class="gallery-overlay-title">Meetup with Prof Jankiraman</div>
                <div class="gallery-overlay-sub"></div>
              </div>
            </div>
          </div>
        </template>

      </div>
    </section>
  </div>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue'
import { RouterLink } from 'vue-router'
import apiClient from '../services/api'
import { mediaUrl } from '../services/media'
import { useScrollReveal } from '../composables/useScrollReveal'
import RoboticsLoader from '../components/RoboticsLoader.vue'
import StatusBadge from '../components/StatusBadge.vue'
import EmptyState from '../components/EmptyState.vue'

useScrollReveal()

const activeFilter = ref('all')
const managedImages = ref([])
const galleryLoading = ref(true)
const galleryError = ref('')
const galleryTabs = computed(() => {
  const categories = [...new Set(managedImages.value.map((image) => image.category).filter(Boolean))]
  return [...tabs, ...categories.filter((category) => !tabs.some((tab) => tab.value === category)).map((category) => ({ value: category, label: category }))]
})
const visibleManagedImages = computed(() => activeFilter.value === 'all' ? managedImages.value : managedImages.value.filter((image) => image.category === activeFilter.value))
onMounted(async () => {
  try { const { data } = await apiClient.get('/gallery'); managedImages.value = data } catch (error) { galleryError.value = error.response?.data?.error || 'Managed gallery images could not be loaded.' } finally { galleryLoading.value = false }
})
const roboDominionPoster = mediaUrl('/img/gallery/robo-dominion/A.jpeg')
const roboDominionImages = [
  { name: 'A', src: mediaUrl('/img/gallery/robo-dominion/A.jpeg'), alt: 'Robo Dominion photo A' },
  { name: 'B', src: mediaUrl('/img/gallery/robo-dominion/B.jpeg'), alt: 'Robo Dominion photo B' },
]
const roboDominionVideos = Array.from({ length: 7 }, (_, index) => ({
  name: `${index + 1}`,
  src: `/img/gallery/robo-dominion/${index + 1}.mp4`,
}))
const otherCompetitionImages = [
  { src: mediaUrl('/img/gallery/Comp_1.jpeg'), alt: 'Competition highlight 1', title: 'RRCC' },
  { src: mediaUrl('/img/gallery/Comp_2.jpeg'), alt: 'Competition highlight 2', title: 'RRCC' },
  { src: mediaUrl('/img/gallery/Comp_3.png'), alt: 'Competition highlight 3', title: 'RRCC' },
  { src: mediaUrl('/img/gallery/Comp_5.jpeg'), alt: 'Competition highlight 4', title: 'RRCC' },
]
const tabs = [
  { value: 'all', label: 'All' },
  { value: 'workshops', label: 'Workshops' },
  { value: 'robots', label: 'Robots' },
  { value: 'competitions', label: 'Competitions' },
  { value: 'team', label: 'Team' },
]
</script>

<style scoped>
.gallery-grid-main {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 16px;
}
.gallery-item-main {
  border-radius: 12px;
  overflow: hidden;
  aspect-ratio: 4/3;
  background: linear-gradient(135deg, rgba(59,130,246,0.12), rgba(6,182,212,0.08));
  display: flex;
  align-items: center;
  justify-content: center;
  position: relative;
  cursor: pointer;
  transition: all 0.3s ease;
  border: 1px solid var(--border);
}
.gallery-item-main img {
  width: 100%; height: 100%;
  object-fit: cover;
  position: absolute;
  inset: 0;
}
.gallery-item-main:hover {
  transform: scale(1.03);
  border-color: var(--border-glow);
  box-shadow: 0 8px 32px rgba(59,130,246,0.2);
}
.gallery-item-main.large {
  grid-column: span 2;
  aspect-ratio: 16/9;
}
.gallery-message { margin:12px 0 20px; color:var(--text-dim); }
.gallery-error { color:#fb7185; }
.gallery-overlay {
  position: absolute;
  inset: 0;
  background: linear-gradient(to top, rgba(10,15,31,0.95) 0%, transparent 60%);
  padding: 20px;
  display: flex;
  flex-direction: column;
  justify-content: flex-end;
  opacity: 0;
  transition: opacity 0.3s;
}
.gallery-item-main:hover .gallery-overlay { opacity: 1; }
.gallery-overlay-title {
  font-family: 'Orbitron', sans-serif;
  font-size: 0.85rem;
  font-weight: 700;
  margin-bottom: 4px;
}
.gallery-overlay-sub {
  font-family: 'Share Tech Mono', monospace;
  font-size: 0.68rem;
  color: var(--accent-cyan);
  letter-spacing: 0.1em;
}
.competition-showcase {
  width: 100%;
}
.competition-panel {
  background:
    linear-gradient(180deg, rgba(3, 10, 24, 0.92), rgba(7, 13, 30, 0.98));
  border: 1px solid var(--border);
  border-radius: 18px;
  padding: 24px;
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.04);
}
.competition-text {
  margin-bottom: 18px;
}
.competition-eyebrow {
  display: inline-block;
  margin-bottom: 8px;
  font-family: 'Share Tech Mono', monospace;
  font-size: 0.72rem;
  letter-spacing: 0.18em;
  text-transform: uppercase;
  color: var(--accent-cyan);
}
.competition-text p {
  margin: 0;
  max-width: 60ch;
  color: var(--text-muted);
}
.competition-media-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
  gap: 16px;
}
.media-card {
  position: relative;
  overflow: hidden;
  border-radius: 14px;
  border: 1px solid var(--border);
  background: linear-gradient(135deg, rgba(4, 12, 29, 0.95), rgba(3, 7, 18, 0.98));
  aspect-ratio: 4 / 3;
  transition: transform 0.3s ease, border-color 0.3s ease, box-shadow 0.3s ease;
}
.media-card:hover {
  transform: translateY(-3px);
  border-color: var(--border-glow);
  box-shadow: 0 12px 30px rgba(0, 184, 255, 0.12);
}
.media-card img,
.media-card video {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}
.media-card video {
  background: #000;
}
.media-card::after {
  content: '';
  position: absolute;
  inset: auto 0 0;
  height: 48%;
  background: linear-gradient(180deg, transparent, rgba(2, 6, 18, 0.92));
  pointer-events: none;
}
@media (max-width: 640px) {
  .gallery-item-main.large { grid-column: span 1; }
  .competition-panel { padding: 18px; }
  .competition-media-grid { grid-template-columns: 1fr; }
}
</style>
