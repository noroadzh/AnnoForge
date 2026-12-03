import { Button, Input, List, Space, Typography } from "antd";
import { useRef, useState } from "react";
import type { AnnotationDto } from "../../types/annotation";
import {
  isClassification,
  isSpan,
  makeClassification,
  makeSpan,
  offsetsFromSelection,
  parseSpanOffsets,
  splitTextBySpans,
} from "./textPayload";

type Props = {
  text: string;
  items: AnnotationDto[];
  labelId: string;
  onChange: (items: AnnotationDto[]) => void;
  readOnly?: boolean;
};

export function TextAnnotator({
  text,
  items,
  labelId,
  onChange,
  readOnly = false,
}: Props) {
  const [spanStart, setSpanStart] = useState("0");
  const [spanEnd, setSpanEnd] = useState("0");
  const bodyRef = useRef<HTMLDivElement | null>(null);

  const classifications = items.filter(isClassification);
  const spans = items.filter(isSpan);
  const spanRanges = spans
    .map((item) => {
      const payload = item.payload as { start?: number; end?: number };
      if (typeof payload.start !== "number" || typeof payload.end !== "number") return null;
      return { start: payload.start, end: payload.end };
    })
    .filter((x): x is { start: number; end: number } => x != null);
  const displayText = text || "(empty text)";
  const segments = text ? splitTextBySpans(text, spanRanges) : [{ text: displayText, span: false }];

  function addClassification() {
    if (readOnly) return;
    const cleaned = labelId.trim() || "label";
    onChange([...items, makeClassification(cleaned)]);
  }

  function addSpan() {
    if (readOnly) return;
    const parsed = parseSpanOffsets(spanStart, spanEnd);
    if (!parsed) return;
    if (parsed.end > text.length) return;
    const cleaned = labelId.trim() || "span";
    onChange([...items, makeSpan(cleaned, parsed.start, parsed.end)]);
  }

  function addSpanFromSelection() {
    if (readOnly) return;
    const root = bodyRef.current;
    if (!root) return;
    const parsed = offsetsFromSelection(root, window.getSelection());
    if (!parsed) return;
    if (parsed.end > text.length) return;
    const cleaned = labelId.trim() || "span";
    onChange([...items, makeSpan(cleaned, parsed.start, parsed.end)]);
  }

  function removeAt(indexInAll: number) {
    if (readOnly) return;
    onChange(items.filter((_, i) => i !== indexInAll));
  }

  return (
    <Space direction="vertical" style={{ width: "100%", maxWidth: 720 }} size="middle">
      <Typography.Text strong>Text</Typography.Text>
      <div
        ref={bodyRef}
        style={{
          whiteSpace: "pre-wrap",
          border: "1px solid #d9d9d9",
          padding: 12,
          background: "#fff",
          minHeight: 120,
        }}
      >
        {segments.map((seg, i) =>
          seg.span ? (
            <mark key={i} style={{ background: "#fff1b8", padding: 0 }}>
              {seg.text}
            </mark>
          ) : (
            <span key={i}>{seg.text}</span>
          ),
        )}
      </div>

      <Typography.Text strong>Classification</Typography.Text>
      <Button onClick={addClassification} disabled={readOnly}>
        Add classification ({labelId || "label"})
      </Button>
      <List
        size="small"
        bordered
        dataSource={classifications}
        locale={{ emptyText: "No classifications" }}
        renderItem={(item) => {
          const idx = items.indexOf(item);
          return (
            <List.Item
              actions={
                readOnly
                  ? []
                  : [
                      <Button key="rm" type="link" danger onClick={() => removeAt(idx)}>
                        Remove
                      </Button>,
                    ]
              }
            >
              {item.label_id}
            </List.Item>
          );
        }}
      />

      <Typography.Text strong>Span</Typography.Text>
      <Space wrap>
        <Input
          style={{ width: 100 }}
          value={spanStart}
          onChange={(e) => setSpanStart(e.target.value)}
          addonBefore="start"
          disabled={readOnly}
        />
        <Input
          style={{ width: 100 }}
          value={spanEnd}
          onChange={(e) => setSpanEnd(e.target.value)}
          addonBefore="end"
          disabled={readOnly}
        />
        <Button onClick={addSpan} disabled={readOnly}>
          Add span
        </Button>
        <Button onClick={addSpanFromSelection} disabled={readOnly || !text}>
          Add span from selection
        </Button>
      </Space>
      <List
        size="small"
        bordered
        dataSource={spans}
        locale={{ emptyText: "No spans" }}
        renderItem={(item) => {
          const idx = items.indexOf(item);
          const payload = item.payload as { start?: number; end?: number };
          const slice =
            typeof payload.start === "number" && typeof payload.end === "number"
              ? text.slice(payload.start, payload.end)
              : "";
          return (
            <List.Item
              actions={
                readOnly
                  ? []
                  : [
                      <Button key="rm" type="link" danger onClick={() => removeAt(idx)}>
                        Remove
                      </Button>,
                    ]
              }
            >
              [{payload.start}, {payload.end}) {item.label_id}
              {slice ? ` — “${slice}”` : ""}
            </List.Item>
          );
        }}
      />
    </Space>
  );
}
