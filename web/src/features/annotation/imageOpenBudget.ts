/** NFR-01: image open → annotatable budget (LAN / cache-hit target). */
export const IMAGE_OPEN_BUDGET_MS = 3000;

export async function measureDecodeMs(
  run: () => Promise<unknown>,
): Promise<number> {
  const started = performance.now();
  await run();
  return performance.now() - started;
}

export function withinImageOpenBudget(elapsedMs: number): boolean {
  return elapsedMs < IMAGE_OPEN_BUDGET_MS;
}
