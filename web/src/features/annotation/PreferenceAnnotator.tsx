import { Button, Radio, Space, Typography } from "antd";
import type { AnnotationDto } from "../../types/annotation";
import {
  currentHumanChoice,
  type PreferenceChoice,
  type PreferenceMeta,
  upsertHumanPreference,
} from "./preferencePayload";
import {
  currentHumanRank,
  defaultRankOrder,
  listPreferenceCandidates,
  moveRankItem,
  upsertHumanRank,
} from "./preferenceRank";

type Props = {
  meta: PreferenceMeta;
  rawMeta?: Record<string, unknown> | null;
  items: AnnotationDto[];
  onChange: (items: AnnotationDto[]) => void;
  readOnly?: boolean;
};

export function PreferenceAnnotator({
  meta,
  rawMeta,
  items,
  onChange,
  readOnly,
}: Props) {
  const chosen = currentHumanChoice(items);
  const candidates = listPreferenceCandidates(
    rawMeta ?? {
      response_a: meta.response_a,
      response_b: meta.response_b,
    },
  );
  const rank =
    currentHumanRank(items) ??
    (candidates.length >= 2 ? defaultRankOrder(candidates) : []);

  function pick(value: PreferenceChoice) {
    if (readOnly) return;
    onChange(upsertHumanPreference(items, value));
  }

  function reorder(index: number, direction: -1 | 1) {
    if (readOnly) return;
    onChange(upsertHumanRank(items, moveRankItem(rank, index, direction)));
  }

  const byKey = new Map(candidates.map((c) => [c.key, c]));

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

      {candidates.length >= 2 ? (
        <Space direction="vertical" style={{ width: "100%" }} size="small">
          <Typography.Text strong>Ranking (best → worst)</Typography.Text>
          {rank.map((key, index) => {
            const candidate = byKey.get(key);
            return (
              <Space key={key} align="start" style={{ width: "100%" }}>
                <Typography.Text style={{ width: 28 }}>{index + 1}.</Typography.Text>
                <div style={{ flex: 1 }}>
                  <Typography.Text strong>
                    {candidate?.label ?? key}
                  </Typography.Text>
                  <Typography.Paragraph
                    style={{
                      whiteSpace: "pre-wrap",
                      marginBottom: 0,
                      border: "1px solid #f0f0f0",
                      padding: 8,
                      background: "#fafafa",
                    }}
                  >
                    {candidate?.text || "(empty)"}
                  </Typography.Paragraph>
                </div>
                {!readOnly ? (
                  <Space direction="vertical" size={4}>
                    <Button
                      size="small"
                      disabled={index === 0}
                      onClick={() => reorder(index, -1)}
                    >
                      Up
                    </Button>
                    <Button
                      size="small"
                      disabled={index === rank.length - 1}
                      onClick={() => reorder(index, 1)}
                    >
                      Down
                    </Button>
                  </Space>
                ) : null}
              </Space>
            );
          })}
        </Space>
      ) : null}
    </Space>
  );
}
