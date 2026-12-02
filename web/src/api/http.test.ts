import { afterEach, describe, expect, it, vi } from "vitest";
import { apiFetch, setToken } from "./http";

describe("apiFetch", () => {
  afterEach(() => {
    setToken(null);
    vi.unstubAllGlobals();
  });

  it("sends Bearer token when present", async () => {
    setToken("abc");
    const fetchMock = vi.fn().mockResolvedValue(
      new Response(JSON.stringify({ ok: true }), { status: 200 }),
    );
    vi.stubGlobal("fetch", fetchMock);
    await apiFetch("/auth/me");
    expect(fetchMock.mock.calls[0][0]).toBe("/api/v1/auth/me");
    const headers = fetchMock.mock.calls[0][1].headers as Headers;
    expect(headers.get("Authorization")).toBe("Bearer abc");
  });

  it("clears token on 401", async () => {
    setToken("bad");
    vi.stubGlobal(
      "fetch",
      vi.fn().mockResolvedValue(new Response("{}", { status: 401 })),
    );
    await expect(apiFetch("/auth/me")).rejects.toMatchObject({ status: 401 });
    expect(localStorage.getItem("annoforge_token")).toBeNull();
  });
});
