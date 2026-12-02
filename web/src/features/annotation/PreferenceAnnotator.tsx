import { Button, Radio, Space, Typography } from "antd";
import type { AnnotationDto } from "../../types/annotation";
import {
  currentHumanChoice,
  type PreferenceChoice,
  type PreferenceMeta,
  upsertHumanPreference,
} from "./preferencePayload";

type Props = {
  meta: PreferenceMeta;
  items: AnnotationDto[];
  onChange: (items: AnnotationDto[]) => void;
  readOnly?: boolean;
};

export function PreferenceAnnotator({ meta, items, onChange, readOnly }: Props) {
  const chosen = currentHumanChoice(items);

  function pick(value: PreferenceChoice) {
    if (readOnly) return;
    onChange(upsertHumanPreference(items, value));
  }

  return (
    <Space direction="vertical" style={{ width: "100%", maxWidth: 720 }} size="middle">
      <Typography.Text strong>Prompt</Typography.Text>
      <Typography.Paragraph
        style={{
          whiteSpace: "pre-wrap",
          border: "1px solid #d9d9d9",
          padding: 12,
          background: "#fff",
        }}
      >
        {meta.prompt || "(empty prompt)"}
      </Typography.Paragraph>

      <Space align="start" size="large" wrap style={{ width: "100%" }}>
        <div style={{ flex: 1, minWidth: 240 }}>
          <Typography.Text strong>Response A</Typography.Text>
          <Typography.Paragraph
            style={{
              whiteSpace: "pre-wrap",
              border: "1px solid #d9d9d9",
              padding: 12,
              background: "#fff",
              minHeight: 100,
            }}
          >
            {meta.response_a || "(empty)"}
          </Typography.Paragraph>
          {!readOnly ? (
            <Button type={chosen === "a" ? "primary" : "default"} onClick={() => pick("a")}>
              Prefer A
            </Button>
          ) : null}
        </div>
        <div style={{ flex: 1, minWidth: 240 }}>
          <Typography.Text strong>Response B</Typography.Text>
          <Typography.Paragraph
            style={{
              whiteSpace: "pre-wrap",
              border: "1px solid #d9d9d9",
              padding: 12,
              background: "#fff",
              minHeight: 100,
            }}
          >
            {meta.response_b || "(empty)"}
          </Typography.Paragraph>
          {!readOnly ? (
            <Button type={chosen === "b" ? "primary" : "default"} onClick={() => pick("b")}>
              Prefer B
            </Button>
          ) : null}
        </div>
      </Space>

      {!readOnly ? (
        <Radio.Group
          value={chosen ?? undefined}
          onChange={(e) => pick(e.target.value as PreferenceChoice)}
          options={[
            { label: "A", value: "a" },
            { label: "B", value: "b" },
            { label: "Tie", value: "tie" },
          ]}
          optionType="button"
        />
      ) : (
        <Typography.Text type="secondary">
          Choice: {chosen ?? "(none)"}
        </Typography.Text>
      )}
    </Space>
  );
}
