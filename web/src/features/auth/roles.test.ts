import { describe, expect, it } from "vitest";
import { canAdmin, canAnnotate, roleAtLeast } from "./roles";

describe("roleAtLeast", () => {
  it("orders viewer < annotator < admin", () => {
    expect(roleAtLeast("viewer", "viewer")).toBe(true);
    expect(roleAtLeast("viewer", "annotator")).toBe(false);
    expect(roleAtLeast("annotator", "annotator")).toBe(true);
    expect(roleAtLeast("annotator", "admin")).toBe(false);
    expect(roleAtLeast("admin", "annotator")).toBe(true);
    expect(roleAtLeast("admin", "admin")).toBe(true);
  });

  it("rejects unknown roles", () => {
    expect(roleAtLeast("unknown", "viewer")).toBe(false);
    expect(roleAtLeast("viewer", "unknown")).toBe(false);
  });
});

describe("capability helpers", () => {
  it("canAnnotate requires annotator+", () => {
    expect(canAnnotate("viewer")).toBe(false);
    expect(canAnnotate("annotator")).toBe(true);
    expect(canAnnotate("admin")).toBe(true);
    expect(canAnnotate(null)).toBe(false);
  });

  it("canAdmin requires admin", () => {
    expect(canAdmin("viewer")).toBe(false);
    expect(canAdmin("annotator")).toBe(false);
    expect(canAdmin("admin")).toBe(true);
    expect(canAdmin(undefined)).toBe(false);
  });
});
