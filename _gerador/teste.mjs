import puppeteer from "puppeteer-core";
import { execSync } from "child_process";
const exe = execSync("find chrome-headless-shell -name chrome-headless-shell -type f | head -1").toString().trim();
const browser = await puppeteer.launch({executablePath: exe, args:["--no-sandbox"]});
let fails = 0;
for (const slug of ["sistema-011-event-management-platform","sistema-013-task-management-system","sistema-017-content-management-system"]) {
  const page = await browser.newPage();
  const errors = [];
  page.on("pageerror", e => errors.push(String(e)));
  page.on("dialog", async d => { await d.accept(); });
  await page.goto("file://" + process.cwd() + "/../sistemas-reconstruidos/" + slug + "/index.html");
  const rows0 = await page.$$eval("#mainRows tr", trs => trs.length);
  // navega para o 2o item do menu
  await page.$$eval(".nav-btn", bs => bs[1].click());
  const modOn = await page.$eval("#view-module", el => el.classList.contains("on"));
  // cadastra
  await page.evaluate(() => openModal());
  await page.type("#f0", "Teste Leandro");
  await page.$eval("#addForm", f => f.requestSubmit());
  const has = await page.$eval("#moduleRows", el => el.textContent.includes("Teste Leandro"));
  // busca
  await page.type("#globalSearch", "Teste Leandro");
  const rowsQ = await page.$$eval("#moduleRows tr", trs => trs.length);
  await page.$eval("#globalSearch", el => { el.value=""; el.dispatchEvent(new Event("input")); });
  const ok = rows0 > 0 && modOn && has && rowsQ === 1 && errors.length === 0;
  if (!ok) fails++;
  console.log(slug, JSON.stringify({rows0, modOn, has, rowsQ, errors, ok}));
  await page.close();
}
await browser.close();
process.exit(fails ? 1 : 0);
