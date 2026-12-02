import type { AnnotationDto, PreferencePairPayload } from "../../types/annotation";

export type PreferenceMeta = {
  prompt: string;
  response_a: string;
  response_b: string;
};

export type PreferenceChoice = "a" | "b" | "tie";

export function isPreferencePair(item: AnnotationDto): boolean {
  return item.ann_type === "preference_pair";
}

export function makePreferencePair(chosen: PreferenceChoice): AnnotationDto {
  const payload: PreferencePairPayload = {
    a_ref: "response_a",
    b_ref: "response_b",
    chosen,
  };
  return {
    label_id: "preference",
    ann_type: "preference_pair",
    payload,
    source: "human",
    status: "draft",
  };
}

export function readPreferenceMeta(
  meta: Record<string, unknown> | null | undefined,
): PreferenceMeta {
  const m = meta ?? {};
  return {
    prompt: typeof m.prompt === "string" ? m.prompt : "",
    response_a: typeof m.response_a === "string" ? m.response_a : "",
    response_b: typeof m.response_b === "string" ? m.response_b : "",
  };
}

export function upsertHumanPreference(
  items: AnnotationDto[],
  chosen: PreferenceChoice,
): AnnotationDto[] {
  const withoutHumanPair = items.filter(
    (i) => !(isPreferencePair(i) && (i.source ?? "human") !== "model"),
  );
  return [...withoutHumanPair, makePreferencePair(chosen)];
}

export function currentHumanChoice(items: AnnotationDto[]): PreferenceChoice | null {
  const human = items.find(
    (i) => isPreferencePair(i) && (i.source ?? "human") !== "model",
  );
  if (!human) return null;
  const chosen = (human.payload as PreferencePairPayload).chosen;
  if (chosen === "a" || chosen === "b" || chosen === "tie") return chosen;
  return null;
}
