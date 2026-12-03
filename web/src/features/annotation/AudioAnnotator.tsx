import { Button, Input, List, Slider, Space, Typography } from "antd";
import { useEffect, useRef, useState, type PointerEvent as ReactPointerEvent } from "react";
import type { AnnotationDto } from "../../types/annotation";
import {
  isAudioSpan,
  makeAudioSpan,
  normalizeDragTimes,
  parseAudioSpanTimes,
  timeFromWaveX,
  type AudioSpanPayload,
} from "./audioPayload";

type Props = {
  mediaUrl: string | null;
  items: AnnotationDto[];
  labelId: string;
  onChange: (items: AnnotationDto[]) => void;
  readOnly?: boolean;
};

const DRAG_MIN_DELTA_SEC = 0.02;

function peaksFromBuffer(buffer: AudioBuffer, buckets: number): number[] {
  const data = buffer.getChannelData(0);
  const block = Math.max(1, Math.floor(data.length / buckets));
  const peaks: number[] = [];
  for (let i = 0; i < buckets; i++) {
    let max = 0;
    const start = i * block;
    const end = Math.min(data.length, start + block);
    for (let j = start; j < end; j++) {
      const v = Math.abs(data[j] ?? 0);
      if (v > max) max = v;
    }
    peaks.push(max);
  }
  return peaks;
}

export function AudioAnnotator({
  mediaUrl,
  items,
  labelId,
  onChange,
  readOnly,
}: Props) {
  const audioRef = useRef<HTMLAudioElement | null>(null);
  const waveRef = useRef<HTMLCanvasElement | null>(null);
  const [duration, setDuration] = useState(0);
  const [currentTime, setCurrentTime] = useState(0);
  const [peaks, setPeaks] = useState<number[]>([]);
  const [spanStart, setSpanStart] = useState("0");
  const [spanEnd, setSpanEnd] = useState("1");
  const [dragRange, setDragRange] = useState<{ a: number; b: number } | null>(null);
  const dragOriginX = useRef<number | null>(null);

  const spans = items.filter(isAudioSpan);

  useEffect(() => {
    if (!mediaUrl) {
      setPeaks([]);
      return;
    }
    let cancelled = false;
    void (async () => {
      try {
        const res = await fetch(mediaUrl);
        const buf = await res.arrayBuffer();
        const ctx = new AudioContext();
        const decoded = await ctx.decodeAudioData(buf.slice(0));
        if (cancelled) {
          void ctx.close();
          return;
        }
        setPeaks(peaksFromBuffer(decoded, 200));
        setDuration(decoded.duration);
        void ctx.close();
      } catch {
        if (!cancelled) setPeaks([]);
      }
    })();
    return () => {
      cancelled = true;
    };
  }, [mediaUrl]);

  useEffect(() => {
    const canvas = waveRef.current;
    if (!canvas) return;
    const w = canvas.width;
    const h = canvas.height;
    const ctx = canvas.getContext("2d");
    if (!ctx) return;
    ctx.clearRect(0, 0, w, h);
    ctx.fillStyle = "#fafafa";
    ctx.fillRect(0, 0, w, h);
    if (peaks.length) {
      ctx.fillStyle = "#1890ff";
      const mid = h / 2;
      peaks.forEach((p, i) => {
        const x = (i / peaks.length) * w;
        const amp = p * (h * 0.45);
        ctx.fillRect(x, mid - amp, Math.max(1, w / peaks.length - 0.5), amp * 2);
      });
    }
    if (duration > 0) {
      const playX = (currentTime / duration) * w;
      ctx.strokeStyle = "#cf1322";
      ctx.beginPath();
      ctx.moveTo(playX, 0);
      ctx.lineTo(playX, h);
      ctx.stroke();
      for (const item of spans) {
        const payload = item.payload as AudioSpanPayload;
        if (typeof payload.start !== "number" || typeof payload.end !== "number") continue;
        const x1 = (payload.start / duration) * w;
        const x2 = (payload.end / duration) * w;
        ctx.fillStyle = "rgba(82, 196, 26, 0.25)";
        ctx.fillRect(x1, 0, Math.max(1, x2 - x1), h);
      }
      if (dragRange) {
        const x1 = (Math.min(dragRange.a, dragRange.b) / duration) * w;
        const x2 = (Math.max(dragRange.a, dragRange.b) / duration) * w;
        ctx.fillStyle = "rgba(250, 173, 20, 0.35)";
        ctx.fillRect(x1, 0, Math.max(1, x2 - x1), h);
      }
    }
  }, [peaks, currentTime, duration, spans, dragRange]);

  function clientXToCanvasX(clientX: number): number {
    const canvas = waveRef.current;
    if (!canvas) return 0;
    const rect = canvas.getBoundingClientRect();
    const scaleX = canvas.width / Math.max(rect.width, 1);
    return (clientX - rect.left) * scaleX;
  }

  function addSpan() {
    if (readOnly) return;
    const parsed = parseAudioSpanTimes(spanStart, spanEnd);
    if (!parsed) return;
    if (duration > 0 && parsed.end > duration + 0.05) return;
    onChange([...items, makeAudioSpan(labelId, parsed.start, parsed.end)]);
  }

  function removeAt(index: number) {
    if (readOnly) return;
    onChange(items.filter((_, i) => i !== index));
  }

  function onWavePointerDown(e: ReactPointerEvent<HTMLCanvasElement>) {
    if (readOnly || duration <= 0) return;
    e.currentTarget.setPointerCapture(e.pointerId);
    const x = clientXToCanvasX(e.clientX);
    dragOriginX.current = x;
    const t = timeFromWaveX(x, e.currentTarget.width, duration);
    setDragRange({ a: t, b: t });
  }

  function onWavePointerMove(e: ReactPointerEvent<HTMLCanvasElement>) {
    if (dragOriginX.current == null || duration <= 0) return;
    const x = clientXToCanvasX(e.clientX);
    const t0 = timeFromWaveX(dragOriginX.current, e.currentTarget.width, duration);
    const t1 = timeFromWaveX(x, e.currentTarget.width, duration);
    setDragRange({ a: t0, b: t1 });
  }

  function onWavePointerUp(e: ReactPointerEvent<HTMLCanvasElement>) {
    if (dragOriginX.current == null) return;
    const x = clientXToCanvasX(e.clientX);
    const t0 = timeFromWaveX(dragOriginX.current, e.currentTarget.width, duration);
    const t1 = timeFromWaveX(x, e.currentTarget.width, duration);
    dragOriginX.current = null;
    setDragRange(null);
    if (readOnly || duration <= 0) return;
    const parsed = normalizeDragTimes(t0, t1, DRAG_MIN_DELTA_SEC);
    if (!parsed) return;
    onChange([...items, makeAudioSpan(labelId, parsed.start, parsed.end)]);
  }

  return (
    <Space direction="vertical" style={{ width: "100%", maxWidth: 720 }} size="middle">
      <audio
        ref={audioRef}
        src={mediaUrl ?? undefined}
        controls
        style={{ width: "100%" }}
        onLoadedMetadata={(e) => {
          setDuration(e.currentTarget.duration || 0);
          setCurrentTime(e.currentTarget.currentTime || 0);
        }}
        onTimeUpdate={(e) => setCurrentTime(e.currentTarget.currentTime)}
      />
      <canvas
        ref={waveRef}
        width={640}
        height={120}
        style={{
          width: "100%",
          border: "1px solid #d9d9d9",
          background: "#fff",
          cursor: readOnly || duration <= 0 ? "default" : "crosshair",
          touchAction: "none",
        }}
        onPointerDown={onWavePointerDown}
        onPointerMove={onWavePointerMove}
        onPointerUp={onWavePointerUp}
        onPointerCancel={() => {
          dragOriginX.current = null;
          setDragRange(null);
        }}
      />
      <Typography.Text type="secondary">
        Drag on the waveform to add a span (when editable).
      </Typography.Text>
      <Slider
        min={0}
        max={Math.max(duration, 0.01)}
        step={0.01}
        value={currentTime}
        onChange={(value) => {
          const t = Array.isArray(value) ? value[0] : value;
          setCurrentTime(t);
          if (audioRef.current) audioRef.current.currentTime = t;
        }}
        tooltip={{ formatter: (v) => `${(v ?? 0).toFixed(2)}s` }}
      />
      <Typography.Text type="secondary">
        {currentTime.toFixed(2)}s / {duration.toFixed(2)}s
      </Typography.Text>

      {!readOnly ? (
        <Space wrap>
          <Button
            size="small"
            onClick={() => setSpanStart(currentTime.toFixed(2))}
          >
            Mark start
          </Button>
          <Button size="small" onClick={() => setSpanEnd(currentTime.toFixed(2))}>
            Mark end
          </Button>
          <Input
            style={{ width: 100 }}
            value={spanStart}
            onChange={(e) => setSpanStart(e.target.value)}
            addonBefore="start"
          />
          <Input
            style={{ width: 100 }}
            value={spanEnd}
            onChange={(e) => setSpanEnd(e.target.value)}
            addonBefore="end"
          />
          <Button type="primary" onClick={addSpan}>
            Add span
          </Button>
        </Space>
      ) : null}

      <List
        size="small"
        bordered
        header="Audio spans"
        dataSource={spans}
        locale={{ emptyText: "No spans" }}
        renderItem={(item) => {
          const idx = items.indexOf(item);
          const payload = item.payload as AudioSpanPayload;
          return (
            <List.Item
              actions={
                readOnly
                  ? undefined
                  : [
                      <Button key="rm" type="link" danger onClick={() => removeAt(idx)}>
                        Remove
                      </Button>,
                    ]
              }
            >
              [{payload.start?.toFixed?.(2) ?? payload.start},{" "}
              {payload.end?.toFixed?.(2) ?? payload.end}] {item.label_id}
            </List.Item>
          );
        }}
      />
    </Space>
  );
}
