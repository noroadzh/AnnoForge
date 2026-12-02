import { describe, expect, it } from "vitest";
import {
  extractAnnotationTypes,
  extractLabels,
  mergeAnnotationTypesDefinition,
  mergeLabelsDefinition,
} from "./labelSchema";

describe("labelSchema helpers", () => {
  it("extracts labels and merges without dropping other keys", () => {
    const definition = {
      colors: { car: "#f00" },
      labels: [{ id: "car", name: "Car" }],
    };
    expect(extractLabels(definition)).toEqual([{ id: "car", name: "Car" }]);
    expect(
      mergeLabelsDefinition(definition, [
        { id: "car", name: "Car" },
        { id: "person", name: "Person" },
      ]),
    ).toEqual({
      colors: { car: "#f00" },
      labels: [
        { id: "car", name: "Car" },
        { id: "person", name: "Person" },
      ],
    });
  });

  it("extracts and merges annotation_types", () => {
    expect(extractAnnotationTypes({ annotation_types: ["image", "video"] })).toEqual([
      "image",
      "video",
    ]);
    expect(
      mergeAnnotationTypesDefinition({ labels: [] }, ["text", "audio"]),
    ).toEqual({ labels: [], annotation_types: ["text", "audio"] });
  });
});
