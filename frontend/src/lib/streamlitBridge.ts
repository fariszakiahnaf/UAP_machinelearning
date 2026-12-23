import type { ComponentAction, ComponentRenderArgs } from "../types/eduask";

/**
 * Zero-dependency Streamlit Custom Component v1 bidirectional bridge.
 * Fully compatible with React 19 and Streamlit 1.33 -> 1.65+ (local & Community Cloud).
 */

type RenderListener = (args: ComponentRenderArgs) => void;

const API_VERSION = 1;
const listeners = new Set<RenderListener>();
let initialized = false;
let latestArgs: ComponentRenderArgs | null = null;

function postToStreamlit(type: string, data?: Record<string, unknown>): void {
  if (typeof window === "undefined" || window.parent === window) {
    return;
  }
  window.parent.postMessage(
    {
      isStreamlitMessage: true,
      type,
      ...data,
    },
    "*"
  );
}

function handleMessage(event: MessageEvent): void {
  const payload = event.data;
  if (!payload || payload.type !== "streamlit:render") {
    return;
  }
  const args = payload.args as ComponentRenderArgs | undefined;
  if (!args) return;
  latestArgs = args;
  listeners.forEach((cb) => cb(args));
}

export function initStreamlitBridge(): void {
  if (initialized || typeof window === "undefined") return;
  initialized = true;
  window.addEventListener("message", handleMessage);
  postToStreamlit("streamlit:componentReady", { apiVersion: API_VERSION });
  // Keep full-viewport fixed height; parent CSS forces 100dvh, height hint ensures initial mount
  postToStreamlit("streamlit:setFrameHeight", { height: window.innerHeight || 900 });
}

export function subscribeStreamlitRender(listener: RenderListener): () => void {
  initStreamlitBridge();
  listeners.add(listener);
  if (latestArgs) {
    listener(latestArgs);
  }
  return () => {
    listeners.delete(listener);
  };
}

export function sendStreamlitAction(action: ComponentAction): void {
  postToStreamlit("streamlit:setComponentValue", {
    value: action,
    dataType: "json",
  });
}

export function isEmbeddedInStreamlit(): boolean {
  return typeof window !== "undefined" && window.parent !== window;
}
