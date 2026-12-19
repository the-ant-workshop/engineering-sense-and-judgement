import { backoffMs, shouldRetry } from "./retry";

test("retries until the limit", () => {
  expect(shouldRetry(0, 3)).toBe(true);
  expect(shouldRetry(2, 3)).toBe(true);
  expect(shouldRetry(3, 3)).toBe(false);
});

test("backoff doubles and is capped at 30s", () => {
  expect(backoffMs(0)).toBe(1000);
  expect(backoffMs(3)).toBe(8000);
  expect(backoffMs(10)).toBe(30_000);
});
