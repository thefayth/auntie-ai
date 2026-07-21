import type { Brief } from "./auntie";

export const fixtures: Array<Brief & { label: string }> = [
  {
    label: "Watermelon juice",
    title: "Mai's Watermelon Juice",
    audience: "Families, neighborhood food lovers, and gift buyers who care about flavor and where ingredients come from",
    constraints: "Direct commerce, mobile-first ordering, Black-owned family business, no generic wellness imagery",
    content: "Fresh watermelon juice made in small batches. Shop bottles and seasonal flavors. Meet Mai, discover the growers, find a market pop-up, and serve something bright at the cookout. Product pages need ingredient detail, refrigeration guidance, subscriptions, and a clear order flow.",
  },
  {
    label: "Civic archive",
    title: "Civic Memory Archive",
    audience: "Residents, students, journalists, and families searching for trustworthy local history",
    constraints: "Source-first, accessible, multilingual-ready, community governed, no institutional stock photography",
    content: "A public archive of oral histories, photographs, neighborhood maps, city records, and family collections. Explore by person, place, and year. Every record carries provenance, rights, transcript status, and a path to contribute corrections or a new story.",
  },
  {
    label: "Developer platform",
    title: "SignalForge",
    audience: "Developers and small infrastructure teams evaluating an open-source workflow automation SDK",
    constraints: "Show real output, dark mode is useful but cannot obscure legibility, installation must take under five minutes",
    content: "An open-source developer tool that turns repository events into auditable workflows. Install the SDK, connect GitHub, inspect every run, replay failures, and deploy to Cloudflare. The site needs API examples, architecture, terminal demos, docs, benchmarks, and a public repository.",
  },
];
