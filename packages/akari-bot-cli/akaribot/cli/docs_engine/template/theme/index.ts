import { h } from "vue"
import { inBrowser, type Router } from "vitepress"
import DefaultTheme from "vitepress/theme"
import ChatExample from "./components/ChatExample.vue"
import CliCommandList from "./components/CliCommandList.vue"
import CommandUsage from "./components/CommandUsage.vue"
import DocHint from "./components/DocHint.vue"
import DocMetric from "./components/DocMetric.vue"
import DocTabs from "./components/DocTabs.vue"
import FactList from "./components/FactList.vue"
import ModuleMeta from "./components/ModuleMeta.vue"
import NoticeBox from "./components/NoticeBox.vue"
import ApiCatalog from "./components/ApiCatalog.vue"
import PackageCatalog from "./components/PackageCatalog.vue"
import PackageDependencies from "./components/PackageDependencies.vue"
import SupportedLanguages from "./components/SupportedLanguages.vue"
import ModuleAlias from "./components/ModuleAlias.vue"
import ModuleConfigFields from "./components/ModuleConfigFields.vue"
import ModuleData from "./components/ModuleData.vue"
import AdapterCapabilities from "./components/AdapterCapabilities.vue"
import CliCommandOptions from "./components/CliCommandOptions.vue"
import PixelPreview from "./components/PixelPreview.vue"
import "./custom.css"

function normalizePagePath(pathname: string): string {
  return pathname.replace(/(^|\/)index(\.html?)?$/i, "$1").replace(/\.html?$/i, "")
}

function resolveSamePageHash(currentHref: string, nextHref: string): string | null {
  let currentUrl: URL
  let nextUrl: URL
  try {
    currentUrl = new URL(currentHref)
    nextUrl = new URL(nextHref, currentUrl.href)
  } catch {
    return null
  }
  if (!nextUrl.hash || nextUrl.hash.includes(":~:")) return null
  if (nextUrl.origin !== currentUrl.origin) return null
  if (nextUrl.search !== currentUrl.search) return null
  if (normalizePagePath(nextUrl.pathname) !== normalizePagePath(currentUrl.pathname)) return null
  return nextUrl.hash
}

function focusAnchorTarget(target: HTMLElement): void {
  target.focus({ preventScroll: true })
  if (document.activeElement === target || target.hasAttribute("tabindex")) return
  const restoreTabindex = () => {
    target.removeAttribute("tabindex")
    target.removeEventListener("blur", restoreTabindex)
  }
  target.setAttribute("tabindex", "-1")
  target.addEventListener("blur", restoreTabindex)
  target.focus({ preventScroll: true })
  if (document.activeElement !== target) restoreTabindex()
}

function smoothScrollAnchors(router: Router): void {
  const previousBeforeRouteChange = router.onBeforeRouteChange
  router.onBeforeRouteChange = async (href: string) => {
    if (previousBeforeRouteChange && (await previousBeforeRouteChange(href)) === false) {
      return false
    }
    const hash = resolveSamePageHash(location.href, href)
    if (!hash) return undefined
    let target: HTMLElement | null = null
    try {
      target = document.getElementById(decodeURIComponent(hash).slice(1))
    } catch {
      return undefined
    }
    if (!target) return undefined
    const currentUrl = new URL(location.href)
    const nextUrl = new URL(href, currentUrl.href)
    if (nextUrl.hash !== currentUrl.hash) {
      history.replaceState({ scrollPosition: window.scrollY }, "")
      history.pushState({}, "", nextUrl.pathname + nextUrl.search + nextUrl.hash)
      window.dispatchEvent(
        new HashChangeEvent("hashchange", {
          oldURL: currentUrl.href,
          newURL: nextUrl.href,
        }),
      )
    }
    const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches
    target.scrollIntoView({ behavior: reduced ? "auto" : "smooth", block: "start" })
    focusAnchorTarget(target)
    return false
  }
}

export default {
  extends: DefaultTheme,
  Layout: () => h(DefaultTheme.Layout, null, { "doc-before": () => h(DocTabs) }),
  enhanceApp({ app, router }) {
    app.component("ModuleMeta", ModuleMeta)
    app.component("NoticeBox", NoticeBox)
    app.component("ApiCatalog", ApiCatalog)
    app.component("PackageDependencies", PackageDependencies)
    app.component("SupportedLanguages", SupportedLanguages)
    app.component("CommandUsage", CommandUsage)
    app.component("ChatExample", ChatExample)
    app.component("ModuleAlias", ModuleAlias)
    app.component("ModuleConfigFields", ModuleConfigFields)
    app.component("ModuleData", ModuleData)
    app.component("AdapterCapabilities", AdapterCapabilities)
    app.component("CliCommandOptions", CliCommandOptions)
    app.component("DocHint", DocHint)
    app.component("DocMetric", DocMetric)
    app.component("PackageCatalog", PackageCatalog)
    app.component("CliCommandList", CliCommandList)
    app.component("FactList", FactList)
    app.component("PixelPreview", PixelPreview)
    if (inBrowser) {
      smoothScrollAnchors(router)
    }
  },
}
