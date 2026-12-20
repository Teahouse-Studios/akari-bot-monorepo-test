<script setup lang="ts">
import { computed } from "vue";
import { useData, useRoute } from "vitepress";
import { resolveSiteLink } from "./generated";

interface PageTabItem {
  text: string;
  link: string;
}

interface PageTabGroup {
  title: string;
  tabs: PageTabItem[];
}

const { theme, site } = useData();
const route = useRoute();

function normalizeRoutePath(raw: string, base: string): string {
  let path = (raw || "").split("#", 1)[0].split("?", 1)[0];
  if (!path.startsWith("/")) {
    path = `/${path}`;
  }
  const normalizedBase = (base || "/").replace(/\/+$/, "");
  if (normalizedBase && normalizedBase !== "/") {
    if (path === normalizedBase) {
      path = "/";
    } else if (path.startsWith(`${normalizedBase}/`)) {
      path = path.slice(normalizedBase.length);
    }
  }
  if (path.endsWith(".html")) {
    path = path.slice(0, -5);
  }
  if (path.endsWith("/index")) {
    path = path.slice(0, -"/index".length) || "/";
  }
  if (path.length > 1) {
    path = path.replace(/\/+$/, "");
  }
  return path || "/";
}

const currentPath = computed<string>(() =>
  normalizeRoutePath(route.path, site.value?.base ?? "/"),
);

const pageTabs = computed<PageTabGroup[]>(() => {
  const active = (theme.value ?? site.value?.themeConfig ?? {}) as {
    akari?: { pageTabs?: PageTabGroup[] };
  };
  const root = (site.value?.themeConfig ?? {}) as {
    akari?: { pageTabs?: PageTabGroup[] };
  };
  const groups = active.akari?.pageTabs ?? root.akari?.pageTabs;
  return Array.isArray(groups) ? groups : [];
});

const activeGroup = computed<PageTabGroup | null>(() => {
  const target = currentPath.value;
  for (const group of pageTabs.value) {
    if (
      Array.isArray(group.tabs) &&
      group.tabs.length >= 2 &&
      group.tabs.some(
        (tab) => normalizeRoutePath(tab.link, site.value?.base ?? "/") === target,
      )
    ) {
      return group;
    }
  }
  return null;
});

function isCurrent(link: string): boolean {
  return normalizeRoutePath(link, site.value?.base ?? "/") === currentPath.value;
}
</script>

<template>
  <nav
    v-if="activeGroup"
    class="akari-fallback-tabs"
    role="navigation"
    :aria-label="activeGroup.title"
  >
    <a
      v-for="tab in activeGroup.tabs"
      :key="tab.link"
      class="akari-fallback-tabs__item"
      :class="{ 'is-active': isCurrent(tab.link) }"
      :href="resolveSiteLink(tab.link)"
      :aria-current="isCurrent(tab.link) ? 'page' : undefined"
    >
      {{ tab.text }}
    </a>
  </nav>
</template>
