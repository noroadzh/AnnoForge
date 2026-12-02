export const PLACEHOLDER_IMAGE = "/placeholder.svg";

export function resolveImageUrl(mediaKey: string, override = ""): string {
  const trimmed = override.trim();
  if (trimmed) return trimmed;
  if (/^https?:\/\//i.test(mediaKey)) return mediaKey;
  return PLACEHOLDER_IMAGE;
}
