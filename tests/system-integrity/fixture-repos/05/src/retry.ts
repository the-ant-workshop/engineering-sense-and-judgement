export function shouldRetry(attempt: number, max: number): boolean {
  return attempt < max;
}

export function backoffMs(n: number): number {
  return Math.min(1000 * 2 ** n, 30_000);
}
