<script setup lang="ts">
import { computed, ref, useId } from "vue";
import { useData } from "vitepress";

interface DependencyEntry {
  raw: string;
  name: string;
  spec: string;
}

const COLLAPSE_THRESHOLD = 8;
const DEP_PATTERN = /^([A-Za-z0-9._-]+(?:\[[^\]]+\])?)\s*(.*)$/;

const props = defineProps<{ package: string }>();
const { site, lang } = useData();
const uid = useId();
const panelId = `pkg-deps-panel-${uid}`;
const isOpen = ref(false);

const isChinese = computed(() => /^zh\b/i.test(lang.value || "zh-CN"));

const items = computed<DependencyEntry[]>(() => {
  const config = (site.value.themeConfig ?? {}) as {
    akari?: { dependencies?: Record<string, string[]> };
  };
  const rawList = config.akari?.dependencies?.[props.package] ?? [];
  return rawList.map((raw) => {
    const trimmed = raw.trim();
    const match = DEP_PATTERN.exec(trimmed);
    if (!match) {
      return { raw: trimmed, name: trimmed, spec: "" };
    }
    return {
      raw: trimmed,
      name: match[1],
      spec: match[2].trim(),
    };
  });
});

const shouldFold = computed(() => items.value.length > COLLAPSE_THRESHOLD);

const titleLabel = computed(() => (isChinese.value ? "运行依赖" : "Runtime dependencies"));

const toggleLabel = computed(() => {
  if (isChinese.value) {
    return isOpen.value ? "收起" : "展开";
  }
  return isOpen.value ? "Collapse" : "Expand";
});

function toggleOpen(): void {
  isOpen.value = !isOpen.value;
}
</script>

<template>
  <div class="package-dependencies" :aria-label="titleLabel">
    <div v-if="shouldFold" class="package-dependencies__card" :class="{ 'is-open': isOpen }">
      <button
        type="button"
        class="package-dependencies__trigger"
        :aria-expanded="isOpen"
        :aria-controls="panelId"
        @click="toggleOpen"
      >
        <span class="package-dependencies__icon-badge" aria-hidden="true">
          <svg
            class="package-dependencies__icon"
            viewBox="0 0 24 24"
            width="18"
            height="18"
            fill="none"
            stroke="currentColor"
            stroke-width="2"
            stroke-linecap="round"
            stroke-linejoin="round"
          >
            <path d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z" />
            <path d="m3.3 7 8.7 5 8.7-5" />
            <path d="M12 22V12" />
          </svg>
        </span>
        <span class="package-dependencies__title">{{ titleLabel }}</span>
        <span class="package-dependencies__count">{{ items.length }}</span>
        <span class="package-dependencies__spacer" aria-hidden="true"></span>
        <span class="package-dependencies__action">{{ toggleLabel }}</span>
        <span class="package-dependencies__chevron-wrap" aria-hidden="true">
          <svg
            class="package-dependencies__chevron"
            viewBox="0 0 24 24"
            width="18"
            height="18"
            fill="none"
            stroke="currentColor"
            stroke-width="2"
            stroke-linecap="round"
            stroke-linejoin="round"
          >
            <path d="m6 9 6 6 6-6" />
          </svg>
        </span>
      </button>
      <div
        :id="panelId"
        class="package-dependencies__collapse"
        :aria-hidden="!isOpen"
        :inert="!isOpen ? true : undefined"
      >
        <div class="package-dependencies__collapse-inner">
          <div class="package-dependencies__divider" aria-hidden="true"></div>
          <ul class="package-dependencies__grid">
            <li v-for="item in items" :key="item.raw" class="package-dependencies__tile">
              <code class="package-dependencies__name">{{ item.name }}</code>
              <span v-if="item.spec" class="package-dependencies__spec">{{ item.spec }}</span>
            </li>
          </ul>
        </div>
      </div>
    </div>

    <ul v-else-if="items.length" class="package-dependencies__inline-list">
      <li v-for="item in items" :key="item.raw" class="package-dependencies__pill">
        <code class="package-dependencies__name">{{ item.name }}</code>
        <span v-if="item.spec" class="package-dependencies__pill-spec">{{ item.spec }}</span>
      </li>
    </ul>

    <ul v-else class="package-dependencies__inline-list">
      <li class="package-dependencies__pill">
        <code class="package-dependencies__name">{{ props.package }}</code>
      </li>
    </ul>
  </div>
</template>
