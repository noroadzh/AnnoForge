import { describe, expect, it } from "vitest";
import {
  makeClassification,
  makeSpan,
  offsetsFromSelection,
  parseSpanOffsets,
  splitTextBySpans,
} from "./textPayload";

describe("textPayload", () => {
  it("builds classification and span items", () => {
    expect(makeClassification("pos").ann_type).toBe("classification");
    expect(makeSpan("ent", 1, 4).payload).toEqual({ start: 1, end: 4 });
  });

  it("validates span offsets", () => {
    expect(parseSpanOffsets("0", "3")).toEqual({ start: 0, end: 3 });
    expect(parseSpanOffsets("3", "1")).toBeNull();
    expect(parseSpanOffsets("a", "2")).toBeNull();
  });

  it("splits text around spans and clamps", () => {
    expect(splitTextBySpans("abcdef", [{ start: 2, end: 4 }])).toEqual([
      { text: "ab", span: false },
      { text: "cd", span: true },
      { text: "ef", span: false },
    ]);
    expect(splitTextBySpans("ab", [{ start: -1, end: 99 }])).toEqual([{ text: "ab", span: true }]);
  });

  it("maps selection offsets inside a root", () => {
    const root = document.createElement("div");
    root.appendChild(document.createTextNode("hello world"));
    document.body.appendChild(root);
    const range = document.createRange();
    range.setStart(root.firstChild!, 6);
    range.setEnd(root.firstChild!, 11);
    const sel = window.getSelection()!;
    sel.removeAllRanges();
    sel.addRange(range);
    expect(offsetsFromSelection(root, sel)).toEqual({ start: 6, end: 11 });
    sel.removeAllRanges();
    expect(offsetsFromSelection(root, sel)).toBeNull();
    root.remove();
  });
});
