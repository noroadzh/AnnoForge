import { apiFetch } from "./http";
import type { TokenResponse, User } from "../types/auth";

export function register(body: {
  email: string;
  password: string;
  display_name: string;
}): Promise<User> {
  return apiFetch<User>("/auth/register", {
    method: "POST",
    body: JSON.stringify(body),
  });
}

export function login(body: { email: string; password: string }): Promise<TokenResponse> {
  return apiFetch<TokenResponse>("/auth/login", {
    method: "POST",
    body: JSON.stringify(body),
  });
}

export function me(): Promise<User> {
  return apiFetch<User>("/auth/me");
}

export function updateProfile(displayName: string): Promise<User> {
  return apiFetch<User>("/auth/me", {
    method: "PATCH",
    body: JSON.stringify({ display_name: displayName }),
  });
}

export function changePassword(body: {
  current_password: string;
  new_password: string;
}): Promise<void> {
  return apiFetch<void>("/auth/me/password", {
    method: "POST",
    body: JSON.stringify(body),
  });
}

export function logout(): Promise<void> {
  return apiFetch<void>("/auth/logout", { method: "POST" });
}
