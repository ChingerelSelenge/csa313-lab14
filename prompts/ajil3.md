# Ажил 3 — Playwright locator туршилт

**AI:** ChatGPT  
**Model:** GPT-6  
**Огноо:** 2026-12-19

## Prompt

Доорх demo-v1.html болон demo-v2.html HTML файлуудыг харьцуулж, demo-v1 дээр ашигласан `#loginBtn` locator нь demo-v2 дээр ажиллахгүй болсон шалтгааныг тайлбарла.

Хоёр хувилбарт ажиллах боломжтой орлуулах CSS locator санал болго. Мөн Playwright-ийн semantic locator ашиглан товчийг олох жишээ үзүүл.

## AI-ийн хариулт

- AI-ийн санал болгосон CSS locator: `button[type="submit"]`
- Semantic locator: `page.getByRole('button', { name: 'Нэвтрэх' })`

Эдгээр locator нь demo-v1 болон demo-v2 хувилбаруудад хоёуланд нь ажилласан.

## Хүний хийсэн туршилт

Playwright ашиглан ID locator, AI-ийн санал болгосон CSS locator болон semantic locator-ийг хоёр HTML хувилбар дээр туршсан. Бүх туршилтын гаралтыг `results/` хавтсанд хадгалсан.
