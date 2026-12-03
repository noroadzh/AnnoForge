import { expect, test } from "@playwright/test";

const live = Boolean(process.env.E2E_BASE_URL);

test.describe("AnnoForge smoke", () => {
  test.skip(!live, "Set E2E_BASE_URL to a running web origin (API proxied) to run smoke");

  test("register → projects → create project → open annotator", async ({ page }) => {
    const email = `e2e_${Date.now()}@example.com`;
    const password = "password123";

    await page.goto("/register");
    await page.getByLabel(/email/i).fill(email);
    await page.getByLabel(/password/i).fill(password);
    const display = page.getByLabel(/display/i);
    if (await display.count()) {
      await display.fill("E2E User");
    }
    await page.getByRole("button", { name: /register|sign up|创建/i }).click();
    await page.waitForURL(/\/projects/);

    await page.getByRole("button", { name: /new project|create/i }).first().click();
    const nameInput = page.getByLabel(/name/i).first();
    await nameInput.fill(`E2E Proj ${Date.now()}`);
    await page.getByRole("button", { name: /create|ok|submit/i }).last().click();
    await expect(page.getByText(/E2E Proj/i).first()).toBeVisible({ timeout: 15_000 });

    await page.getByText(/E2E Proj/i).first().click();
    await expect(page).toHaveURL(/\/projects\/[^/]+/);

    // Text task needs no media upload — enough to reach the annotator route.
    await page.getByRole("button", { name: /new task/i }).click();
    await page.getByLabel(/^modality$/i).click();
    await page.getByRole("option", { name: /^text$/i }).click();
    await page.getByLabel(/text body/i).fill("E2E smoke text for annotation.");
    await page.getByRole("button", { name: /^create$/i }).click();
    await expect(page.getByRole("link", { name: /^open$/i }).first()).toBeVisible({
      timeout: 15_000,
    });

    await page.getByRole("link", { name: /^open$/i }).first().click();
    await expect(page).toHaveURL(/\/projects\/[^/]+\/tasks\/[^/]+/);
  });
});
