const ROLE_ORDER: Record<string, number> = {
  viewer: 0,
  annotator: 1,
  admin: 2,
};

export function roleAtLeast(role: string, minimum: string): boolean {
  const have = ROLE_ORDER[role];
  const need = ROLE_ORDER[minimum];
  if (have === undefined || need === undefined) return false;
  return have >= need;
}

export function canAnnotate(role: string | null | undefined): boolean {
  return role != null && roleAtLeast(role, "annotator");
}

export function canAdmin(role: string | null | undefined): boolean {
  return role != null && roleAtLeast(role, "admin");
}
