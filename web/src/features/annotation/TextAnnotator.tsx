import { Button, Input, List, Space, Typography } from "antd";
import { useState } from "react";
import type { AnnotationDto } from "../../types/annotation";
import {
  isClassification,
  isSpan,
  makeClassification,
  makeSpan,
  parseSpanOffsets,
} from "./textPayload";

type Props = {
  text: string;
  items: AnnotationDto[];
  labelId: string;
  onChange: (items: AnnotationDto[]) => void;
};

export function TextAnnotator({ text, items, labelId, onChange }: Props) {
  const [spanStart, setSpanStart] = useState("0");
  const [spanEnd, setSpanEnd] = useState("0");

  const classifications = items.filter(isClassification);
  const spans = items.filter(isSpan);

  function addClassification() {
    const cleaned = labelId.trim() || "label";
    onChange([...items, makeClassification(cleaned)]);
  }

  function addSpan() {
    const parsed = parseSpanOffsets(spanStart, spanEnd);
    if (!parsed) return;
    if (parsed.end > text.length) return;
    const cleaned = labelId.trim() || "span";
    onChange([...items, makeSpan(cleaned, parsed.start, parsed.end)]);
  }

  function removeAt(indexInAll: number) {
    onChange(items.filter((_, i) => i !== indexInAll));
  }

  return (
    <Space direction="vertical" style={{ width: "100%", maxWidth: 720 }} size="middle">
      <Typography.Text strong>Text</Typography.Text>
      <Typography.Paragraph
        style={{
          whiteSpace: "pre-wrap",
          border: "1px solid #d9d9d9",
          padding: 12,
          background: "#fff",
          minHeight: 120,
        }}
      >
        {text || "(empty text)"}
      </Typography.Paragraph>

      <Typography.Text strong>Classification</Typography.Text>
      <Button onClick={addClassification}>Add classification ({labelId || "label"})</Button>
      <List
        size="small"
        bordered
        dataSource={classifications}
        locale={{ emptyText: "No classifications" }}
        renderItem={(item) => {
          const idx = items.indexOf(item);
          return (
            <List.Item
              actions={[
                <Button key="rm" type="link" danger onClick={() => removeAt(idx)}>
                  Remove
                </Button>,
              ]}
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
        />
        <Input
          style={{ width: 100 }}
          value={spanEnd}
          onChange={(e) => setSpanEnd(e.target.value)}
          addonBefore="end"
        />
        <Button onClick={addSpan}>Add span</Button>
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
              actions={[
                <Button key="rm" type="link" danger onClick={() => removeAt(idx)}>
                  Remove
                </Button>,
              ]}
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
