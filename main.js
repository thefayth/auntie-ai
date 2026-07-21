const fixtures = [
  {
    title: "Mai's Watermelon Juice",
    audience: "Families, neighborhood food lovers, and gift buyers who care about flavor and where ingredients come from",
    constraints: "Direct commerce, mobile-first ordering, Black-owned family business, no generic wellness imagery",
    content: "Fresh watermelon juice made in small batches. Shop bottles and seasonal flavors. Meet Mai, discover the growers, find a market pop-up, and serve something bright at the cookout. Product pages need ingredient detail, refrigeration guidance, subscriptions, and a clear order flow.",
  },
  {
    title: "Civic Memory Archive",
    audience: "Residents, students, journalists, and families searching for trustworthy local history",
    constraints: "Source-first, accessible, multilingual-ready, community governed, no institutional stock photography",
    content: "A public archive of oral histories, photographs, neighborhood maps, city records, and family collections. Explore by person, place, and year. Every record carries provenance, rights, transcript status, and a path to contribute corrections or a new story.",
  },
  {
    title: "SignalForge",
    audience: "Developers and small infrastructure teams evaluating an open-source workflow automation SDK",
    constraints: "Show real output, dark mode is useful but cannot obscure legibility, installation must take under five minutes",
    content: "An open-source developer tool that turns repository events into auditable workflows. Install the SDK, connect GitHub, inspect every run, replay failures, and deploy to Cloudflare. The site needs API examples, architecture, terminal demos, docs, benchmarks, and a public repository.",
  },
];

const directions = [
  {
    category: "Food, culture & direct commerce",
    keywords: ["juice", "food", "flavor", "shop", "order", "fruit", "kitchen", "bottle", "market"],
    personality: ["sunlit", "generous", "sensory", "neighborly"],
    designDNA: "Produce-market color, hand-painted abundance, and crisp retail utility.",
    artDirection: "Editorial food photography with deep skin-tone accuracy, wet fruit texture, painted type accents, and a documentary sense of place.",
    voice: "Warm, specific, appetite-forward. Speak like a beloved local expert, never a generic lifestyle label.",
    palette: [
      ["Watermelon", "#E84A5F", "signature"], ["Rind", "#1F6A4A", "structure"], ["Sun", "#F3B93F", "accent"], ["Pulp", "#FFF4E8", "canvas"], ["Seed", "#191716", "ink"],
    ],
    type: ["Fraunces / Georgia", "DM Sans / Arial", "IBM Plex Mono / monospace"],
    motion: "Quick peel reveals, a slow pour loop, and tactile label snaps.",
    hero: "An overhead harvest table with the product centered, hands entering the frame, and one strong purchase action.",
    extraAssets: [
      ["brand/product/bottle-system/", "WebP + PNG alpha", "Product photographer", "Consistent pack shots across flavors and sizes"],
      ["brand/editorial/harvest-story/", "AVIF + WebP", "Photo editor", "Grower, kitchen, ingredient, and serving narrative"],
      ["brand/patterns/fruit-label-kit.svg", "SVG", "Illustrator", "Ownable packaging and section rhythm"],
    ],
  },
  {
    category: "Public memory & editorial institution",
    keywords: ["archive", "history", "civic", "museum", "library", "public", "community", "record", "oral", "nonprofit"],
    personality: ["credible", "human", "layered", "open"],
    designDNA: "Archival rigor softened by living testimony, annotated margins, and civic wayfinding.",
    artDirection: "Large documentary portraits, uncropped primary sources, pencil annotations, and high-contrast editorial sequencing.",
    voice: "Plainspoken, sourced, and humane. Name people and dates; distinguish record from interpretation.",
    palette: [
      ["Record blue", "#214E8A", "signature"], ["Copper", "#B85C38", "structure"], ["Highlighter", "#D7E94E", "accent"], ["Paper", "#F4F0E8", "canvas"], ["Carbon", "#17191C", "ink"],
    ],
    type: ["Newsreader / Georgia", "Source Sans 3 / Arial", "IBM Plex Mono / monospace"],
    motion: "Measured page turns, map-line traces, and source captions that resolve before imagery moves.",
    hero: "A full-width testimony portrait paired with a precise date, place, and one invitation to enter the archive.",
    extraAssets: [
      ["brand/archive/source-frame-system.svg", "SVG", "Editorial designer", "Present records without obscuring provenance"],
      ["brand/editorial/testimony-portraits/", "AVIF + WebP", "Photo editor", "People remain the first signal"],
      ["brand/data/map-and-timeline-kit/", "SVG + JSON", "Information designer", "Place and chronology become explorable"],
    ],
  },
  {
    category: "Developer product & technical platform",
    keywords: ["api", "developer", "code", "sdk", "open-source", "open source", "deploy", "repository", "workflow", "automation", "terminal"],
    personality: ["capable", "fast", "legible", "inventive"],
    designDNA: "Tool-first density, luminous system signals, and diagrams that expose how the product works.",
    artDirection: "Real interface captures, precise system diagrams, macro hardware textures, and controlled light rather than abstract AI imagery.",
    voice: "Direct and technically literate. Lead with what runs, what it produces, and where the evidence lives.",
    palette: [
      ["Signal", "#C7F24B", "signature"], ["Electric", "#42C8C2", "structure"], ["Panel", "#252A2E", "accent"], ["Console", "#111315", "canvas"], ["Phosphor", "#F5F7ED", "ink"],
    ],
    type: ["Space Grotesk / Arial", "Inter / Arial", "JetBrains Mono / monospace"],
    motion: "Short state transitions, diagram pulses, and a cursor-led build sequence.",
    hero: "A working product surface shown full-bleed with live output, no decorative laptop mockup and no empty gradient.",
    extraAssets: [
      ["brand/product/ui-captures/", "AVIF + WebP", "Product designer", "Show the actual tool and output"],
      ["brand/diagrams/system-flow.svg", "SVG", "Technical illustrator", "Explain architecture without vague AI symbolism"],
      ["brand/demos/terminal-run.mp4", "MP4 + WebM", "Motion director", "Prove the setup-to-output path"],
      ["brand/3d/device-detail.glb", "GLB + poster", "3D artist", "Use only when real hardware or spatial data benefits from inspection"],
    ],
  },
  {
    category: "Independent cultural studio",
    keywords: [],
    personality: ["distinctive", "clear", "cultivated", "alive"],
    designDNA: "Editorial hierarchy, owned imagery, and a flexible identity built from the subject rather than a trend.",
    artDirection: "One unmistakable visual thesis carried through photography, illustration, typography, and motion with disciplined variation.",
    voice: "Confident, concrete, and recognizably human. Prefer vivid nouns and evidence over claims about innovation.",
    palette: [
      ["Persimmon", "#D95D39", "signature"], ["Verdigris", "#2A7268", "structure"], ["Orchid", "#9A6BB5", "accent"], ["Studio white", "#F6F1E8", "canvas"], ["Ink", "#1B1918", "ink"],
    ],
    type: ["Cormorant Garamond / Georgia", "Manrope / Arial", "IBM Plex Mono / monospace"],
    motion: "Editorial cuts, restrained parallax, and one signature transition.",
    hero: "The strongest owned artifact fills the frame while the title names the actual subject, product, or offer.",
    extraAssets: [
      ["brand/illustration/editorial-suite/", "SVG + WebP", "Illustrator", "A coherent hero, section, empty-state, and social family"],
      ["brand/photography/commission-brief.md", "Markdown", "Photo editor", "Subject, casting, lighting, crop, and rights direction"],
    ],
  },
];

const sharedAssets = [
  ["public/favicon.ico", "ICO 16/32/48", "Identity designer", "Browser and bookmark identity"],
  ["public/favicon.svg", "SVG", "Identity designer", "Crisp modern browser mark"],
  ["public/icon-192.png", "PNG", "Identity designer", "PWA and Android surface"],
  ["public/icon-512.png", "PNG", "Identity designer", "Install and high-density app surface"],
  ["public/apple-touch-icon.png", "PNG 180", "Identity designer", "iOS home-screen identity"],
  ["public/og.png", "PNG 1200x630", "Editorial designer", "Social sharing and link previews"],
  ["brand/tokens.css", "CSS", "UI systems designer", "Implementation-ready color, type, spacing, and motion"],
  ["brand/brand-kit.json", "JSON", "Brand strategist", "Portable source of truth"],
  ["brand/logo-lockups/", "SVG + PNG", "Identity designer", "Horizontal, stacked, mark-only, light and dark"],
  ["brand/hero/hero-desktop.webp", "WebP 2400", "Art director", "Primary desktop composition"],
  ["brand/hero/hero-mobile.webp", "WebP 1200", "Art director", "Intentional mobile composition, not a center crop"],
  ["brand/social/social-set/", "PNG + source", "Editorial designer", "Launch, story, quote, and announcement formats"],
  ["brand/motion/signature-loop.mp4", "MP4 + WebM", "Motion director", "Signature motion with reduced-motion fallback"],
  ["brand/accessibility/alt-text-ledger.md", "Markdown", "UX editor", "Reviewable descriptions and usage limits"],
];

const runLabels = ["Context", "Strategy", "Creative", "Images", "Voice", "UI", "Motion", "Taste", "Ship"];
let currentFixture = 0;
let currentTab = "studio";
let currentKit;
let runCount = 1;

const $ = (selector) => document.querySelector(selector);
const $$ = (selector) => [...document.querySelectorAll(selector)];
const escapeHTML = (value) => String(value).replace(/[&<>'"]/g, (char) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", "'": "&#39;", '"': "&quot;" })[char]);
const icon = (name, size = 16) => `<i data-lucide="${name}" style="width:${size}px;height:${size}px"></i>`;

function refreshIcons() {
  if (window.lucide) window.lucide.createIcons({ attrs: { "stroke-width": 1.8 } });
}

function readBrief() {
  return { title: $("#project-title").value.trim(), content: $("#project-content").value.trim(), audience: $("#project-audience").value.trim(), constraints: $("#project-constraints").value.trim() };
}

function analyze(brief) {
  const text = `${brief.title} ${brief.content} ${brief.audience} ${brief.constraints}`.toLowerCase();
  const scored = directions.slice(0, 3).map((direction) => ({ direction, score: direction.keywords.reduce((sum, word) => sum + (text.includes(word) ? 2 : 0), 0) })).sort((a, b) => b.score - a.score);
  const match = scored[0].score ? scored[0] : { direction: directions[3], score: 0 };
  const direction = match.direction;
  const name = (brief.title || brief.content.split(/[.\n|]/)[0] || "Untitled project").slice(0, 54);
  const evidence = direction.keywords.filter((word) => text.includes(word)).slice(0, 5);
  const passes = [
    ["Context researcher", "Frame", `Classified the work as ${direction.category.toLowerCase()} from repeated content signals.`, "accepted"],
    ["Brand strategist", "Position", `Made ${direction.personality.join(", ")} the strategic personality, with audience trust ahead of trend.`, "accepted"],
    ["Creative director", "Visual thesis", direction.designDNA, "accepted"],
    ["Illustration & image director", "Image language", direction.artDirection, "accepted"],
    ["UX editor", "Voice", direction.voice, "accepted"],
    ["UI systems designer", "System", `Converted the thesis into ${direction.type[0]}, five functional colors, and reusable behavior.`, "accepted"],
    ["Motion & spatial director", "Time and depth", direction.motion, "accepted"],
    ["Taste reviewer", "Pass two", "Removed generic AI gloss, protected subject legibility, and required real evidence or owned art in every primary media slot.", "revised"],
    ["Implementation engineer", "Ship", "Mapped launch assets to code paths, responsive variants, formats, alt text, performance budgets, and verification receipts.", "accepted"],
  ];
  const assets = [...sharedAssets, ...direction.extraAssets].map((asset, index) => ({ path: asset[0], format: asset[1], owner: asset[2], reason: asset[3], priority: index < 11 || ["favicon", "tokens", "brand-kit", "ui-captures", "source-frame", "bottle-system"].some((key) => asset[0].includes(key)) ? "launch" : index % 4 === 0 ? "optional" : "next" }));
  return {
    name, category: direction.category, audience: brief.audience || "People who need to understand, trust, and remember the work",
    purpose: `Make ${name} immediately understandable, visually ownable, and ready to implement across the whole site.`,
    confidence: Math.min(96, 72 + match.score * 3 + (brief.audience ? 4 : 0)),
    evidence: evidence.length ? evidence : ["title language", "content hierarchy", "stated audience"],
    personality: direction.personality, designDNA: direction.designDNA, artDirection: direction.artDirection,
    voice: direction.voice, palette: direction.palette, type: direction.type, motion: direction.motion, hero: direction.hero,
    passes, assets,
    taste: [
      "The subject must be the first visual signal; Auntie AI is production infrastructure, never the client-facing brand.",
      "Use one ownable visual thesis across media, then vary composition and pacing so pages do not become templates.",
      "Final hero media must show the actual product, person, place, record, or state at inspection quality.",
      "Every generated asset gets a rights note, prompt/source receipt, alt text, responsive crop, and fallback.",
    ],
    implementation: [
      "Write semantic design tokens and map them to the existing component system.",
      "Produce launch-priority identity, favicon, app icon, open-graph, hero, and page-section media.",
      "Wire responsive sources, dimensions, lazy loading, motion preferences, and meaningful alt text.",
      "Run visual QA at mobile and desktop sizes; revise once through the taste office before release.",
      "Store the accepted kit, prompts, decisions, sources, and checks as a portable project ledger.",
    ],
    generatedAt: new Date().toISOString(),
  };
}

function brandBoard(kit) {
  const colors = kit.palette.map((color) => `<div style="background:${color[1]};color:${color[2] === "canvas" ? kit.palette[4][1] : ""}"><span>${escapeHTML(color[0])}</span><code>${color[1]}</code></div>`).join("");
  return `<section class="brand-board" style="--brand-signature:${kit.palette[0][1]};--brand-structure:${kit.palette[1][1]};--brand-accent:${kit.palette[2][1]};--brand-canvas:${kit.palette[3][1]};--brand-ink:${kit.palette[4][1]}">
    <div class="brand-board__main"><div class="brand-board__kicker">Context-built identity / ${escapeHTML(kit.category)}</div><h2>${escapeHTML(kit.name)}</h2><p>${escapeHTML(kit.designDNA)}</p><div class="persona-row">${kit.personality.map((trait) => `<span>${escapeHTML(trait)}</span>`).join("")}</div></div>
    <div class="brand-board__signal" aria-hidden="true"><span class="signal-orbit signal-orbit--one"></span><span class="signal-orbit signal-orbit--two"></span><span class="signal-core">${escapeHTML(kit.name.slice(0, 1).toUpperCase())}</span></div>
    <div class="palette-strip">${colors}</div></section>`;
}

function renderStudio(kit) {
  return `${brandBoard(kit)}<div class="summary-grid">
    <article class="summary-panel summary-panel--wide"><p class="eyebrow">Art direction</p><h3>${escapeHTML(kit.artDirection)}</h3><div class="hero-note">${icon("arrow-right", 18)}<p>${escapeHTML(kit.hero)}</p></div></article>
    <article class="summary-panel"><p class="eyebrow">Type system</p><dl class="type-list"><div><dt>Display</dt><dd>${escapeHTML(kit.type[0])}</dd></div><div><dt>Body</dt><dd>${escapeHTML(kit.type[1])}</dd></div><div><dt>Utility</dt><dd>${escapeHTML(kit.type[2])}</dd></div></dl></article>
    <article class="summary-panel"><p class="eyebrow">Motion language</p><p class="large-copy">${escapeHTML(kit.motion)}</p></article></div>`;
}

function renderBrand(kit) {
  return `<header class="view-header"><div><p class="eyebrow">Strategic source of truth</p><h2>${escapeHTML(kit.name)}</h2></div><span class="confidence">${icon("circle-dot")} ${kit.confidence}% context confidence</span></header>
    <div class="strategy-band"><div><span>Purpose</span><p>${escapeHTML(kit.purpose)}</p></div><div><span>Audience</span><p>${escapeHTML(kit.audience)}</p></div><div><span>Voice</span><p>${escapeHTML(kit.voice)}</p></div></div>
    <section class="evidence-section"><p class="eyebrow">Why the office chose this</p><div class="evidence-row">${kit.evidence.map((item) => `<span>${icon("check", 15)} ${escapeHTML(item)}</span>`).join("")}</div></section>
    <section class="taste-section"><div class="section-heading"><div><p class="eyebrow">Taste constitution</p><h3>Guardrails before generation</h3></div><span>Pass 2 accepted</span></div>${kit.taste.map((note, index) => `<div class="taste-row"><strong>0${index + 1}</strong><p>${escapeHTML(note)}</p></div>`).join("")}</section>`;
}

function renderOffice(kit) {
  return `<header class="view-header"><div><p class="eyebrow">Shared contribution board</p><h2>Nine workers. One accepted direction.</h2></div><span class="confidence">${icon("users-round")} all passes visible</span></header>
    <div class="office-flow">${kit.passes.map((pass, index) => `<article class="office-pass ${pass[3] === "revised" ? "office-pass--revision" : ""}"><div class="pass-index">${String(index + 1).padStart(2, "0")}</div><div class="pass-body"><span>${escapeHTML(pass[1])}</span><h3>${escapeHTML(pass[0])}</h3><p>${escapeHTML(pass[2])}</p></div><div class="pass-status">${icon(pass[3] === "revised" ? "rotate-ccw" : "check", 15)}${pass[3]}</div>${index < kit.passes.length - 1 ? icon("chevron-right", 19).replace("<i ", '<i class="pass-arrow" ') : ""}</article>`).join("")}</div>`;
}

function renderAssets(kit) {
  const launch = kit.assets.filter((asset) => asset.priority === "launch").length;
  return `<header class="view-header"><div><p class="eyebrow">Adaptive asset tree</p><h2>${kit.assets.length} files and systems this site needs</h2></div><div class="metric-pair"><div class="metric"><span>Launch</span><strong>${launch}</strong></div><div class="metric"><span>Later</span><strong>${kit.assets.length - launch}</strong></div></div></header>
    <div class="asset-table" role="table"><div class="asset-table__head" role="row"><span>Path</span><span>Format</span><span>Owner</span><span>Why</span><span>Stage</span></div>${kit.assets.map((asset) => `<div class="asset-row" role="row"><code>${escapeHTML(asset.path)}</code><span>${escapeHTML(asset.format)}</span><span>${escapeHTML(asset.owner)}</span><p>${escapeHTML(asset.reason)}</p><b data-priority="${asset.priority}">${asset.priority}</b></div>`).join("")}</div>`;
}

function renderProof(kit) {
  const command = 'python "$env:USERPROFILE\\.codex\\skills\\auntie-ai\\scripts\\auntie_brand.py" --root . --implement';
  return `<header class="view-header"><div><p class="eyebrow">From sandbox to repository</p><h2>The demo and the Codex skill share one method.</h2></div></header>
    <div class="proof-grid"><section class="proof-panel proof-panel--dark"><div class="proof-title">${icon("code-2", 19)}<span>Installable Codex skill</span></div><code class="command">${escapeHTML(command)}</code><button class="icon-text-button button-light" id="copy-command" type="button">${icon("clipboard", 17)}Copy command</button></section><section class="proof-panel"><div class="proof-title">${icon("eye", 19)}<span>Browser sandbox</span></div><p>Deterministic, account-free, and local to this page. Content is not uploaded or stored. Inspect the reasoning before running the full skill.</p></section></div>
    <section class="implementation-list"><p class="eyebrow">Implementation packet</p>${kit.implementation.map((step, index) => `<div><span>${index + 1}</span><p>${escapeHTML(step)}</p></div>`).join("")}</section>
    <div class="test-cases"><p class="eyebrow">Built-in contrast test</p><p>The three fixtures produce different categories, palettes, art direction, hero concepts, and asset requirements. That difference is the test: context directs the system.</p></div>`;
}

function render() {
  const renderers = { studio: renderStudio, brand: renderBrand, office: renderOffice, assets: renderAssets, proof: renderProof };
  $("#output-content").innerHTML = renderers[currentTab](currentKit);
  refreshIcons();
  const copy = $("#copy-command");
  if (copy) copy.addEventListener("click", async () => {
    await navigator.clipboard.writeText('python "$env:USERPROFILE\\.codex\\skills\\auntie-ai\\scripts\\auntie_brand.py" --root . --implement');
    copy.innerHTML = `${icon("check", 17)}Copied`;
    refreshIcons();
  });
}

function loadFixture(index) {
  currentFixture = index;
  const fixture = fixtures[index];
  $("#project-title").value = fixture.title;
  $("#project-content").value = fixture.content;
  $("#project-audience").value = fixture.audience;
  $("#project-constraints").value = fixture.constraints;
  $$('[data-fixture]').forEach((button) => button.classList.toggle("active", Number(button.dataset.fixture) === index));
  currentKit = analyze(fixture);
  currentTab = "studio";
  $$('[data-tab]').forEach((button) => button.classList.toggle("active", button.dataset.tab === currentTab));
  render();
}

function fileStem() {
  return currentKit.name.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "") || "brand-kit";
}

function download(name, content, type) {
  const url = URL.createObjectURL(new Blob([content], { type }));
  const anchor = document.createElement("a"); anchor.href = url; anchor.download = name; anchor.click(); URL.revokeObjectURL(url);
}

function markdown(kit) {
  return `# ${kit.name} brand kit\n\n## Context\n\n- Category: ${kit.category}\n- Audience: ${kit.audience}\n- Confidence: ${kit.confidence}%\n- Evidence: ${kit.evidence.join(", ")}\n\n## Direction\n\n${kit.designDNA}\n\n**Art direction:** ${kit.artDirection}\n\n**Voice:** ${kit.voice}\n\n**Hero:** ${kit.hero}\n\n## Palette\n\n${kit.palette.map((color) => `- ${color[0]}: ${color[1]} (${color[2]})`).join("\n")}\n\n## Office passes\n\n${kit.passes.map((pass) => `- **${pass[0]}:** ${pass[2]} [${pass[3]}]`).join("\n")}\n\n## Asset tree\n\n${kit.assets.map((asset) => `- [${asset.priority}] \`${asset.path}\` - ${asset.reason}`).join("\n")}\n\n## Implementation\n\n${kit.implementation.map((step, index) => `${index + 1}. ${step}`).join("\n")}\n`;
}

$$('[data-fixture]').forEach((button) => button.addEventListener("click", () => loadFixture(Number(button.dataset.fixture))));
$$('[data-tab]').forEach((button) => button.addEventListener("click", () => {
  currentTab = button.dataset.tab;
  $$('[data-tab]').forEach((item) => item.classList.toggle("active", item === button));
  render();
}));

$("#run-office").addEventListener("click", () => {
  const brief = readBrief();
  if (brief.content.length < 20) return;
  const button = $("#run-office");
  const bars = $$(".run-track span");
  let pass = 0;
  button.disabled = true;
  button.innerHTML = `${icon("rotate-ccw", 19)}<span>Office pass: ${runLabels[0]}</span>`;
  refreshIcons();
  bars.forEach((bar) => bar.className = "");
  bars[0].className = "active";
  const timer = setInterval(() => {
    bars[pass].className = "done";
    pass += 1;
    if (pass >= runLabels.length) {
      clearInterval(timer);
      currentKit = analyze(brief);
      currentTab = "studio";
      runCount += 1;
      $("#run-number").textContent = `RUN ${String(runCount).padStart(2, "0")}`;
      button.disabled = false;
      button.innerHTML = `${icon("sparkles", 19)}<span>Brand it, Auntie AI</span>${icon("arrow-right", 18)}`;
      $$('[data-tab]').forEach((item) => item.classList.toggle("active", item.dataset.tab === currentTab));
      render(); refreshIcons();
      return;
    }
    bars[pass].className = "active";
    button.innerHTML = `${icon("rotate-ccw", 19)}<span>Office pass: ${runLabels[pass]}</span>`;
    refreshIcons();
  }, 140);
});

$("#download-json").addEventListener("click", () => download(`${fileStem()}.brand-kit.json`, JSON.stringify(currentKit, null, 2), "application/json"));
$("#download-markdown").addEventListener("click", () => download(`${fileStem()}.brand-kit.md`, markdown(currentKit), "text/markdown"));

loadFixture(0);
refreshIcons();
