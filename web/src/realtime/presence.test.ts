import { describe, expect, it } from "vitest";
import { formatPresenceLabel, presenceUsersFromEvent } from "./presence";

describe("presenceUsersFromEvent", () => {
  it("parses presence.update users", () => {
    const users = presenceUsersFromEvent({
      type: "presence.update",
      users: [
        { user_id: "u1", email: "a@ex.com" },
        { user_id: "u2", email: null },
      ],
    });
    expect(users).toEqual([
      { user_id: "u1", email: "a@ex.com" },
      { user_id: "u2", email: null },
    ]);
  });

  it("returns null for other events", () => {
    expect(presenceUsersFromEvent({ type: "task.updated" })).toBeNull();
  });
});

describe("formatPresenceLabel", () => {
  it("formats empty and emails", () => {
    expect(formatPresenceLabel([])).toBe("Online: (none)");
    expect(
      formatPresenceLabel([{ user_id: "u1", email: "a@ex.com" }]),
    ).toBe("Online: a@ex.com");
  });
});
