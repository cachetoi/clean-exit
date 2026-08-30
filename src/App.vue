<script setup lang="ts">
import { computed, onMounted, ref } from 'vue'

type SimpleTab = {
  id: number
  title: string
  url: string
}

const sessionActive = ref(false)
const currentView = ref<'main' | 'review'>('main')
const newTabs = ref<SimpleTab[]>([])
const selectedIds = ref<number[]>([])
const tabCount = ref(0)
const message = ref('')

const closeCount = computed(() => selectedIds.value.length)

async function refresh() {
  const stored = await chrome.storage.local.get([
    'cleanExitStartTabs',
    'cleanExitSessionActive'
  ])

  const originalIds =
    (stored.cleanExitStartTabs as number[] | undefined) ?? []

  sessionActive.value = Boolean(stored.cleanExitSessionActive)

  const tabs = await chrome.tabs.query({})
  tabCount.value = tabs.length

  if (!sessionActive.value) {
    newTabs.value = []
    selectedIds.value = []
    return
  }

  newTabs.value = tabs
    .filter(
      tab =>
        typeof tab.id === 'number' &&
        !originalIds.includes(tab.id)
    )
    .map(tab => ({
      id: tab.id as number,
      title: tab.title || 'Untitled tab',
      url: tab.url || ''
    }))

  selectedIds.value = newTabs.value.map(tab => tab.id)
}

async function startSession() {
  const tabs = await chrome.tabs.query({})

  const ids = tabs
    .map(tab => tab.id)
    .filter((id): id is number => typeof id === 'number')

  await chrome.storage.local.set({
    cleanExitStartTabs: ids,
    cleanExitSessionActive: true
  })

  message.value = ''
  await refresh()
}

async function cleanExit() {
  const idsToClose = [...selectedIds.value]

  if (idsToClose.length === 0) {
    message.value = 'Nothing selected.'
    return
  }

  // End the session BEFORE closing tabs,
  // because closing the current tab can also destroy the popup.
  await chrome.storage.local.set({
    cleanExitSessionActive: false,
    cleanExitStartTabs: []
  })

  try {
    await chrome.tabs.remove(idsToClose)
  } catch (error) {
    console.error('Clean Exit could not close tabs:', error)
  }

  sessionActive.value = false
  currentView.value = 'main'
  newTabs.value = []
  selectedIds.value = []

  const tabs = await chrome.tabs.query({})
  tabCount.value = tabs.length

  message.value =
    idsToClose.length === 1
      ? '1 tab cleaned.'
      : `${idsToClose.length} tabs cleaned.`
}

function openReview() {
  selectedIds.value = newTabs.value.map(tab => tab.id)
  currentView.value = 'review'
}

function goBack() {
  currentView.value = 'main'
}

onMounted(refresh)
</script>

<template>
  <main>
    <header>
      <span class="logo">CLEAN EXIT</span>

      <span v-if="sessionActive" class="live">
        <span class="dot"></span>
        LIVE
      </span>
    </header>

    <template v-if="currentView === 'main'">
      <section v-if="!sessionActive" class="center">
        <div class="number">{{ tabCount }}</div>
        <div class="label">tabs open</div>

        <button class="primary" @click="startSession">
          START
        </button>

        <p v-if="message" class="message">
          {{ message }}
        </p>
      </section>

      <section v-else class="center">
        <div class="number">{{ newTabs.length }}</div>

        <div class="label">
          new tab<span v-if="newTabs.length !== 1">s</span>
        </div>

        <button
          class="secondary"
          :disabled="newTabs.length === 0"
          @click="openReview"
        >
          REVIEW
        </button>

        <button
          class="primary"
          :disabled="newTabs.length === 0"
          @click="cleanExit"
        >
          CLEAN EXIT
        </button>
      </section>
    </template>

    <template v-else>
      <section class="review">
        <button class="back" @click="goBack">
          ← BACK
        </button>

        <h2>What can go?</h2>

        <div class="tabs">
          <label
            v-for="tab in newTabs"
            :key="tab.id"
            class="tab"
          >
            <input
              v-model="selectedIds"
              type="checkbox"
              :value="tab.id"
            />

            <span>{{ tab.title }}</span>
          </label>
        </div>

        <div class="summary">
          Keep {{ newTabs.length - closeCount }}
          ·
          Close {{ closeCount }}
        </div>

        <button
          class="primary"
          :disabled="closeCount === 0"
          @click="cleanExit"
        >
          CLEAN EXIT
        </button>
      </section>
    </template>
  </main>
</template>

<style scoped>
* {
  box-sizing: border-box;
}

main {
  width: 340px;
  padding: 14px 18px;
  background: #f2efe9;
  color: #1f1f1f;
  font-family: Arial, Helvetica, sans-serif;
}

header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 10px;
}

.logo {
  font-size: 10px;
  font-weight: 800;
  letter-spacing: 1.5px;
  opacity: 0.75;
}

.live {
  display: flex;
  align-items: center;
  gap: 5px;
  font-size: 9px;
  font-weight: 700;
  letter-spacing: 0.8px;
  opacity: 0.7;
}

.dot {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: #1f1f1f;
}

.center {
  text-align: center;
}

.number {
  font-size: 36px;
  line-height: 1;
  font-weight: 700;
  letter-spacing: -2px;
}

.label {
  margin: 3px 0 12px;
  font-size: 11px;
  opacity: 0.5;
}

button {
  border: 0;
  border-radius: 10px;
  font: inherit;
  font-size: 10px;
  font-weight: 800;
  letter-spacing: 1px;
  cursor: pointer;
}

.primary,
.secondary {
  width: 100%;
  padding: 10px;
  margin-top: 7px;
}

.primary {
  background: #232323;
  color: white;
}

.secondary {
  background: #e6e1d8;
  color: #232323;
}

button:hover {
  transform: translateY(-1px);
}

button:disabled {
  opacity: 0.3;
  cursor: default;
  transform: none;
}

.message {
  margin: 10px 0 0;
  font-size: 10px;
  opacity: 0.5;
}

.review h2 {
  margin: 14px 0 10px;
  font-size: 17px;
  letter-spacing: -0.3px;
}

.back {
  padding: 0;
  background: transparent;
  color: #1f1f1f;
  opacity: 0.45;
}

.tabs {
  max-height: 150px;
  overflow-y: auto;
  border-top: 1px solid #d6d0c6;
}

.tab {
  display: flex;
  gap: 8px;
  align-items: center;
  padding: 8px 2px;
  border-bottom: 1px solid #d6d0c6;
  font-size: 10px;
  cursor: pointer;
}

.tab span {
  overflow: hidden;
  white-space: nowrap;
  text-overflow: ellipsis;
}

.summary {
  margin: 10px 0 2px;
  text-align: center;
  font-size: 10px;
  opacity: 0.5;
}
</style>