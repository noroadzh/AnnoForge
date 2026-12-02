export type ProjectEvent =
  | { type: "prelabel.done"; job_id: string; status: string }
  | { type: "annotation.updated"; task_id: string; version: number }
  | { type: string; [key: string]: unknown };

export function parseProjectEvent(raw: string): ProjectEvent | null {
  try {
    const data = JSON.parse(raw) as ProjectEvent;
    if (!data || typeof data !== "object" || typeof data.type !== "string") {
      return null;
    }
    return data;
  } catch {
    return null;
  }
}

export function wsUrlForToken(token: string, location: Location = window.location): string {
  const proto = location.protocol === "https:" ? "wss:" : "ws:";
  return `${proto}//${location.host}/api/v1/ws?token=${encodeURIComponent(token)}`;
}

export type ProjectSocketHandlers = {
  onEvent: (event: ProjectEvent) => void;
  onOpen?: () => void;
  onClose?: () => void;
  onError?: () => void;
};

export function connectProjectSocket(
  token: string,
  projectId: string,
  handlers: ProjectSocketHandlers,
  createSocket: (url: string) => WebSocket = (url) => new WebSocket(url),
): { close: () => void } {
  const ws = createSocket(wsUrlForToken(token));
  let closed = false;

  ws.addEventListener("open", () => {
    ws.send(JSON.stringify({ action: "subscribe", project_id: projectId }));
    handlers.onOpen?.();
  });

  ws.addEventListener("message", (ev) => {
    const text = typeof ev.data === "string" ? ev.data : String(ev.data);
    const parsed = parseProjectEvent(text);
    if (!parsed) return;
    if ("ok" in parsed || "error" in parsed) return;
    if (!("type" in parsed)) return;
    handlers.onEvent(parsed);
  });

  ws.addEventListener("close", () => {
    if (!closed) handlers.onClose?.();
  });
  ws.addEventListener("error", () => handlers.onError?.());

  return {
    close() {
      closed = true;
      ws.close();
    },
  };
}
