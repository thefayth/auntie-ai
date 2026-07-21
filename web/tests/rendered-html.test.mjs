import assert from "node:assert/strict";
import test from "node:test";

async function render() {
  const workerUrl = new URL("../dist/server/index.js", import.meta.url);
  workerUrl.searchParams.set("test", `${process.pid}-${Date.now()}`);
  const { default: worker } = await import(workerUrl.href);
  return worker.fetch(new Request("http://localhost/", { headers: { accept: "text/html" } }), {
    ASSETS: { fetch: async () => new Response("Not found", { status: 404 }) },
  }, { waitUntil() {}, passThroughOnException() {} });
}

test("renders the complete Auntie AI brand office", async () => {
  const response = await render();
  assert.equal(response.status, 200);
  const html = await response.text();
  assert.match(html, /Auntie AI \| Context-built brand office/);
  assert.match(html, /What are we branding\?/);
  assert.match(html, /Brand it, Auntie AI/);
  assert.match(html, /Mai&#x27;s Watermelon Juice/);
  assert.match(html, /Context-built identity/);
  assert.doesNotMatch(html, /Your site is taking shape|react-loading-skeleton|_sites-preview/);
});

test("exposes the office, asset, proof, and export controls", async () => {
  const response = await render();
  const html = await response.text();
  for (const label of ["Studio", "Brand", "Office", "Assets", "Proof", "Download JSON kit", "Download Markdown brief"]) {
    assert.match(html, new RegExp(label));
  }
  assert.match(html, /Runs in this browser/);
  assert.match(html, /github.com\/thefayth\/auntie-ai/);
});
