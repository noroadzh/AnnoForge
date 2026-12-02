import { beforeEach, describe, expect, it, vi } from "vitest";
import { setToken } from "../api/http";

vi.mock("../api/auth", () => ({
  login: vi.fn(),
  register: vi.fn(),
  me: vi.fn(),
}));

import * as authApi from "../api/auth";
import { useAuthStore } from "./authStore";

describe("authStore", () => {
  beforeEach(() => {
    setToken(null);
    useAuthStore.setState({ user: null, token: null, ready: false });
    vi.clearAllMocks();
  });

  it("logout clears token and user", () => {
    setToken("x");
    useAuthStore.setState({
      token: "x",
      user: { id: "1", email: "a@b.c", display_name: "A" },
      ready: true,
    });
    useAuthStore.getState().logout();
    expect(useAuthStore.getState().token).toBeNull();
    expect(useAuthStore.getState().user).toBeNull();
    expect(localStorage.getItem("annoforge_token")).toBeNull();
  });

  it("login stores token and user", async () => {
    vi.mocked(authApi.login).mockResolvedValue({
      access_token: "tok",
      token_type: "bearer",
    });
    vi.mocked(authApi.me).mockResolvedValue({
      id: "1",
      email: "a@b.c",
      display_name: "A",
    });
    await useAuthStore.getState().login("a@b.c", "secret1");
    expect(useAuthStore.getState().token).toBe("tok");
    expect(useAuthStore.getState().user?.email).toBe("a@b.c");
  });
});
