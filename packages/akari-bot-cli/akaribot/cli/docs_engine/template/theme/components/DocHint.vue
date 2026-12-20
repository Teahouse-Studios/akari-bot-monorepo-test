<script setup lang="ts">
import {
  computed,
  nextTick,
  onBeforeUnmount,
  onMounted,
  ref,
  useId,
  useSlots,
  watch,
} from "vue";
import { resolveSiteLink } from "./generated";

type HintKind = "detail" | "tip" | "rule" | "limit";
type HintPosition = "above" | "below" | "above-after" | "below-after";

interface InlineSegment {
  text: string;
  code?: boolean;
}

type TextSegment =
  | { kind: "text"; text: string }
  | { kind: "code"; text: string }
  | { kind: "link"; href: string; children: InlineSegment[] };

const props = withDefaults(
  defineProps<{
    label?: string;
    title?: string;
    text?: string;
    kind?: HintKind;
    position?: HintPosition;
  }>(),
  {
    label: "",
    title: "",
    text: "",
    kind: "detail",
    position: "above",
  },
);

const DEFAULT_LABELS: Record<HintKind, string> = {
  detail: "细节",
  tip: "提示",
  rule: "规则",
  limit: "限制",
};

const OPEN_DELAY_MS = 60;
const HIDE_DELAY_MS = 190;
const VIEWPORT_MARGIN = 12;
const POPOVER_GAP = 8;
const SWIPE_CLOSE_THRESHOLD_PX = 50;
const MOBILE_MEDIA_QUERY = "(max-width: 640px)";

// 跨实例协同单开状态，避免多个浮层或底部抽屉同时停留在屏幕上。
let activeHintCloser: (() => void) | null = null;

const slots = useSlots();
const uid = useId();
const panelId = `doc-hint-panel-${uid}`;
const titleId = `doc-hint-title-${uid}`;

const mounted = ref(false);
const isMobile = ref(false);
const isOpen = ref(false);
const isPinned = ref(false);
const positioned = ref(false);
const actualPlacement = ref<"above" | "below">("above");
const coords = ref<{ top: number; left: number }>({ top: 0, left: 0 });
const dragOffsetY = ref(0);
const isDragging = ref(false);

const rootEl = ref<HTMLElement | null>(null);
const alignEnd = ref(false);
const triggerEl = ref<HTMLButtonElement | null>(null);
const panelEl = ref<HTMLElement | null>(null);

let openTimer: ReturnType<typeof setTimeout> | null = null;
let closeTimer: ReturnType<typeof setTimeout> | null = null;
let mobileQuery: MediaQueryList | null = null;
let touchStartY: number | null = null;

const resolvedKind = computed<HintKind>(() =>
  props.kind && props.kind in DEFAULT_LABELS ? props.kind : "detail",
);

const resolvedLabel = computed<string>(
  () => props.label.trim() || DEFAULT_LABELS[resolvedKind.value],
);

const triggerAriaLabel = computed<string>(() =>
  props.title.trim()
    ? `${resolvedLabel.value}：${props.title.trim()}`
    : resolvedLabel.value,
);

const hasSlot = computed<boolean>(() => Boolean(slots.default));

function isExternalHref(href: string): boolean {
  return /^(?:https?:|mailto:|\/\/)/i.test(href);
}

function resolveHintHref(href: string): string {
  const trimmed = href.trim();
  if (!trimmed || trimmed.startsWith("#") || isExternalHref(trimmed)) {
    return trimmed;
  }
  const hashIndex = trimmed.indexOf("#");
  const hash = hashIndex >= 0 ? trimmed.slice(hashIndex) : "";
  const withoutHash = hashIndex >= 0 ? trimmed.slice(0, hashIndex) : trimmed;
  const queryIndex = withoutHash.indexOf("?");
  const query = queryIndex >= 0 ? withoutHash.slice(queryIndex) : "";
  let path = queryIndex >= 0 ? withoutHash.slice(0, queryIndex) : withoutHash;
  if (path.toLowerCase().endsWith(".md")) {
    if (path === "index.md") {
      path = "/";
    } else if (path.toLowerCase().endsWith("/index.md")) {
      path = path.slice(0, -"/index.md".length) + "/";
    } else {
      path = path.slice(0, -3);
    }
  }
  return `${resolveSiteLink(path)}${query}${hash}`;
}

function parseInlineCode(raw: string): InlineSegment[] {
  const segments: InlineSegment[] = [];
  const pattern = /`([^`]+)`/g;
  let last = 0;
  let match: RegExpExecArray | null;
  while ((match = pattern.exec(raw))) {
    if (match.index > last) {
      segments.push({ text: raw.slice(last, match.index) });
    }
    segments.push({ text: match[1], code: true });
    last = match.index + match[0].length;
  }
  if (last < raw.length) {
    segments.push({ text: raw.slice(last) });
  }
  return segments;
}

function parseParagraph(raw: string): TextSegment[] {
  const segments: TextSegment[] = [];
  const pattern = /\[((?:`[^`]*`|[^\]])+)\]\(([^)\s]+)\)|`([^`]+)`/g;
  let last = 0;
  let match: RegExpExecArray | null;
  while ((match = pattern.exec(raw))) {
    if (match.index > last) {
      segments.push({ kind: "text", text: raw.slice(last, match.index) });
    }
    if (match[1] !== undefined && match[2] !== undefined) {
      segments.push({
        kind: "link",
        href: match[2],
        children: parseInlineCode(match[1]),
      });
    } else if (match[3] !== undefined) {
      segments.push({ kind: "code", text: match[3] });
    }
    last = match.index + match[0].length;
  }
  if (last < raw.length) {
    segments.push({ kind: "text", text: raw.slice(last) });
  }
  return segments;
}

function splitHintParagraphs(raw: string): string[] {
  const result: string[] = [];
  let buffer = "";
  let pos = 0;
  const length = raw.length;

  const flush = (): void => {
    const trimmed = buffer.trim();
    if (trimmed.length > 0) {
      result.push(trimmed);
    }
    buffer = "";
  };

  while (pos < length) {
    const ch = raw[pos];
    if (ch === "`") {
      let tickEnd = pos;
      while (tickEnd < length && raw[tickEnd] === "`") {
        tickEnd += 1;
      }
      const tickCount = tickEnd - pos;
      let search = tickEnd;
      let closingEnd = -1;
      while (search < length) {
        if (raw[search] === "`") {
          let runEnd = search;
          while (runEnd < length && raw[runEnd] === "`") {
            runEnd += 1;
          }
          if (runEnd - search === tickCount) {
            closingEnd = runEnd;
            break;
          }
          search = runEnd;
          continue;
        }
        search += 1;
      }
      if (closingEnd >= 0) {
        buffer += raw.slice(pos, closingEnd);
        pos = closingEnd;
        continue;
      }
      buffer += raw.slice(pos, tickEnd);
      pos = tickEnd;
      continue;
    }
    if (ch === "\r") {
      flush();
      pos += raw[pos + 1] === "\n" ? 2 : 1;
      continue;
    }
    if (ch === "\n") {
      flush();
      pos += 1;
      continue;
    }
    // 仅在行内代码之外将字面量 `\n` 视为分段符，保留 `` `\n` `` 原文。
    if (ch === "\\" && raw[pos + 1] === "n") {
      flush();
      pos += 2;
      continue;
    }
    buffer += ch;
    pos += 1;
  }
  flush();
  return result;
}

const paragraphs = computed<TextSegment[][]>(() => {
  const raw = props.text;
  if (!raw) return [];
  return splitHintParagraphs(raw).map(parseParagraph);
});

const panelStyle = computed<Record<string, string>>(() => ({
  top: `${coords.value.top}px`,
  left: `${coords.value.left}px`,
  visibility: positioned.value ? "visible" : "hidden",
}));

const sheetDragStyle = computed<Record<string, string> | undefined>(() => {
  if (!dragOffsetY.value && !isDragging.value) return undefined;
  return {
    transform: `translateY(${Math.max(0, dragOffsetY.value)}px)`,
    transition: isDragging.value ? "none" : "transform 220ms cubic-bezier(0.2, 0, 0, 1)",
  };
});

function clearTimers(): void {
  if (openTimer !== null) {
    clearTimeout(openTimer);
    openTimer = null;
  }
  if (closeTimer !== null) {
    clearTimeout(closeTimer);
    closeTimer = null;
  }
}

function updatePosition(): void {
  if (isMobile.value) return;
  const trigger = triggerEl.value;
  const panel = panelEl.value;
  if (!trigger || !panel || typeof window === "undefined") return;

  const triggerRect = trigger.getBoundingClientRect();
  const panelRect = panel.getBoundingClientRect();
  const viewportWidth = window.innerWidth;
  const viewportHeight = window.innerHeight;

  const preferBelow = props.position.startsWith("below");
  const alignStart = props.position.endsWith("-after");

  const spaceAbove = triggerRect.top - VIEWPORT_MARGIN - POPOVER_GAP;
  const spaceBelow = viewportHeight - triggerRect.bottom - VIEWPORT_MARGIN - POPOVER_GAP;

  let placement: "above" | "below" = preferBelow ? "below" : "above";
  if (placement === "above" && panelRect.height > spaceAbove && spaceBelow > spaceAbove) {
    placement = "below";
  } else if (
    placement === "below" &&
    panelRect.height > spaceBelow &&
    spaceAbove > spaceBelow
  ) {
    placement = "above";
  }

  let top =
    placement === "above"
      ? triggerRect.top - panelRect.height - POPOVER_GAP
      : triggerRect.bottom + POPOVER_GAP;
  const maxTop = Math.max(VIEWPORT_MARGIN, viewportHeight - panelRect.height - VIEWPORT_MARGIN);
  top = Math.min(Math.max(VIEWPORT_MARGIN, top), maxTop);

  let left = alignStart
    ? triggerRect.left
    : triggerRect.left + triggerRect.width / 2 - panelRect.width / 2;
  const maxLeft = Math.max(VIEWPORT_MARGIN, viewportWidth - panelRect.width - VIEWPORT_MARGIN);
  left = Math.min(Math.max(VIEWPORT_MARGIN, left), maxLeft);

  actualPlacement.value = placement;
  coords.value = { top: Math.round(top), left: Math.round(left) };
  positioned.value = true;
}

const closeSelf = (): void => {
  closePopover(false);
};

function openPopover(pin: boolean): void {
  clearTimers();
  if (activeHintCloser && activeHintCloser !== closeSelf) {
    activeHintCloser();
  }
  activeHintCloser = closeSelf;
  if (pin) isPinned.value = true;
  if (!isOpen.value) {
    positioned.value = false;
    dragOffsetY.value = 0;
    isDragging.value = false;
    isOpen.value = true;
    return;
  }
  if (!isMobile.value) {
    void nextTick(updatePosition);
  }
}

function closePopover(restoreFocus = false): void {
  clearTimers();
  if (activeHintCloser === closeSelf) {
    activeHintCloser = null;
  }
  const shouldRestore =
    restoreFocus &&
    typeof document !== "undefined" &&
    Boolean(panelEl.value?.contains(document.activeElement));
  isOpen.value = false;
  isPinned.value = false;
  positioned.value = false;
  dragOffsetY.value = 0;
  isDragging.value = false;
  touchStartY = null;
  if (shouldRestore) {
    void nextTick(() => triggerEl.value?.focus());
  }
}

function updateExpandDirection(): void {
  if (typeof window === "undefined" || isMobile.value) {
    alignEnd.value = false;
    return;
  }
  if (isOpen.value) {
    return;
  }
  const root = rootEl.value;
  if (!root) {
    return;
  }
  const rootRect = root.getBoundingClientRect();
  const expandInner = triggerEl.value?.querySelector<HTMLElement>(".doc-hint__expand-inner");
  const extraWidth = expandInner ? expandInner.scrollWidth : 0;
  const estimatedExtra =
    extraWidth > 0 ? extraWidth : Math.max(48, resolvedLabel.value.length * 14 + 22);
  const expandedWidth = rootRect.width + estimatedExtra;

  let boundLeft = VIEWPORT_MARGIN;
  let boundRight = window.innerWidth - VIEWPORT_MARGIN;
  let ancestor = root.parentElement;
  while (ancestor && ancestor !== document.body && ancestor !== document.documentElement) {
    const overflowX = window.getComputedStyle(ancestor).overflowX;
    if (
      overflowX === "hidden" ||
      overflowX === "clip" ||
      overflowX === "auto" ||
      overflowX === "scroll" ||
      ancestor.matches(
        ".akari-prose, .vp-doc, .chat-example, p, li, td, th, blockquote, dd, dt, h1, h2, h3, h4, h5, h6",
      )
    ) {
      const rect = ancestor.getBoundingClientRect();
      boundLeft = Math.max(boundLeft, rect.left + 4);
      boundRight = Math.min(boundRight, rect.right - 4);
    }
    ancestor = ancestor.parentElement;
  }

  const isRtl = window.getComputedStyle(root).direction === "rtl";
  const availableForward = isRtl ? rootRect.right - boundLeft : boundRight - rootRect.left;
  const availableBackward = isRtl ? boundRight - rootRect.left : rootRect.right - boundLeft;
  alignEnd.value = availableForward < expandedWidth && availableBackward > availableForward;
}

function onTriggerClick(): void {
  if (!isOpen.value) {
    if (!isMobile.value) {
      updateExpandDirection();
    }
    openPopover(true);
    return;
  }
  // 悬停展开时单击固定面板，已固定时再次单击收起。
  if (!isPinned.value && !isMobile.value) {
    clearTimers();
    isPinned.value = true;
    return;
  }
  closePopover(false);
}

function onTriggerPointerEnter(event: PointerEvent): void {
  if (isMobile.value || event.pointerType !== "mouse") return;
  updateExpandDirection();
  if (closeTimer !== null) {
    clearTimeout(closeTimer);
    closeTimer = null;
  }
  if (isOpen.value) return;
  openTimer = setTimeout(() => {
    openTimer = null;
    openPopover(false);
  }, OPEN_DELAY_MS);
}

function onTriggerPointerLeave(event: PointerEvent): void {
  if (isMobile.value || event.pointerType !== "mouse") return;
  if (openTimer !== null) {
    clearTimeout(openTimer);
    openTimer = null;
  }
  if (!isOpen.value || isPinned.value) return;
  closeTimer = setTimeout(() => {
    closeTimer = null;
    closePopover(false);
  }, HIDE_DELAY_MS);
}

function onPanelPointerEnter(event: PointerEvent): void {
  if (isMobile.value || event.pointerType !== "mouse") return;
  if (closeTimer !== null) {
    clearTimeout(closeTimer);
    closeTimer = null;
  }
}

function onPanelPointerLeave(event: PointerEvent): void {
  if (isMobile.value || event.pointerType !== "mouse" || isPinned.value) return;
  closeTimer = setTimeout(() => {
    closeTimer = null;
    closePopover(false);
  }, HIDE_DELAY_MS);
}

function onBodyClick(event: MouseEvent): void {
  const target = event.target as Element | null;
  if (target?.closest("a")) {
    closePopover(false);
  }
}

function onSheetTouchStart(event: TouchEvent): void {
  if (event.touches.length !== 1) return;
  touchStartY = event.touches[0].clientY;
  isDragging.value = true;
  dragOffsetY.value = 0;
}

function onSheetTouchMove(event: TouchEvent): void {
  if (touchStartY === null || event.touches.length !== 1) return;
  const delta = event.touches[0].clientY - touchStartY;
  dragOffsetY.value = delta > 0 ? delta : 0;
}

function onSheetTouchEnd(): void {
  if (touchStartY === null) return;
  const shouldClose = dragOffsetY.value > SWIPE_CLOSE_THRESHOLD_PX;
  touchStartY = null;
  isDragging.value = false;
  if (shouldClose) {
    closePopover(false);
    return;
  }
  dragOffsetY.value = 0;
}

function onDocumentPointerDown(event: PointerEvent): void {
  if (!isOpen.value || isMobile.value) return;
  const target = event.target as Node | null;
  if (!target) return;
  if (triggerEl.value?.contains(target) || panelEl.value?.contains(target)) {
    return;
  }
  closePopover(false);
}

function onDocumentKeyDown(event: KeyboardEvent): void {
  if (event.key === "Escape" && isOpen.value) {
    closePopover(true);
  }
}

function onExpandTransitionEnd(): void {
  if (isOpen.value && !isMobile.value) {
    updatePosition();
  }
}

function onViewportChange(): void {
  if (isOpen.value && !isMobile.value) {
    updatePosition();
  }
}

function onMediaChange(event: MediaQueryListEvent): void {
  isMobile.value = event.matches;
  if (isOpen.value && !event.matches) {
    positioned.value = false;
    void nextTick(updatePosition);
  }
}

function detachGlobalListeners(): void {
  if (typeof window === "undefined") return;
  document.removeEventListener("pointerdown", onDocumentPointerDown, true);
  document.removeEventListener("keydown", onDocumentKeyDown, true);
  window.removeEventListener("scroll", onViewportChange, true);
  window.removeEventListener("resize", onViewportChange);
}

watch(isOpen, async (open) => {
  if (typeof window === "undefined") return;
  if (open) {
    document.addEventListener("pointerdown", onDocumentPointerDown, true);
    document.addEventListener("keydown", onDocumentKeyDown, true);
    window.addEventListener("scroll", onViewportChange, true);
    window.addEventListener("resize", onViewportChange);
    if (!isMobile.value) {
      await nextTick();
      updatePosition();
    }
  } else {
    detachGlobalListeners();
  }
});

onMounted(() => {
  mounted.value = true;
  if (typeof window !== "undefined" && typeof window.matchMedia === "function") {
    mobileQuery = window.matchMedia(MOBILE_MEDIA_QUERY);
    isMobile.value = mobileQuery.matches;
    mobileQuery.addEventListener("change", onMediaChange);
  }
});

onBeforeUnmount(() => {
  clearTimers();
  detachGlobalListeners();
  if (activeHintCloser === closeSelf) {
    activeHintCloser = null;
  }
  mobileQuery?.removeEventListener("change", onMediaChange);
  mobileQuery = null;
});
</script>

<template>
  <span
    ref="rootEl"
    class="doc-hint"
    :class="[
      `doc-hint--${resolvedKind}`,
      { 'is-open': isOpen, 'is-pinned': isPinned, 'is-align-end': alignEnd },
    ]"
  >
    <button
      ref="triggerEl"
      type="button"
      class="doc-hint__trigger"
      :aria-expanded="isOpen"
      aria-haspopup="dialog"
      :aria-controls="isOpen ? panelId : undefined"
      :aria-describedby="isOpen ? panelId : undefined"
      :aria-label="triggerAriaLabel"
      @click="onTriggerClick"
      @focus="updateExpandDirection"
      @pointerenter="onTriggerPointerEnter"
      @pointerleave="onTriggerPointerLeave"
    >
      <svg
        v-if="resolvedKind === 'tip'"
        class="doc-hint__icon"
        viewBox="0 0 24 24"
        width="14"
        height="14"
        aria-hidden="true"
      >
        <path
          d="M12 2a7 7 0 0 0-4.95 11.95c.62.62 1.05 1.4 1.24 2.25l.11.5h7.2l.11-.5c.19-.85.62-1.63 1.24-2.25A7 7 0 0 0 12 2Zm0 2a5 5 0 0 1 3.54 8.54c-.74.74-1.32 1.65-1.65 2.66h-3.78c-.33-1.01-.91-1.92-1.65-2.66A5 5 0 0 1 12 4ZM9 19a1 1 0 0 1 1-1h4a1 1 0 1 1 0 2h-4a1 1 0 0 1-1-1Zm1 3a1 1 0 0 1 1-1h2a1 1 0 1 1 0 2h-2a1 1 0 0 1-1-1Z"
          fill="currentColor"
        />
      </svg>
      <svg
        v-else-if="resolvedKind === 'rule'"
        class="doc-hint__icon"
        viewBox="0 0 24 24"
        width="14"
        height="14"
        aria-hidden="true"
      >
        <path
          d="M9.55 18 3.85 12.3l1.42-1.42 4.28 4.28 9.18-9.18 1.42 1.42L9.55 18Z"
          fill="currentColor"
        />
      </svg>
      <svg
        v-else-if="resolvedKind === 'limit'"
        class="doc-hint__icon"
        viewBox="0 0 24 24"
        width="14"
        height="14"
        aria-hidden="true"
      >
        <path
          d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20Zm0 2a8 8 0 1 1 0 16 8 8 0 0 1 0-16Zm-1 3h2v6h-2V7Zm0 8h2v2h-2v-2Z"
          fill="currentColor"
        />
      </svg>
      <svg
        v-else
        class="doc-hint__icon"
        viewBox="0 0 24 24"
        width="14"
        height="14"
        aria-hidden="true"
      >
        <path
          d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20Zm0 2a8 8 0 1 1 0 16 8 8 0 0 1 0-16Zm-1 6h2v7h-2v-7Zm0-3h2v2h-2V7Z"
          fill="currentColor"
        />
      </svg>
      <span class="doc-hint__expand" @transitionend="onExpandTransitionEnd">
        <span class="doc-hint__expand-inner">
          <span class="doc-hint__label">{{ resolvedLabel }}</span>
          <svg
            class="doc-hint__chevron"
            viewBox="0 0 24 24"
            width="12"
            height="12"
            aria-hidden="true"
          >
            <path
              d="M6.7 9.3a1 1 0 0 1 1.4 0L12 13.2l3.9-3.9a1 1 0 1 1 1.4 1.4l-4.6 4.6a1 1 0 0 1-1.4 0L6.7 10.7a1 1 0 0 1 0-1.4Z"
              fill="currentColor"
            />
          </svg>
        </span>
      </span>
    </button>
    <Teleport v-if="mounted" to="body">
      <Transition v-if="!isMobile" name="doc-hint-pop">
        <div
          v-if="isOpen"
          :id="panelId"
          ref="panelEl"
          class="doc-hint__panel"
          :class="`doc-hint__panel--${resolvedKind}`"
          :data-placement="actualPlacement"
          :style="panelStyle"
          role="dialog"
          :aria-labelledby="props.title ? titleId : undefined"
          :aria-label="!props.title ? resolvedLabel : undefined"
          @pointerenter="onPanelPointerEnter"
          @pointerleave="onPanelPointerLeave"
        >
          <div class="doc-hint__header">
            <span class="doc-hint__badge-dot" aria-hidden="true"></span>
            <span :id="props.title ? titleId : undefined" class="doc-hint__title">
              {{ props.title || resolvedLabel }}
            </span>
          </div>
          <div class="doc-hint__body" @click="onBodyClick">
            <p v-for="(paragraph, pIndex) in paragraphs" :key="pIndex" class="doc-hint__para">
              <template v-for="(segment, sIndex) in paragraph" :key="sIndex">
                <code v-if="segment.kind === 'code'">{{ segment.text }}</code>
                <a
                  v-else-if="segment.kind === 'link'"
                  class="doc-hint__link"
                  :href="resolveHintHref(segment.href)"
                  :target="isExternalHref(segment.href) ? '_blank' : undefined"
                  :rel="isExternalHref(segment.href) ? 'noreferrer noopener' : undefined"
                >
                  <template v-for="(child, cIndex) in segment.children" :key="cIndex">
                    <code v-if="child.code">{{ child.text }}</code>
                    <template v-else>{{ child.text }}</template>
                  </template>
                </a>
                <template v-else>{{ segment.text }}</template>
              </template>
            </p>
            <div v-if="hasSlot" class="doc-hint__slot">
              <slot />
            </div>
          </div>
        </div>
      </Transition>
      <Transition v-else name="doc-hint-sheet">
        <div
          v-if="isOpen"
          class="doc-hint__sheet-backdrop"
          @click.self="closePopover(false)"
        >
          <div
            :id="panelId"
            ref="panelEl"
            class="doc-hint__sheet"
            :class="`doc-hint__sheet--${resolvedKind}`"
            :style="sheetDragStyle"
            role="dialog"
            aria-modal="true"
            :aria-labelledby="props.title ? titleId : undefined"
            :aria-label="!props.title ? resolvedLabel : undefined"
          >
            <div
              class="doc-hint__sheet-handle"
              role="button"
              tabindex="-1"
              aria-label="收起提示"
              @click="closePopover(false)"
              @touchstart.passive="onSheetTouchStart"
              @touchmove="onSheetTouchMove"
              @touchend="onSheetTouchEnd"
              @touchcancel="onSheetTouchEnd"
            >
              <span class="doc-hint__sheet-handle-bar" aria-hidden="true"></span>
            </div>
            <div
              class="doc-hint__sheet-header"
              @touchstart.passive="onSheetTouchStart"
              @touchmove="onSheetTouchMove"
              @touchend="onSheetTouchEnd"
              @touchcancel="onSheetTouchEnd"
            >
              <svg
                v-if="resolvedKind === 'tip'"
                class="doc-hint__sheet-icon"
                viewBox="0 0 24 24"
                width="18"
                height="18"
                aria-hidden="true"
              >
                <path
                  d="M12 2a7 7 0 0 0-4.95 11.95c.62.62 1.05 1.4 1.24 2.25l.11.5h7.2l.11-.5c.19-.85.62-1.63 1.24-2.25A7 7 0 0 0 12 2Zm0 2a5 5 0 0 1 3.54 8.54c-.74.74-1.32 1.65-1.65 2.66h-3.78c-.33-1.01-.91-1.92-1.65-2.66A5 5 0 0 1 12 4ZM9 19a1 1 0 0 1 1-1h4a1 1 0 1 1 0 2h-4a1 1 0 0 1-1-1Zm1 3a1 1 0 0 1 1-1h2a1 1 0 1 1 0 2h-2a1 1 0 0 1-1-1Z"
                  fill="currentColor"
                />
              </svg>
              <svg
                v-else-if="resolvedKind === 'rule'"
                class="doc-hint__sheet-icon"
                viewBox="0 0 24 24"
                width="18"
                height="18"
                aria-hidden="true"
              >
                <path
                  d="M9.55 18 3.85 12.3l1.42-1.42 4.28 4.28 9.18-9.18 1.42 1.42L9.55 18Z"
                  fill="currentColor"
                />
              </svg>
              <svg
                v-else-if="resolvedKind === 'limit'"
                class="doc-hint__sheet-icon"
                viewBox="0 0 24 24"
                width="18"
                height="18"
                aria-hidden="true"
              >
                <path
                  d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20Zm0 2a8 8 0 1 1 0 16 8 8 0 0 1 0-16Zm-1 3h2v6h-2V7Zm0 8h2v2h-2v-2Z"
                  fill="currentColor"
                />
              </svg>
              <svg
                v-else
                class="doc-hint__sheet-icon"
                viewBox="0 0 24 24"
                width="18"
                height="18"
                aria-hidden="true"
              >
                <path
                  d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20Zm0 2a8 8 0 1 1 0 16 8 8 0 0 1 0-16Zm-1 6h2v7h-2v-7Zm0-3h2v2h-2V7Z"
                  fill="currentColor"
                />
              </svg>
              <span :id="props.title ? titleId : undefined" class="doc-hint__sheet-title">
                {{ props.title || resolvedLabel }}
              </span>
            </div>
            <div class="doc-hint__body doc-hint__sheet-body" @click="onBodyClick">
              <p v-for="(paragraph, pIndex) in paragraphs" :key="pIndex" class="doc-hint__para">
                <template v-for="(segment, sIndex) in paragraph" :key="sIndex">
                  <code v-if="segment.kind === 'code'">{{ segment.text }}</code>
                  <a
                    v-else-if="segment.kind === 'link'"
                    class="doc-hint__link"
                    :href="resolveHintHref(segment.href)"
                    :target="isExternalHref(segment.href) ? '_blank' : undefined"
                    :rel="isExternalHref(segment.href) ? 'noreferrer noopener' : undefined"
                  >
                    <template v-for="(child, cIndex) in segment.children" :key="cIndex">
                      <code v-if="child.code">{{ child.text }}</code>
                      <template v-else>{{ child.text }}</template>
                    </template>
                  </a>
                  <template v-else>{{ segment.text }}</template>
                </template>
              </p>
              <div v-if="hasSlot" class="doc-hint__slot">
                <slot />
              </div>
            </div>
          </div>
        </div>
      </Transition>
    </Teleport>
  </span>
</template>
