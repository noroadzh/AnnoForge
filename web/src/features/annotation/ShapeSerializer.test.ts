import { describe, expect, it } from "vitest";
import {
  fromApiItem,
  isGeometryAnnType,
  isPolygonPayload,
  payloadFromPolygonPoints,
  payloadFromRect,
  rectPropsFromPayload,
  toPutItem,
} from "./ShapeSerializer";

describe("ShapeSerializer", () => {
  it("round-trips bbox payload via rect props", () => {
    const payload = { x: 10, y: 20, w: 30, h: 40 };
    const props = rectPropsFromPayload(payload);
    expect(payloadFromRect({ ...props, scaleX: 1, scaleY: 1 })).toEqual(payload);
  });

  it("applies scale when exporting payload", () => {
    expect(
      payloadFromRect({ left: 0, top: 0, width: 10, height: 5, scaleX: 2, scaleY: 3 }),
    ).toEqual({ x: 0, y: 0, w: 20, h: 15 });
  });

  it("maps API item to DTO and back to put item", () => {
    const dto = fromApiItem({
      id: "a1",
      label_id: "car",
      ann_type: "bbox",
      payload_json: { x: 1, y: 2, w: 3, h: 4 },
      source: "human",
      model_name: null,
      status: "draft",
    });
    expect(dto).toEqual({
      id: "a1",
      label_id: "car",
      ann_type: "bbox",
      payload: { x: 1, y: 2, w: 3, h: 4 },
      source: "human",
      model_name: null,
      status: "draft",
    });
    expect(toPutItem(dto!)).toMatchObject({
      label_id: "car",
      ann_type: "bbox",
      payload: { x: 1, y: 2, w: 3, h: 4 },
    });
  });

  it("round-trips polygon API items", () => {
    const dto = fromApiItem({
      id: "p1",
      label_id: "car",
      ann_type: "polygon",
      payload_json: {
        points: [
          [0, 0],
          [10, 0],
          [5, 8],
        ],
      },
      source: "human",
      model_name: null,
      status: "draft",
    });
    expect(dto?.ann_type).toBe("polygon");
    expect(dto?.payload).toEqual({
      points: [
        [0, 0],
        [10, 0],
        [5, 8],
      ],
    });
    expect(toPutItem(dto!).ann_type).toBe("polygon");
  });

  it("round-trips segmentation API items as geometry", () => {
    const dto = fromApiItem({
      id: "s1",
      label_id: "region",
      ann_type: "segmentation",
      payload_json: {
        points: [
          [1, 1],
          [4, 1],
          [4, 4],
          [1, 4],
        ],
      },
      source: "human",
      model_name: null,
      status: "draft",
    });
    expect(dto?.ann_type).toBe("segmentation");
    expect(isGeometryAnnType("segmentation")).toBe(true);
    expect(toPutItem(dto!).ann_type).toBe("segmentation");
  });

  it("rejects short polygon payloads", () => {
    expect(isPolygonPayload({ points: [[0, 0], [1, 1]] })).toBe(false);
    expect(payloadFromPolygonPoints([{ x: 0, y: 0 }, { x: 1, y: 1 }])).toBeNull();
    expect(
      fromApiItem({
        id: "a1",
        label_id: "car",
        ann_type: "polygon",
        payload_json: { points: [[0, 0], [1, 1]] },
        source: "human",
        model_name: null,
        status: "draft",
      }),
    ).toBeNull();
  });

  it("keeps preference_pair opaque", () => {
    const dto = fromApiItem({
      id: "p1",
      label_id: "llm",
      ann_type: "preference_pair",
      payload_json: { a_ref: "response_a", b_ref: "response_b", chosen: "a" },
      source: "model",
      model_name: "llm-preference",
      status: "candidate",
    });
    expect(dto?.ann_type).toBe("preference_pair");
    expect(dto?.payload).toEqual({
      a_ref: "response_a",
      b_ref: "response_b",
      chosen: "a",
    });
  });
});
