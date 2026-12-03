import type { ProjectEvent } from "./projectSocket";

export type PresenceUser = { user_id: string; email: string | null };

export function presenceUsersFromEvent(event: ProjectEvent): PresenceUser[] | null {
  if (event.type !== "presence.update") return null;
  const raw = event.users;
  if (!Array.isArray(raw)) return [];
  const out: PresenceUser[] = [];
  for (const item of raw) {
    if (!item || typeof item !== "object") continue;
    const row = item as Record<string, unknown>;
    if (typeof row.user_id !== "string") continue;
    out.push({
      user_id: row.user_id,
      email: typeof row.email === "string" ? row.email : null,
    });
  }
  return out;
}

export function formatPresenceLabel(users: PresenceUser[]): string {
  if (!users.length) return "Online: (none)";
  const labels = users.map((u) => u.email || u.user_id.slice(0, 8));
  return `Online: ${labels.join(", ")}`;
}
