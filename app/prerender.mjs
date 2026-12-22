import { readFileSync, writeFileSync, readdirSync, unlinkSync } from "node:fs";
import { render } from "./dist-ssr/entry-server.js";

const file = "dist/index.html";
let html = readFileSync(file, "utf8");
const app = render();
if (!html.includes('<div id="root"></div>')) throw new Error("root placeholder missing");
html = html.replace('<div id="root"></div>', `<div id="root">${app}</div>`);

// inline the stylesheet: one less render-blocking round trip
const cssFile = readdirSync("dist/assets").find((f) => f.endsWith(".css"));
if (cssFile) {
  const css = readFileSync(`dist/assets/${cssFile}`, "utf8");
  const link = new RegExp(`<link rel="stylesheet"[^>]*href="/assets/${cssFile}"[^>]*>`);
  if (!link.test(html)) throw new Error("stylesheet link not found");
  html = html.replace(link, `<style>${css}</style>`);
  unlinkSync(`dist/assets/${cssFile}`);
}
writeFileSync(file, html);
console.log("prerendered", app.length, "chars of markup; css inlined:", Boolean(cssFile));
