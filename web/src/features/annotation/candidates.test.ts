import { describe, expect, it } from "vitest";
import { isCandidateAnnotation } from "./candidates";

describe("isCandidateAnnotation", () => {
  it("detects model source and candidate status", () => {
    expect(isCandidateAnnotation({ source: "model", status: "draft" })).toBe(true);
    expect(isCandidateAnnotation({ source: "human", status: "candidate" })).toBe(true);
    expect(isCandidateAnnotation({ source: "human", status: "draft" })).toBe(false);
  });
});
