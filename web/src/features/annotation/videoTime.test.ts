import { describe, expect, it } from "vitest";
import {
  filterItemsNearTime,
  stampGeometryTime,
  TIME_EPS_SEC,
} from "./videoTime";
import type { AnnotationDto } from "../../types/annotation";

describe("videoTime", () => {
  const box = (t?: number): AnnotationDto => ({
    label_id: "obj",
    ann_type: "bbox",
    payload: t === undefined ? { x: 0, y: 0, w: 1, h: 1 } : { x: 0, y: 0, w: 1, h: 1, t },
    source: "human",
  });

  it("stampGeometryTime adds t to geometry", () => {
    const stamped = stampGeometryTime([box(), { label_id: "c", ann_type: "classification", payload: {} }], 1.25);
    expect(stamped[0].payload).toMatchObject({ t: 1.25 });
    expect(stamped[1].payload).not.toHaveProperty("t");
  });

  it("filterItemsNearTime keeps nearby and untimed", () => {
    const items = [box(1.0), box(5.0), box()];
    const near = filterItemsNearTime(items, 1.02, TIME_EPS_SEC);
    expect(near).toHaveLength(2);
    expect(near.map((i) => (i.payload as { t?: number }).t)).toEqual([1.0, undefined]);
  });
});
