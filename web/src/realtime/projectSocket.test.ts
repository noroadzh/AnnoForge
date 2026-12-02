import { describe, expect, it, vi } from "vitest";
import {
  connectProjectSocket,
  parseProjectEvent,
  wsUrlForToken,
} from "./projectSocket";

describe("parseProjectEvent", () => {
  it("parses prelabel.done", () => {
    expect(parseProjectEvent(JSON.stringify({ type: "prelabel.done", job_id: "j1", status: "succeeded" }))).toEqual({
      type: "prelabel.done",
      job_id: "j1",
      status: "succeeded",
    });
  });

  it("returns null on invalid json", () => {
    expect(parseProjectEvent("not-json")).toBeNull();
  });
});

describe("wsUrlForToken", () => {
  it("builds ws url with encoded token", () => {
    const loc = { protocol: "http:", host: "localhost:5173" } as Location;
    expect(wsUrlForToken("a b", loc)).toBe(
      "ws://localhost:5173/api/v1/ws?token=a%20b",
    );
  });
});

describe("connectProjectSocket", () => {
  it("subscribes on open and forwards typed events", () => {
    const listeners: Record<string, Array<(ev?: { data?: string }) => void>> = {};
    const ws = {
      addEventListener: vi.fn((name: string, cb: (ev?: { data?: string }) => void) => {
        listeners[name] = listeners[name] ?? [];
        listeners[name].push(cb);
      }),
      send: vi.fn(),
      close: vi.fn(),
    };
    const onEvent = vi.fn();
    connectProjectSocket(
      "tok",
      "p1",
      { onEvent },
      () => ws as unknown as WebSocket,
    );
    listeners.open?.forEach((cb) => cb());
    expect(ws.send).toHaveBeenCalledWith(
      JSON.stringify({ action: "subscribe", project_id: "p1" }),
    );
    listeners.message?.forEach((cb) =>
      cb({
        data: JSON.stringify({
          type: "annotation.updated",
          task_id: "t1",
          version: 2,
        }),
      }),
    );
    expect(onEvent).toHaveBeenCalledWith({
      type: "annotation.updated",
      task_id: "t1",
      version: 2,
    });
  });
});
