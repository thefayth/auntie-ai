import assert from "node:assert/strict";
import { readFile, stat } from "node:fs/promises";
import test from "node:test";

const root = new URL("../", import.meta.url);

test("public studio exposes the complete product surface", async () => {
  const [html, script, css] = await Promise.all([
    readFile(new URL("site/index.html", root), "utf8"),
    readFile(new URL("site/main.js", root), "utf8"),
    readFile(new URL("site/styles.css", root), "utf8"),
  ]);

  for (const text of ["What are we branding?", "Brand it, Auntie AI", "Download JSON kit", "Download Markdown brief", "Runs in this browser"]) {
    assert.match(html, new RegExp(text.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")));
  }
  for (const text of ["Mai's Watermelon Juice", "Civic Memory Archive", "SignalForge", "brand/3d/device-detail.glb", "Taste reviewer"]) {
    assert.match(script, new RegExp(text.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")));
  }
  assert.match(css, /@media \(max-width: 760px\)/);
  assert.doesNotMatch(html, /Public page draft|launch held|Your site is taking shape/);
});

test("social card and real skill fixture are present", async () => {
  const [og, ogBytes, manifestText] = await Promise.all([
    stat(new URL("site/public/og.png", root)),
    readFile(new URL("site/public/og.png", root)),
    readFile(new URL("tests/fixtures/civic-memory/docs/brand/auntie-ai/manifest.json", root), "utf8"),
  ]);
  const manifest = JSON.parse(manifestText);
  assert.ok(og.size > 50_000);
  assert.equal(ogBytes.readUInt32BE(16), 1200);
  assert.equal(ogBytes.readUInt32BE(20), 630);
  assert.equal(manifest.brand.name, "Civic Memory Archive");
  assert.equal(manifest.context.brand_inference.source, "html title");
  assert.equal(manifest.context.brand_inference.confidence, 0.98);
  assert.equal(manifest.implementation_applied.mode, "safe-baseline");
});
