
import { test, expect } from '@playwright/test';
import { pathToFileURL } from 'url';
import path from 'path';

const pageUrl = (name: string) =>
  pathToFileURL(path.resolve(__dirname, '..', name)).href;

const DEMO = process.env.DEMO ?? 'demo-v1.html';

// Эхний туршилт: ID locator
test(`ID locator — ${DEMO}`, async ({ page }) => {
  await page.goto(pageUrl(DEMO));
  await page.locator('#loginBtn').click();
});

// Хоёр дахь туршилт: AI-ийн санал болгосон CSS locator
test(`AI CSS locator — ${DEMO}`, async ({ page }) => {
  await page.goto(pageUrl(DEMO));
  await page.locator('button[type="submit"]').click();
});

// Гурав дахь туршилт: Semantic locator
test(`Semantic locator — ${DEMO}`, async ({ page }) => {
  await page.goto(pageUrl(DEMO));
  await page.getByRole('button', { name: 'Нэвтрэх' }).click();
});
