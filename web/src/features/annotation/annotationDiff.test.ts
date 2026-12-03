import { describe, expect, it } from "vitest";
import type { AnnotationDto } from "../../types/annotation";
import {
  GEOM_EPS,
  diffAnnotations,
  fromRevisionItem,
} from "./annotationDiff";

function bbox(
  id: string,
  x: number,
  y: number,
  w = 10,
  h = 10,
): AnnotationDto {
  return {
    id,
    label_id: "object",
    ann_type: "bbox",
    payload: { x, y, w, h },
    source: "human",
    status: "draft",
  };
}

function poly(id: string, points: [number, number][]): AnnotationDto {
  return {
    id,
    label_id: "object",
    ann_type: "polygon",
    payload: { points },
    source: "human",
    status: "draft",
  };
}

describe("diffAnnotations", () => {
  it("classifies bbox add / remove / change / unchanged", () => {
    const revision = [bbox("a", 0, 0), bbox("b", 5, 5), bbox("c", 1, 1)];
    const current = [bbox("b", 5, 5), bbox("c", 2, 2), bbox("d", 9, 9)];
    const d = diffAnnotations(revision, current);
    expect(d.added.map((x) => x.id)).toEqual(["a"]);
    expect(d.removed.map((x) => x.id)).toEqual(["d"]);
    expect(d.changed.map((x) => x.id)).toEqual(["c"]);
    expect(d.unchanged.map((x) => x.id)).toEqual(["b"]);
  });

  it("treats polygon points within GEOM_EPS as unchanged", () => {
    const revision = [poly("p", [[0, 0], [10, 0], [5, 8]])];
    const current = [
      poly("p", [
        [0, GEOM_EPS / 2],
        [10, 0],
        [5, 8],
      ]),
    ];
    const d = diffAnnotations(revision, current);
    expect(d.unchanged.map((x) => x.id)).toEqual(["p"]);
    expect(d.changed).toHaveLength(0);
  });

  it("lists non-geometry preference changes", () => {
    const revision: AnnotationDto[] = [
      {
        id: "pref1",
        label_id: "pair",
        ann_type: "preference_pair",
        payload: { a_ref: "a", b_ref: "b", chosen: "a" },
      },
    ];
    const current: AnnotationDto[] = [
      {
        id: "pref1",
        label_id: "pair",
        ann_type: "preference_pair",
        payload: { a_ref: "a", b_ref: "b", chosen: "b" },
      },
      {
        id: "pref2",
        label_id: "pair",
        ann_type: "preference_pair",
        payload: { a_ref: "c", b_ref: "d", chosen: "tie" },
      },
    ];
    const d = diffAnnotations(revision, current);
    expect(d.changed.map((x) => x.id)).toEqual(["pref1"]);
    expect(d.removed.map((x) => x.id)).toEqual(["pref2"]);
    expect(d.added).toHaveLength(0);
  });
});

describe("fromRevisionItem", () => {
  it("maps snapshot payload field into AnnotationDto", () => {
    const dto = fromRevisionItem({
      id: "x",
      label_id: "object",
      ann_type: "bbox",
      payload: { x: 1, y: 2, w: 3, h: 4 },
      source: "human",
      model_name: null,
      status: "draft",
    });
    expect(dto).toEqual({
      id: "x",
      label_id: "object",
      ann_type: "bbox",
      payload: { x: 1, y: 2, w: 3, h: 4 },
      source: "human",
      model_name: null,
      status: "draft",
    });
  });
});
