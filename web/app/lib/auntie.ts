export type Brief = {
  title: string;
  content: string;
  audience?: string;
  constraints?: string;
};

export type PaletteColor = {
  name: string;
  value: string;
  role: string;
};

export type Asset = {
  path: string;
  format: string;
  priority: "launch" | "next" | "optional";
  owner: string;
  reason: string;
};

export type OfficePass = {
  role: string;
  decision: string;
  contribution: string;
  status: "accepted" | "revised";
};

export type BrandKit = {
  name: string;
  category: string;
  audience: string;
  purpose: string;
  confidence: number;
  evidence: string[];
  personality: string[];
  designDNA: string;
  artDirection: string;
  voice: string;
  palette: PaletteColor[];
  typography: { display: string; body: string; utility: string };
  visualMotif: string;
  motion: string;
  heroConcept: string;
  officePasses: OfficePass[];
  assets: Asset[];
  tasteNotes: string[];
  implementation: string[];
  generatedAt: string;
};

type Direction = Omit<
  BrandKit,
  | "name"
  | "audience"
  | "purpose"
  | "confidence"
  | "evidence"
  | "officePasses"
  | "assets"
  | "tasteNotes"
  | "implementation"
  | "generatedAt"
> & {
  keywords: string[];
};

const directions: Direction[] = [
  {
    category: "Food, culture & direct commerce",
    keywords: ["juice", "food", "flavor", "shop", "order", "recipe", "fruit", "kitchen", "bottle", "market"],
    personality: ["sunlit", "generous", "sensory", "neighborly"],
    designDNA: "Produce-market color, hand-painted abundance, and crisp retail utility.",
    artDirection: "Editorial food photography with deep skin-tone accuracy, wet fruit texture, painted type accents, and a documentary sense of place.",
    voice: "Warm, specific, appetite-forward. Speak like a beloved local expert, never a generic lifestyle label.",
    palette: [
      { name: "Watermelon", value: "#E84A5F", role: "signature" },
      { name: "Rind", value: "#1F6A4A", role: "structure" },
      { name: "Sun", value: "#F3B93F", role: "accent" },
      { name: "Pulp", value: "#FFF4E8", role: "canvas" },
      { name: "Seed", value: "#191716", role: "ink" },
    ],
    typography: { display: "Fraunces / Georgia", body: "DM Sans / Arial", utility: "IBM Plex Mono / monospace" },
    visualMotif: "Offset fruit slices and label-stamp frames",
    motion: "Quick peel reveals, a slow pour loop, and tactile label snaps",
    heroConcept: "An overhead harvest table with the product centered, hands entering the frame, and one strong purchase action.",
  },
  {
    category: "Public memory & editorial institution",
    keywords: ["archive", "history", "civic", "museum", "library", "public", "community", "record", "oral", "nonprofit"],
    personality: ["credible", "human", "layered", "open"],
    designDNA: "Archival rigor softened by living testimony, annotated margins, and civic wayfinding.",
    artDirection: "Large documentary portraits, uncropped primary sources, pencil annotations, and high-contrast editorial sequencing.",
    voice: "Plainspoken, sourced, and humane. Name people and dates; distinguish record from interpretation.",
    palette: [
      { name: "Record blue", value: "#214E8A", role: "signature" },
      { name: "Copper", value: "#B85C38", role: "accent" },
      { name: "Paper", value: "#F4F0E8", role: "canvas" },
      { name: "Highlighter", value: "#D7E94E", role: "signal" },
      { name: "Carbon", value: "#17191C", role: "ink" },
    ],
    typography: { display: "Newsreader / Georgia", body: "Source Sans 3 / Arial", utility: "IBM Plex Mono / monospace" },
    visualMotif: "Catalog labels, date rules, and overlapping source windows",
    motion: "Measured page turns, map-line traces, and source captions that resolve before imagery moves",
    heroConcept: "A full-width testimony portrait paired with a precise date, place, and one invitation to enter the archive.",
  },
  {
    category: "Developer product & technical platform",
    keywords: ["api", "developer", "code", "sdk", "open source", "deploy", "repository", "workflow", "automation", "terminal"],
    personality: ["capable", "fast", "legible", "inventive"],
    designDNA: "Tool-first density, luminous system signals, and diagrams that expose how the product works.",
    artDirection: "Real interface captures, precise system diagrams, macro hardware textures, and controlled light rather than abstract AI imagery.",
    voice: "Direct and technically literate. Lead with what runs, what it produces, and where the evidence lives.",
    palette: [
      { name: "Signal", value: "#C7F24B", role: "signature" },
      { name: "Electric", value: "#42C8C2", role: "accent" },
      { name: "Console", value: "#111315", role: "canvas" },
      { name: "Panel", value: "#252A2E", role: "surface" },
      { name: "Phosphor", value: "#F5F7ED", role: "ink" },
    ],
    typography: { display: "Space Grotesk / Arial", body: "Inter / Arial", utility: "JetBrains Mono / monospace" },
    visualMotif: "Connection rails, run-state lights, and evidence brackets",
    motion: "Short state transitions, diagram pulses, and a cursor-led build sequence",
    heroConcept: "A working product surface shown full-bleed with live output, no decorative laptop mockup and no empty gradient.",
  },
  {
    category: "Independent cultural studio",
    keywords: [],
    personality: ["distinctive", "clear", "cultivated", "alive"],
    designDNA: "Editorial hierarchy, owned imagery, and a flexible identity built from the subject rather than a trend.",
    artDirection: "One unmistakable visual thesis carried through photography, illustration, typography, and motion with disciplined variation.",
    voice: "Confident, concrete, and recognizably human. Prefer vivid nouns and evidence over claims about innovation.",
    palette: [
      { name: "Persimmon", value: "#D95D39", role: "signature" },
      { name: "Verdigris", value: "#2A7268", role: "structure" },
      { name: "Orchid", value: "#9A6BB5", role: "accent" },
      { name: "Studio white", value: "#F6F1E8", role: "canvas" },
      { name: "Ink", value: "#1B1918", role: "ink" },
    ],
    typography: { display: "Cormorant Garamond / Georgia", body: "Manrope / Arial", utility: "IBM Plex Mono / monospace" },
    visualMotif: "Crop marks, generous image fields, and one recurring hand-made gesture",
    motion: "Editorial cuts, restrained parallax, and one signature transition",
    heroConcept: "The strongest owned artifact fills the frame while the title names the actual subject, product, or offer.",
  },
];

function scoreDirection(text: string, direction: Direction) {
  return direction.keywords.reduce((score, keyword) => score + (text.includes(keyword) ? 2 : 0), 0);
}

function chooseDirection(text: string) {
  const scored = directions.slice(0, -1).map((direction) => ({ direction, score: scoreDirection(text, direction) }));
  scored.sort((a, b) => b.score - a.score);
  return scored[0].score > 0 ? scored[0] : { direction: directions[directions.length - 1], score: 0 };
}

function cleanName(title: string, content: string) {
  const candidate = title.trim() || content.split(/\n|\.|\|/)[0]?.trim() || "Untitled project";
  return candidate.replace(/\s+/g, " ").slice(0, 54);
}

function assetPlan(direction: Direction): Asset[] {
  const shared: Asset[] = [
    { path: "public/favicon.ico", format: "ICO 16/32/48", priority: "launch", owner: "Identity designer", reason: "Browser and bookmark identity" },
    { path: "public/favicon.svg", format: "SVG", priority: "launch", owner: "Identity designer", reason: "Crisp modern browser mark" },
    { path: "public/icon-192.png", format: "PNG", priority: "launch", owner: "Identity designer", reason: "PWA and Android surface" },
    { path: "public/icon-512.png", format: "PNG", priority: "launch", owner: "Identity designer", reason: "Install and high-density app surface" },
    { path: "public/apple-touch-icon.png", format: "PNG 180", priority: "launch", owner: "Identity designer", reason: "iOS home-screen identity" },
    { path: "public/og.png", format: "PNG 1200x630", priority: "launch", owner: "Editorial designer", reason: "Social sharing and link previews" },
    { path: "brand/tokens.css", format: "CSS", priority: "launch", owner: "UI systems designer", reason: "Implementation-ready color, type, spacing, motion" },
    { path: "brand/brand-kit.json", format: "JSON", priority: "launch", owner: "Brand strategist", reason: "Portable source of truth" },
    { path: "brand/logo-lockups/", format: "SVG + PNG", priority: "launch", owner: "Identity designer", reason: "Horizontal, stacked, mark-only, light and dark" },
    { path: "brand/hero/hero-desktop.webp", format: "WebP 2400", priority: "launch", owner: "Art director", reason: direction.heroConcept },
    { path: "brand/hero/hero-mobile.webp", format: "WebP 1200", priority: "launch", owner: "Art director", reason: "Intentional mobile composition, not a center crop" },
    { path: "brand/social/social-set/", format: "PNG + editable source", priority: "next", owner: "Editorial designer", reason: "Launch, story, quote, and announcement formats" },
    { path: "brand/motion/signature-loop.mp4", format: "MP4 + WebM", priority: "next", owner: "Motion director", reason: direction.motion },
    { path: "brand/accessibility/alt-text-ledger.md", format: "Markdown", priority: "launch", owner: "UX editor", reason: "Accessible, reviewable descriptions and usage limits" },
  ];

  if (direction.category.startsWith("Food")) {
    shared.push(
      { path: "brand/product/bottle-system/", format: "WebP + PNG alpha", priority: "launch", owner: "Product photographer", reason: "Consistent pack shots across flavors and sizes" },
      { path: "brand/editorial/harvest-story/", format: "AVIF + WebP", priority: "next", owner: "Photo editor", reason: "Grower, kitchen, ingredient, and serving narrative" },
      { path: "brand/patterns/fruit-label-kit.svg", format: "SVG", priority: "next", owner: "Illustrator", reason: "Ownable packaging and section rhythm" },
    );
  } else if (direction.category.startsWith("Public")) {
    shared.push(
      { path: "brand/archive/source-frame-system.svg", format: "SVG", priority: "launch", owner: "Editorial designer", reason: "Present records without obscuring provenance" },
      { path: "brand/editorial/testimony-portraits/", format: "AVIF + WebP", priority: "launch", owner: "Photo editor", reason: "People remain the first signal" },
      { path: "brand/data/map-and-timeline-kit/", format: "SVG + JSON", priority: "next", owner: "Information designer", reason: "Place and chronology become explorable" },
    );
  } else if (direction.category.startsWith("Developer")) {
    shared.push(
      { path: "brand/product/ui-captures/", format: "AVIF + WebP", priority: "launch", owner: "Product designer", reason: "Show the actual tool and output" },
      { path: "brand/diagrams/system-flow.svg", format: "SVG", priority: "launch", owner: "Technical illustrator", reason: "Explain architecture without vague AI symbolism" },
      { path: "brand/demos/terminal-run.mp4", format: "MP4 + WebM", priority: "next", owner: "Motion director", reason: "Prove the setup-to-output path" },
      { path: "brand/3d/device-detail.glb", format: "GLB + poster", priority: "optional", owner: "3D artist", reason: "Only when real hardware or spatial data benefits from inspection" },
    );
  } else {
    shared.push(
      { path: "brand/illustration/editorial-suite/", format: "SVG + WebP", priority: "next", owner: "Illustrator", reason: "A coherent hero, section, empty-state, and social family" },
      { path: "brand/photography/commission-brief.md", format: "Markdown", priority: "launch", owner: "Photo editor", reason: "Subject, casting, lighting, crop, and rights direction" },
      { path: "brand/3d/signature-object.glb", format: "GLB + poster", priority: "optional", owner: "3D artist", reason: "Use only when an ownable object advances the story" },
    );
  }
  return shared;
}

function officePasses(direction: Direction): OfficePass[] {
  return [
    { role: "Context researcher", decision: "Frame", contribution: `Classified the work as ${direction.category.toLowerCase()} from repeated content signals.`, status: "accepted" },
    { role: "Brand strategist", decision: "Position", contribution: `Made ${direction.personality.join(", ")} the strategic personality, with audience trust ahead of trend.`, status: "accepted" },
    { role: "Creative director", decision: "Visual thesis", contribution: direction.designDNA, status: "accepted" },
    { role: "Illustration & image director", decision: "Image language", contribution: direction.artDirection, status: "accepted" },
    { role: "UX editor", decision: "Voice", contribution: direction.voice, status: "accepted" },
    { role: "UI systems designer", decision: "System", contribution: `Converted the thesis into ${direction.typography.display}, five functional colors, and reusable component behavior.`, status: "accepted" },
    { role: "Motion & spatial director", decision: "Time and depth", contribution: direction.motion, status: "accepted" },
    { role: "Taste reviewer", decision: "Pass two", contribution: "Removed generic AI gloss, protected subject legibility, and required real evidence or owned art in every primary media slot.", status: "revised" },
    { role: "Implementation engineer", decision: "Ship", contribution: "Mapped launch assets to code paths, responsive variants, formats, alt text, performance budgets, and verification receipts.", status: "accepted" },
  ];
}

export function analyzeBrief(brief: Brief): BrandKit {
  const normalized = `${brief.title} ${brief.content} ${brief.audience ?? ""} ${brief.constraints ?? ""}`.toLowerCase();
  const { direction, score } = chooseDirection(normalized);
  const name = cleanName(brief.title, brief.content);
  const audience = brief.audience?.trim() || (direction.category.startsWith("Developer")
    ? "Builders evaluating whether this tool can earn a place in their workflow"
    : direction.category.startsWith("Public")
      ? "People seeking trustworthy access to shared records and lived history"
      : direction.category.startsWith("Food")
        ? "Flavor-led buyers who value provenance, delight, and community"
        : "People who need to understand, trust, and remember the work");
  const evidence = direction.keywords.filter((keyword) => normalized.includes(keyword)).slice(0, 5);

  return {
    name,
    category: direction.category,
    audience,
    purpose: `Make ${name} immediately understandable, visually ownable, and ready to implement across the whole site.`,
    confidence: Math.min(96, 72 + score * 3 + (brief.audience ? 4 : 0)),
    evidence: evidence.length ? evidence : ["title language", "content hierarchy", "stated audience"],
    personality: direction.personality,
    designDNA: direction.designDNA,
    artDirection: direction.artDirection,
    voice: direction.voice,
    palette: direction.palette,
    typography: direction.typography,
    visualMotif: direction.visualMotif,
    motion: direction.motion,
    heroConcept: direction.heroConcept,
    officePasses: officePasses(direction),
    assets: assetPlan(direction),
    tasteNotes: [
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
    generatedAt: "browser-session",
  };
}

export function kitAsMarkdown(kit: BrandKit) {
  return `# ${kit.name} brand kit\n\n## Context\n\n- Category: ${kit.category}\n- Audience: ${kit.audience}\n- Confidence: ${kit.confidence}%\n- Evidence: ${kit.evidence.join(", ")}\n\n## Direction\n\n${kit.designDNA}\n\n**Art direction:** ${kit.artDirection}\n\n**Voice:** ${kit.voice}\n\n**Hero:** ${kit.heroConcept}\n\n## Palette\n\n${kit.palette.map((color) => `- ${color.name}: ${color.value} (${color.role})`).join("\n")}\n\n## Office passes\n\n${kit.officePasses.map((pass) => `- **${pass.role}:** ${pass.contribution} [${pass.status}]`).join("\n")}\n\n## Asset tree\n\n${kit.assets.map((asset) => `- [${asset.priority}] \`${asset.path}\` - ${asset.reason}`).join("\n")}\n\n## Implementation\n\n${kit.implementation.map((step, index) => `${index + 1}. ${step}`).join("\n")}\n`;
}
