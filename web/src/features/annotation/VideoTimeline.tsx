import { useRef, useState, type PointerEvent as ReactPointerEvent } from "react";
import type { AnnotationDto } from "../../types/annotation";
import {
  isVideoSpanItem,
  moveSpan,
  resizeSpanEdge,
  timeFromTimelineX,
  type VideoSpanPayload,
} from "./videoSpan";

type Props = {
  duration: number;
  currentTime: number;
  items: AnnotationDto[];
  readOnly?: boolean;
  onSeek: (t: number) => void;
  onChangeSpan: (item: AnnotationDto, next: VideoSpanPayload) => void;
};

type DragMode =
  | { kind: "seek" }
  | { kind: "move"; item: AnnotationDto; origin: VideoSpanPayload; originT: number }
  | { kind: "resize"; item: AnnotationDto; edge: "start" | "end"; origin: VideoSpanPayload };

const EDGE_PX = 6;

function spanPayload(item: AnnotationDto): VideoSpanPayload | null {
  const p = item.payload as { t_start?: number; t_end?: number };
  if (typeof p.t_start !== "number" || typeof p.t_end !== "number") return null;
  return { t_start: p.t_start, t_end: p.t_end };
}

export function VideoTimeline({
  duration,
  currentTime,
  items,
  readOnly = false,
  onSeek,
  onChangeSpan,
}: Props) {
  const trackRef = useRef<HTMLDivElement | null>(null);
  const [drag, setDrag] = useState<DragMode | null>(null);

  const spans = items.filter(isVideoSpanItem);

  function xFromClient(clientX: number): number {
    const el = trackRef.current;
    if (!el) return 0;
    const rect = el.getBoundingClientRect();
    return clientX - rect.left;
  }

  function width(): number {
    return trackRef.current?.clientWidth ?? 1;
  }

  function hitTest(x: number): DragMode | { kind: "seek" } {
    if (readOnly || duration <= 0) return { kind: "seek" };
    const w = width();
    for (let i = spans.length - 1; i >= 0; i--) {
      const item = spans[i]!;
      const sp = spanPayload(item);
      if (!sp) continue;
      const x1 = (sp.t_start / duration) * w;
      const x2 = (sp.t_end / duration) * w;
      if (x >= x1 - EDGE_PX && x <= x1 + EDGE_PX) {
        return { kind: "resize", item, edge: "start", origin: sp };
      }
      if (x >= x2 - EDGE_PX && x <= x2 + EDGE_PX) {
        return { kind: "resize", item, edge: "end", origin: sp };
      }
      if (x >= x1 && x <= x2) {
        const originT = timeFromTimelineX(x, w, duration);
        return { kind: "move", item, origin: sp, originT };
      }
    }
    return { kind: "seek" };
  }

  function onPointerDown(e: ReactPointerEvent<HTMLDivElement>) {
    if (duration <= 0) return;
    e.currentTarget.setPointerCapture(e.pointerId);
    const x = xFromClient(e.clientX);
    const mode = hitTest(x);
    setDrag(mode);
    if (mode.kind === "seek") {
      onSeek(timeFromTimelineX(x, width(), duration));
    }
  }

  function onPointerMove(e: ReactPointerEvent<HTMLDivElement>) {
    if (!drag || duration <= 0) return;
    const x = xFromClient(e.clientX);
    const t = timeFromTimelineX(x, width(), duration);
    if (drag.kind === "seek") {
      onSeek(t);
      return;
    }
    if (readOnly) return;
    if (drag.kind === "move") {
      const delta = t - drag.originT;
      onChangeSpan(drag.item, moveSpan(drag.origin, delta, duration));
      return;
    }
    const next = resizeSpanEdge(drag.origin, drag.edge, t, duration);
    if (next) onChangeSpan(drag.item, next);
  }

  function onPointerUp() {
    setDrag(null);
  }

  const playPct = duration > 0 ? (currentTime / duration) * 100 : 0;

  return (
    <div
      ref={trackRef}
      role="slider"
      aria-valuemin={0}
      aria-valuemax={duration || 0}
      aria-valuenow={currentTime}
      aria-label="Video timeline"
      style={{
        position: "relative",
        height: 36,
        width: "100%",
        maxWidth: 640,
        background: "#f5f5f5",
        border: "1px solid #d9d9d9",
        borderRadius: 4,
        cursor: readOnly ? "default" : "pointer",
        touchAction: "none",
        userSelect: "none",
      }}
      onPointerDown={onPointerDown}
      onPointerMove={onPointerMove}
      onPointerUp={onPointerUp}
      onPointerCancel={onPointerUp}
    >
      {spans.map((item, index) => {
        const sp = spanPayload(item);
        if (!sp || duration <= 0) return null;
        const left = (sp.t_start / duration) * 100;
        const widthPct = ((sp.t_end - sp.t_start) / duration) * 100;
        return (
          <div
            key={item.id ?? `vspan-${index}`}
            title={`${item.label_id} ${sp.t_start.toFixed(2)}–${sp.t_end.toFixed(2)}`}
            style={{
              position: "absolute",
              left: `${left}%`,
              width: `${Math.max(widthPct, 0.5)}%`,
              top: 6,
              bottom: 6,
              background: "rgba(82, 196, 26, 0.45)",
              border: "1px solid #389e0d",
              borderRadius: 2,
              pointerEvents: "none",
            }}
          />
        );
      })}
      <div
        style={{
          position: "absolute",
          left: `${playPct}%`,
          top: 0,
          bottom: 0,
          width: 2,
          marginLeft: -1,
          background: "#cf1322",
          pointerEvents: "none",
        }}
      />
    </div>
  );
}
