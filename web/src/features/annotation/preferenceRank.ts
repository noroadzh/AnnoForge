import type { AnnotationDto, PreferenceRankPayload } from "../../types/annotation";

export type PreferenceCandidate = {
  key: string;
  label: string;
  text: string;
};

const RESPONSE_KEY = /^response_([a-z0-9]+)$/i;

export function listPreferenceCandidates(
  meta: Record<string, unknown> | null | undefined,
): PreferenceCandidate[] {
  const m = meta ?? {};
  const found: PreferenceCandidate[] = [];
  for (const [key, value] of Object.entries(m)) {
    const match = RESPONSE_KEY.exec(key);
    if (!match || typeof value !== "string") continue;
    found.push({
      key,
      label: match[1].toUpperCase(),
      text: value,
    });
  }
  found.sort((a, b) => a.key.localeCompare(b.key));
  return found;
}

export function defaultRankOrder(candidates: PreferenceCandidate[]): string[] {
  return candidates.map((c) => c.key);
}

export function isPreferenceRank(item: AnnotationDto): boolean {
  return item.ann_type === "preference_rank";
}

export function makePreferenceRank(order: string[]): AnnotationDto {
  const payload: PreferenceRankPayload = { order: [...order] };
  return {
    label_id: "preference",
    ann_type: "preference_rank",
    payload,
    source: "human",
    status: "draft",
  };
}

export function upsertHumanRank(
  items: AnnotationDto[],
  order: string[],
): AnnotationDto[] {
  const withoutHumanRank = items.filter(
    (i) => !(isPreferenceRank(i) && (i.source ?? "human") !== "model"),
  );
  return [...withoutHumanRank, makePreferenceRank(order)];
}

export function currentHumanRank(items: AnnotationDto[]): string[] | null {
  const human = items.find(
    (i) => isPreferenceRank(i) && (i.source ?? "human") !== "model",
  );
  if (!human) return null;
  const order = (human.payload as PreferenceRankPayload).order;
  return Array.isArray(order) ? order.map(String) : null;
}

export function moveRankItem(
  order: string[],
  index: number,
  direction: -1 | 1,
): string[] {
  const next = [...order];
  const target = index + direction;
  if (index < 0 || index >= next.length || target < 0 || target >= next.length) {
    return next;
  }
  const tmp = next[index];
  next[index] = next[target];
  next[target] = tmp;
  return next;
}
