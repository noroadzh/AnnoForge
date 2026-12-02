import { describe, expect, it } from "vitest";
import { PLACEHOLDER_IMAGE, resolveImageUrl } from "./imageUrl";

describe("resolveImageUrl", () => {
  it("prefers override", () => {
    expect(resolveImageUrl("demo.jpg", "https://example.com/a.png")).toBe(
      "https://example.com/a.png",
    );
  });

  it("uses http media_key", () => {
    expect(resolveImageUrl("https://cdn/x.jpg")).toBe("https://cdn/x.jpg");
  });

  it("falls back to placeholder", () => {
    expect(resolveImageUrl("local/key.jpg")).toBe(PLACEHOLDER_IMAGE);
  });
});
