import { create } from "zustand";
import * as authApi from "../api/auth";
import { getToken, setToken } from "../api/http";
import type { User } from "../types/auth";

type AuthState = {
  user: User | null;
  token: string | null;
  ready: boolean;
  login: (email: string, password: string) => Promise<void>;
  register: (email: string, password: string, displayName: string) => Promise<void>;
  updateProfile: (displayName: string) => Promise<void>;
  changePassword: (currentPassword: string, newPassword: string) => Promise<void>;
  logout: () => Promise<void>;
  restore: () => Promise<void>;
};

export const useAuthStore = create<AuthState>((set) => ({
  user: null,
  token: getToken(),
  ready: false,

  async login(email, password) {
    const { access_token } = await authApi.login({ email, password });
    setToken(access_token);
    const user = await authApi.me();
    set({ token: access_token, user, ready: true });
  },

  async register(email, password, displayName) {
    await authApi.register({
      email,
      password,
      display_name: displayName,
    });
    // API register returns UserOut only — establish session via login.
    const { access_token } = await authApi.login({ email, password });
    setToken(access_token);
    const user = await authApi.me();
    set({ token: access_token, user, ready: true });
  },

  async updateProfile(displayName) {
    const user = await authApi.updateProfile(displayName);
    set({ user });
  },

  async changePassword(currentPassword, newPassword) {
    await authApi.changePassword({
      current_password: currentPassword,
      new_password: newPassword,
    });
  },

  async logout() {
    try {
      if (getToken()) {
        await authApi.logout();
      }
    } catch {
      // Still clear local session for stateless JWT.
    }
    setToken(null);
    set({ token: null, user: null, ready: true });
  },

  async restore() {
    const token = getToken();
    if (!token) {
      set({ token: null, user: null, ready: true });
      return;
    }
    try {
      const user = await authApi.me();
      set({ token, user, ready: true });
    } catch {
      setToken(null);
      set({ token: null, user: null, ready: true });
    }
  },
}));
