# Ажил 3. AI-assisted locator healing

AI: ChatGPT
Загвар: GPT-6.2 Sol
Огноо: 2026-12-18

## AI-д өгсөн асуудал

Demo V1 дээр #loginBtn locator амжилттай ажилласан.
Demo V2 дээр HTML бүтэц өөрчлөгдсөн тул уг locator
элементийг олж чадахгүй TimeoutError өгсөн.

Шинэ DOM-д тохирох locator, итгэлцлийн түвшин,
сонгосон үндэслэл болон semantic locator санал болгох.

## Анхны locator

page.locator('#loginBtn')

## Алдааны мэдээлэл

TimeoutError: locator.click: Timeout 10000ms exceeded.
waiting for locator('#loginBtn')

## AI-ийн хариулт

| Locator | Итгэлцэл | Үндэслэл |
|---|---|---|
| button.btn-primary | Өндөр | V2 товчны class-тай таарна |
| button[type="submit"] | Өндөр | Хоёр хувилбарт байна |
| getByRole('button', {name: 'Нэвтрэх'}) | Өндөр | Товчны role болон нэр өөрчлөгдөөгүй |

## Сонгосон шийдэл

AI-assisted healing туршилтад button.btn-primary
locator ашигласан.

Semantic туршилтад getByRole ашигласан.

Анхны ID locator тестийг устгаагүй.
Healed тестийг зөвхөн V2 дээр ажиллахаар тохируулсан.

Итгэлцлийн түвшин нь AI-ийн DOM-д үндэслэсэн
чанарын үнэлгээ бөгөөд статистик магадлал биш.

## AI-д өгсөн V2 HTML


```html
<!DOCTYPE html>
<html lang="mn">
<head><meta charset="utf-8"><title>Нэвтрэх — v2 (шинэчилсэн дизайн)</title></head>
<body>
  <header><h1>Тавтай морил</h1></header>
  <main>
    <form class="auth-form">
      <div class="field"><input name="user_email" type="email" placeholder="И-мэйл хаяг"></div>
      <div class="field"><input name="user_password" type="password" placeholder="Нууц үг"></div>
      <button class="btn btn-primary" type="submit">Нэвтрэх</button>
    </form>
  </main>
</body>
</html>

```

## AI-ийн санал болгосон тестийн код

```typescript
import { test, expect } from '@playwright/test';
import { pathToFileURL } from 'url';
import path from 'path';

// demo файлыг file:// URL болгоно (зам дахь зай, кирилл үсгийг зөв кодлоно)
const pageUrl = (name: string) => pathToFileURL(path.resolve(__dirname, '..', name)).href;

// Аль хуудсыг шалгахаа орчны хувьсагчаар сольно:
//   DEMO=demo-v2.html npx playwright test
const DEMO = process.env.DEMO ?? 'demo-v1.html';

test(`id локатор — ${DEMO}`, async ({ page }) => {
  await page.goto(pageUrl(DEMO));
  await page.locator('#loginBtn').click();
});

// TODO Ажил 3: AI-ийн санал болгосон (self-healing) локатортой тест
// TODO Ажил 3: getByRole('button', { name: 'Нэвтрэх' }) семантик локатортой тест

test(`AI self-healing локатор — ${DEMO}`, async ({ page }) => {
  test.skip(DEMO !== 'demo-v2.html', 'V2 DOM-д зориулсан locator');

  await page.goto(pageUrl(DEMO));

  const button = page.locator('button.btn-primary');

  await expect(button).toHaveCount(1);
  await expect(button).toBeVisible();
  await button.click();
});

test(`семантик локатор — ${DEMO}`, async ({ page }) => {
  await page.goto(pageUrl(DEMO));

  const button = page.getByRole('button', { name: 'Нэвтрэх' });

  await expect(button).toHaveCount(1);
  await expect(button).toBeVisible();
  await button.click();
});

```
