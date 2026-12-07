// Reference only: public, privacy-reviewed pages. See ANALYTICS-STANDARD.md.
// Build config and consent UI must be supplied by the downstream application.
// Disable automatic history pageviews and unreviewed enhanced events in GA4.
export function createAnalytics({ measurementId = "", hostname = "", pages = {}, tools = [], formats = [] } = {}) {
  let started = false, enabled = false, current = "";
  const valid = () => typeof window !== "undefined" &&
    /^G-[A-Z0-9]+$/.test(measurementId) && hostname !== "" &&
    location.protocol === "https:" && location.hostname === hostname &&
    !hostname.endsWith(".pages.dev") && hostname !== "pages.dev" &&
    hostname !== "localhost";
  const safePage = (key) => {
    if (!Object.prototype.hasOwnProperty.call(pages, key)) return null;
    const p = pages[key];
    if (!p || !/^\/[a-zA-Z0-9/_-]*$/.test(p.path) || p.path.startsWith("//") ||
      typeof p.title !== "string" || p.title.length > 120 || p.path !== location.pathname) return null;
    return { page_location: location.origin + p.path, page_title: p.title, page_referrer: "" };
  };
  function page(key) {
    if (!enabled || !valid()) return false;
    const p = safePage(key);
    if (!p) { stop(); return false; }
    if (current === key) return false;
    current = key;
    window.gtag("set", p);
    window.gtag("event", "page_view", { ...p, send_to: measurementId });
    return true;
  }
  function start({ consent = false, pageKey } = {}) {
    if (consent !== true || !valid() || started || !safePage(pageKey)) return false;
    // Do not coexist with an independently installed Google tag or GTM.
    if (window.gtag || window.dataLayer || document.querySelector('script[src*="googletagmanager.com"]')) return false;
    started = true; enabled = true;
    window.dataLayer = [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag("consent", "default", {
      analytics_storage: "denied", ad_storage: "denied",
      ad_user_data: "denied", ad_personalization: "denied"
    });
    window.gtag("consent", "update", { analytics_storage: "granted" });
    window.gtag("js", new Date());
    window.gtag("config", measurementId, {
      ...safePage(pageKey), send_page_view: false,
      allow_google_signals: false, allow_ad_personalization_signals: false
    });
    page(pageKey);
    const script = document.createElement("script");
    script.async = true;
    script.src = "https://www.googletagmanager.com/gtag/js?id=" + encodeURIComponent(measurementId);
    document.head.appendChild(script);
    return true; // queued, not proof of receipt
  }
  function event(name, { tool_id, format } = {}) {
    if (!enabled || !valid() || !safePage(current) ||
      !["tool_start", "tool_complete", "export_success", "share_click"].includes(name)) return false;
    if (tool_id !== undefined && !tools.includes(tool_id)) return false;
    if (format !== undefined && !formats.includes(format)) return false;
    const params = { send_to: measurementId };
    if (tool_id !== undefined) params.tool_id = tool_id;
    if (format !== undefined) params.format = format;
    window.gtag("event", name, params);
    return true;
  }
  function stop() {
    enabled = false;
    if (!started) return;
    window["ga-disable-" + measurementId] = true;
    window.gtag("consent", "update", { analytics_storage: "denied" });
    // Host must persist withdrawal, handle relevant cookies, and reload without tag.
    // Never resume within this document after stop().
  }
  return { start, page, event, stop };
}
