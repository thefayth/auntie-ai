#!/usr/bin/env python3
"""Create a reversible Auntie AI universal brand kit for a web project."""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import html
import io
import json
import math
import os
import re
import struct
import wave
import zlib
from pathlib import Path
from typing import Any


TOOL_NAME = "Auntie AI"
DOCS_OUT_DIR = "docs/brand/auntie-ai"
CSS_BEGIN = "/* Auntie AI generated brand kit: begin */"
CSS_END = "/* Auntie AI generated brand kit: end */"


EXCLUDED_DIRS = {
    ".git",
    ".hg",
    ".svn",
    ".next",
    ".nuxt",
    ".svelte-kit",
    "node_modules",
    "dist",
    "build",
    "coverage",
    "vendor",
    ".turbo",
    ".vercel",
    ".netlify",
}


def slugify(value: str, fallback: str = "brand-kit") -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return slug or fallback


def asset_path(namespace: str, *parts: str) -> str:
    return "/".join(["public", "brand", namespace, *parts])


def asset_url(kit: dict[str, Any], *parts: str) -> str:
    return "/" + "/".join(["brand", kit["asset_namespace"], *parts])

TEXT_SUFFIXES = {
    ".css",
    ".scss",
    ".sass",
    ".less",
    ".js",
    ".jsx",
    ".ts",
    ".tsx",
    ".mjs",
    ".cjs",
    ".json",
    ".md",
    ".mdx",
    ".html",
    ".htm",
    ".webmanifest",
    ".vue",
    ".svelte",
    ".astro",
}

STYLE_SUFFIXES = {
    ".css",
    ".scss",
    ".sass",
    ".less",
}

ASSET_SUFFIXES = {
    ".png",
    ".jpg",
    ".jpeg",
    ".webp",
    ".avif",
    ".svg",
    ".gif",
    ".mp4",
    ".webm",
    ".mov",
    ".glb",
    ".gltf",
    ".fbx",
    ".obj",
    ".mp3",
    ".wav",
    ".ogg",
}


def is_generated_artifact(path: Path, root: Path) -> bool:
    if ".bak" in path.suffixes:
        return True
    try:
        parts = path.relative_to(root).parts
    except ValueError:
        return False
    if len(parts) >= 3 and parts[:3] == ("docs", "brand", "auntie-ai"):
        return True
    if len(parts) >= 3 and parts[0] == "public" and parts[1] == "brand":
        namespace_dir = root / "public" / "brand" / parts[2]
        manifest = namespace_dir / "asset-manifest.json"
        if manifest.exists():
            try:
                text = manifest.read_text(encoding="utf-8", errors="ignore")
            except Exception:
                return False
            return '"design_dna"' in text and '"generated_at"' in text
    return False


PALETTES = [
    {
        "name": "Signal Verdigris",
        "base": "#111716",
        "surface": "#F4F1E8",
        "surface_alt": "#D9E4D6",
        "ink": "#16201D",
        "muted": "#6A756E",
        "accent": "#0F766E",
        "accent_alt": "#C9A227",
    },
    {
        "name": "Civic Vermilion",
        "base": "#151210",
        "surface": "#F7F2EA",
        "surface_alt": "#E3D3C0",
        "ink": "#201915",
        "muted": "#75695E",
        "accent": "#B43B2A",
        "accent_alt": "#245C73",
    },
    {
        "name": "Archive Indigo",
        "base": "#10131A",
        "surface": "#F1F0EA",
        "surface_alt": "#D5DAE5",
        "ink": "#171B25",
        "muted": "#687082",
        "accent": "#274C77",
        "accent_alt": "#B9893C",
    },
    {
        "name": "Moss And Nickel",
        "base": "#12140F",
        "surface": "#F5F4EE",
        "surface_alt": "#DDE3D1",
        "ink": "#1B2017",
        "muted": "#69705F",
        "accent": "#586F3D",
        "accent_alt": "#A45A36",
    },
    {
        "name": "Blueprint Gold",
        "base": "#101820",
        "surface": "#F4F6F4",
        "surface_alt": "#D7E0E4",
        "ink": "#14202A",
        "muted": "#687782",
        "accent": "#1D5C63",
        "accent_alt": "#C78F2E",
    },
]

TYPE_PAIRS = [
    {
        "display": "Cabinet Grotesk",
        "body": "Satoshi",
        "mono": "JetBrains Mono",
        "logic": "expressive grotesk display with clean product readability",
    },
    {
        "display": "Fraunces",
        "body": "Geist",
        "mono": "Geist Mono",
        "logic": "editorial authority balanced by sharp interface utility",
    },
    {
        "display": "Clash Display",
        "body": "Plus Jakarta Sans",
        "mono": "IBM Plex Mono",
        "logic": "confident studio typography with operational clarity",
    },
    {
        "display": "Instrument Serif",
        "body": "Outfit",
        "mono": "Space Mono",
        "logic": "warm editorial voice with modern application structure",
    },
    {
        "display": "Archivo",
        "body": "Source Sans 3",
        "mono": "Roboto Mono",
        "logic": "public-institution strength with highly legible UI rhythm",
    },
]

STYLE_MODES: dict[str, dict[str, str]] = {
    "editorial-vector": {
        "label": "Editorial vector",
        "prompt": "crisp editorial vector illustration, bold original shapes, refined composition, no generic SaaS blobs",
        "local": "vector",
    },
    "anime": {
        "label": "Anime-inspired",
        "prompt": "cinematic anime-inspired original illustration, expressive lighting, original characters or environments, no named studio imitation",
        "local": "line-scene",
    },
    "painterly": {
        "label": "Painterly",
        "prompt": "painterly illustration with visible brush texture, rich light, editorial composition, original style",
        "local": "soft-paint",
    },
    "photoreal": {
        "label": "Photoreal",
        "prompt": "photoreal art-directed image, believable lighting, real materials, documentary detail, no stock-photo blandness",
        "local": "photo-layout",
    },
    "3d-render": {
        "label": "3D render",
        "prompt": "premium 3D rendered scene, clean materials, dimensional lighting, strong silhouettes, production design quality",
        "local": "3d",
    },
    "clay-3d": {
        "label": "Clay 3D",
        "prompt": "soft clay-like 3D illustration, tactile forms, warm product storytelling, polished materials",
        "local": "3d",
    },
    "collage": {
        "label": "Editorial collage",
        "prompt": "editorial collage illustration, layered cut-paper and photographic textures, intentional crops, provenance-aware composition",
        "local": "collage",
    },
    "diagrammatic": {
        "label": "Diagrammatic",
        "prompt": "beautiful systems diagram illustration, maps, flows, labels as abstract marks not readable text, precise editorial layout",
        "local": "diagram",
    },
    "brutalist-print": {
        "label": "Brutalist print",
        "prompt": "brutalist print illustration, hard crops, scan texture, stamps, mechanical type rhythm, high contrast",
        "local": "print",
    },
    "luxury-still-life": {
        "label": "Luxury still life",
        "prompt": "luxury still-life composition, restrained material detail, premium object photography feel, elegant negative space",
        "local": "still-life",
    },
    "comic-graphic": {
        "label": "Graphic comic",
        "prompt": "original graphic comic-style illustration, bold panels, controlled action, modern color discipline",
        "local": "panels",
    },
    "storybook": {
        "label": "Storybook",
        "prompt": "warm storybook illustration, narrative scene, gentle expressive details, community and care without sentimentality",
        "local": "scene",
    },
}

STOP_WORDS = {
    "about",
    "after",
    "again",
    "also",
    "and",
    "are",
    "background",
    "border",
    "button",
    "class",
    "color",
    "const",
    "default",
    "display",
    "div",
    "export",
    "flex",
    "font",
    "from",
    "function",
    "grid",
    "have",
    "height",
    "href",
    "import",
    "into",
    "main",
    "margin",
    "padding",
    "page",
    "position",
    "radius",
    "rgba",
    "return",
    "rem",
    "section",
    "span",
    "that",
    "the",
    "this",
    "type",
    "var",
    "width",
    "with",
    "your",
}

GENERIC_BRAND_CANDIDATES = {
    "admin",
    "app",
    "brand",
    "brand kit",
    "coming soon",
    "create next app",
    "dashboard",
    "docs",
    "documentation",
    "home",
    "homepage",
    "index",
    "landing page",
    "local preview",
    "next app",
    "none",
    "portfolio",
    "react app",
    "site",
    "starter",
    "template",
    "untitled",
    "vite react",
    "vite react ts",
    "web app",
    "website",
    "welcome",
}

BRAND_ACRONYMS = {
    "ai",
    "api",
    "binet",
    "cms",
    "coai",
    "crm",
    "css",
    "glb",
    "html",
    "lgbt",
    "lgbtq",
    "mcp",
    "og",
    "os",
    "qa",
    "sdk",
    "seo",
    "smc",
    "ui",
    "url",
    "us",
    "usa",
    "ux",
    "wp",
}


def stable_pick(items: list[dict[str, str]], key: str) -> dict[str, str]:
    digest = hashlib.sha256(key.encode("utf-8")).hexdigest()
    return items[int(digest[:8], 16) % len(items)]


def now_stamp() -> str:
    return dt.datetime.now().strftime("%Y-%m-%dT%H-%M-%S")


def display_path(path: Path, root: Path) -> str:
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return path.as_posix()


def iter_project_files(root: Path, max_files: int) -> list[Path]:
    found: list[Path] = []
    for current_root, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in EXCLUDED_DIRS]
        current = Path(current_root)
        for filename in filenames:
            path = current / filename
            if is_generated_artifact(path, root):
                continue
            if path.suffix.lower() in TEXT_SUFFIXES or path.suffix.lower() in ASSET_SUFFIXES:
                found.append(path)
                if len(found) >= max_files:
                    return found
    return found


def load_package_json(root: Path) -> dict[str, Any]:
    package_path = root / "package.json"
    if not package_path.exists():
        return {}
    try:
        return json.loads(package_path.read_text(encoding="utf-8"))
    except Exception:
        return {}


def strip_markup(value: Any) -> str:
    clean = html.unescape(str(value or ""))
    clean = re.sub(r"<script\b[^>]*>.*?</script>", " ", clean, flags=re.IGNORECASE | re.DOTALL)
    clean = re.sub(r"<style\b[^>]*>.*?</style>", " ", clean, flags=re.IGNORECASE | re.DOTALL)
    clean = re.sub(r"<[^>]+>", " ", clean)
    clean = re.sub(r"\s+", " ", clean)
    return clean.strip(" \t\r\n\"'`.,;:|/\\-–—•·")


def humanize_brand_name(value: str) -> str:
    clean = strip_markup(value)
    if not clean:
        return ""
    if clean.startswith("@") and "/" in clean:
        clean = clean.split("/", 1)[1]
    clean = re.sub(r"[_\-]+", " ", clean)
    clean = re.sub(r"\s+", " ", clean).strip()
    words: list[str] = []
    for word in clean.split(" "):
        bare = re.sub(r"[^A-Za-z0-9&]+", "", word)
        if not bare:
            continue
        lower = bare.lower()
        if bare.isupper() or lower in BRAND_ACRONYMS:
            words.append(bare.upper())
        elif any(ch.isdigit() for ch in bare):
            words.append(bare)
        else:
            words.append(bare[:1].upper() + bare[1:])
    return " ".join(words)


def normalize_brand_key(value: str) -> str:
    clean = strip_markup(value).lower()
    clean = re.sub(r"[^a-z0-9]+", " ", clean)
    return re.sub(r"\s+", " ", clean).strip()


def is_generic_brand_candidate(value: str) -> bool:
    normalized = normalize_brand_key(value)
    if not normalized or normalized in GENERIC_BRAND_CANDIDATES:
        return True
    if normalized.startswith(("welcome to ", "home ")):
        return True
    if any(phrase in normalized for phrase in ["lorem ipsum", "generated by", "all rights reserved"]):
        return True
    words = normalized.split()
    if len(words) > 9:
        return True
    if len(normalized) > 72:
        return True
    return False


def clean_brand_candidate(value: Any, *, humanize: bool = False) -> str:
    clean = strip_markup(value)
    clean = re.sub(r"^(?:welcome to|home for|home of)\s+", "", clean, flags=re.IGNORECASE)
    clean = re.sub(r"\s+(?:official site|official website|homepage|home|website|web app|landing page)$", "", clean, flags=re.IGNORECASE)
    clean = re.sub(r"\s+", " ", clean).strip()
    if humanize:
        clean = humanize_brand_name(clean)
    if is_generic_brand_candidate(clean):
        return ""
    return clean


def split_brand_candidate(value: str) -> list[str]:
    clean = strip_markup(value)
    if not clean:
        return []
    pieces = [clean]
    pieces.extend(re.split(r"\s+(?:\||/|::|–|—|-|•|·)\s+", clean))
    # In titles like "Home | Brand", keep the meaningful side.
    unique: list[str] = []
    for piece in pieces:
        candidate = clean_brand_candidate(piece)
        if candidate and candidate not in unique:
            unique.append(candidate)
    return unique


def html_attrs(tag: str) -> dict[str, str]:
    attrs: dict[str, str] = {}
    for match in re.finditer(r"([:\w-]+)\s*=\s*([\"'])(.*?)\2", tag, flags=re.DOTALL):
        attrs[match.group(1).lower()] = strip_markup(match.group(3))
    return attrs


def brand_candidate_priority(path: Path, root: Path) -> int:
    rel = display_path(path, root).lower()
    name = path.name.lower()
    score = 0
    if name == "package.json":
        score += 100
    if name in {"manifest.json", "site.webmanifest"}:
        score += 96
    if name.startswith("readme") and path.suffix.lower() in {".md", ".mdx"}:
        score += 88
    if name in {"index.html", "app.html"}:
        score += 86
    if name in {"layout.tsx", "layout.jsx", "layout.ts", "layout.js"}:
        score += 82
    if name in {"page.tsx", "page.jsx", "page.ts", "page.js", "home.tsx", "home.jsx"}:
        score += 70
    if any(part in rel for part in ["src/", "app/", "pages/", "routes/", "components/"]):
        score += 20
    if any(part in rel for part in ["node_modules/", "dist/", "build/"]):
        score -= 100
    return score


def infer_brand_name(root: Path, files: list[Path], stack: dict[str, Any], explicit: str = "") -> dict[str, Any]:
    candidates: dict[str, dict[str, Any]] = {}

    def add(raw: Any, source: str, weight: float, path: Path | None = None, *, humanize: bool = False, split: bool = True) -> None:
        if raw is None:
            return
        raw_text = str(raw).strip()
        if not raw_text:
            return
        values = split_brand_candidate(raw_text) if split else [raw_text]
        for value in values:
            name = clean_brand_candidate(value, humanize=humanize)
            if not name:
                continue
            key = normalize_brand_key(name)
            if not key:
                continue
            score = weight
            word_count = len(name.split())
            if 1 <= word_count <= 4:
                score += 8
            if any(ch.isupper() for ch in name[1:]):
                score += 3
            if re.search(r"\b[A-Z0-9]{2,}\b", name):
                score += 4
            if path:
                score += max(0, brand_candidate_priority(path, root)) / 20
            existing = candidates.get(key)
            evidence = {
                "source": source,
                "file": display_path(path, root) if path else "",
                "value": name,
                "score": round(score, 2),
            }
            if not existing or score > existing["score"]:
                candidates[key] = {"name": name, "score": score, "evidence": [evidence]}
            else:
                existing["score"] += min(score, 12) * 0.12
                existing["evidence"].append(evidence)

    explicit_clean = clean_brand_candidate(explicit)
    if explicit_clean:
        return {
            "selected": explicit_clean,
            "source": "explicit --brand-name",
            "confidence": 1.0,
            "candidates": [
                {
                    "name": explicit_clean,
                    "score": 100,
                    "evidence": [{"source": "explicit --brand-name", "file": "", "value": explicit_clean, "score": 100}],
                }
            ],
        }

    add(stack.get("package_product_name"), "package.json productName", 76, root / "package.json", humanize=False, split=False)
    add(stack.get("package_display_name"), "package.json displayName", 74, root / "package.json", humanize=False, split=False)
    add(stack.get("package_name"), "package.json name", 48, root / "package.json", humanize=True, split=False)

    prioritized = sorted(
        [path for path in files if path.suffix.lower() in TEXT_SUFFIXES],
        key=lambda item: brand_candidate_priority(item, root),
        reverse=True,
    )[:90]

    for path in prioritized:
        rel = display_path(path, root)
        text = read_text_sample(path, 24000)
        if not text:
            continue
        lower_name = path.name.lower()
        if lower_name in {"manifest.json", "site.webmanifest"}:
            try:
                manifest = json.loads(text)
            except Exception:
                manifest = {}
            add(manifest.get("short_name"), "web manifest short_name", 82, path, split=False)
            add(manifest.get("name"), "web manifest name", 78, path, split=True)
        if path.suffix.lower() in {".html", ".htm", ".tsx", ".jsx", ".ts", ".js", ".md", ".mdx", ".vue", ".svelte", ".astro"}:
            for tag in re.findall(r"<meta\b[^>]*>", text, flags=re.IGNORECASE | re.DOTALL):
                attrs = html_attrs(tag)
                meta_key = (attrs.get("property") or attrs.get("name") or "").lower()
                if meta_key in {"og:site_name", "application-name", "apple-mobile-web-app-title"}:
                    add(attrs.get("content"), f"meta {meta_key}", 86, path, split=False)
                elif meta_key in {"og:title", "twitter:title"}:
                    add(attrs.get("content"), f"meta {meta_key}", 70, path, split=True)
            for match in re.findall(r"<title[^>]*>(.*?)</title>", text, flags=re.IGNORECASE | re.DOTALL):
                add(match, "html title", 78, path, split=True)
            for match in re.findall(r"<h1[^>]*>(.*?)</h1>", text, flags=re.IGNORECASE | re.DOTALL):
                add(match, "h1", 66, path, split=True)
            for match in re.findall(r"^\s*#\s+(.+)$", text, flags=re.MULTILINE):
                add(match, "markdown h1", 62, path, split=True)
            assignment_patterns = [
                r"\b(?:brandName|brand_name|siteName|site_name|appName|app_name|applicationName)\s*[:=]\s*[\"'`]([^\"'`]{2,90})[\"'`]",
                r"\btitle\s*:\s*[\"'`]([^\"'`]{2,90})[\"'`]",
            ]
            for pattern in assignment_patterns:
                for match in re.findall(pattern, text):
                    add(match, "metadata assignment", 52, path, split=True)

    add(root.name, "project folder name", 22, root, humanize=True, split=False)

    ranked = sorted(candidates.values(), key=lambda item: (-item["score"], item["name"].lower()))
    if not ranked:
        fallback = humanize_brand_name(root.name) or "Brand Kit"
        return {
            "selected": fallback,
            "source": "fallback project folder name",
            "confidence": 0.2,
            "candidates": [],
        }

    best = ranked[0]
    second_score = ranked[1]["score"] if len(ranked) > 1 else 0
    confidence = min(0.98, 0.52 + (best["score"] - second_score) / 80 + best["score"] / 260)
    evidence = sorted(best["evidence"], key=lambda item: -item["score"])
    return {
        "selected": best["name"],
        "source": evidence[0]["source"] if evidence else "inferred",
        "confidence": round(max(0.35, confidence), 2),
        "candidates": [
            {
                "name": item["name"],
                "score": round(item["score"], 2),
                "evidence": sorted(item["evidence"], key=lambda entry: -entry["score"])[:4],
            }
            for item in ranked[:8]
        ],
    }


def detect_stack(root: Path, files: list[Path]) -> dict[str, Any]:
    package = load_package_json(root)
    deps = {}
    for key in ("dependencies", "devDependencies", "peerDependencies"):
        deps.update(package.get(key, {}) or {})

    names = set(deps)
    rels = {display_path(path, root) for path in files}

    frameworks: list[str] = []
    if "next" in names or any(p.startswith("app/") or p.startswith("src/app/") for p in rels):
        frameworks.append("Next.js")
    if "vite" in names:
        frameworks.append("Vite")
    if "react" in names:
        frameworks.append("React")
    if "astro" in names:
        frameworks.append("Astro")
    if "svelte" in names or "@sveltejs/kit" in names:
        frameworks.append("Svelte")
    if "vue" in names or "nuxt" in names:
        frameworks.append("Vue/Nuxt")

    styling: list[str] = []
    if "tailwindcss" in names or any("tailwind.config" in p for p in rels):
        styling.append("Tailwind CSS")
    if any(p.endswith(".scss") or p.endswith(".sass") for p in rels):
        styling.append("Sass")
    if any(p.endswith(".css") for p in rels):
        styling.append("CSS")

    motion: list[str] = []
    for dep, label in {
        "framer-motion": "Framer Motion",
        "motion": "Motion",
        "gsap": "GSAP",
        "three": "Three.js",
        "@react-three/fiber": "React Three Fiber",
        "remotion": "Remotion",
    }.items():
        if dep in names:
            motion.append(label)

    package_manager = "unknown"
    if (root / "pnpm-lock.yaml").exists():
        package_manager = "pnpm"
    elif (root / "yarn.lock").exists():
        package_manager = "yarn"
    elif (root / "package-lock.json").exists():
        package_manager = "npm"
    elif (root / "bun.lockb").exists() or (root / "bun.lock").exists():
        package_manager = "bun"

    return {
        "frameworks": frameworks or ["unknown"],
        "styling": styling or ["unknown"],
        "motion_and_media": motion,
        "package_manager": package_manager,
        "package_name": package.get("name"),
        "package_display_name": package.get("displayName") or package.get("display_name"),
        "package_product_name": package.get("productName") or package.get("product_name"),
    }


def score_target(path: Path, root: Path) -> int:
    rel = display_path(path, root).lower()
    score = 0
    keywords = [
        "app/",
        "pages/",
        "routes/",
        "components/",
        "styles/",
        "theme",
        "design",
        "globals.css",
        "layout",
        "page.",
        "index.",
        "home",
        "navbar",
        "hero",
        "footer",
        "tailwind.config",
        "public/",
        "assets/",
    ]
    for i, keyword in enumerate(keywords):
        if keyword in rel:
            score += len(keywords) - i
    if path.suffix.lower() in {".css", ".scss", ".sass"}:
        score += 12
    if path.name == "package.json":
        score += 20
    return score


def choose_targets(root: Path, files: list[Path], limit: int = 80) -> list[str]:
    ranked = sorted(files, key=lambda p: score_target(p, root), reverse=True)
    return [display_path(path, root) for path in ranked[:limit] if score_target(path, root) > 0]


def find_asset_dirs(root: Path, files: list[Path]) -> list[str]:
    dirs = sorted({
        display_path(path.parent, root)
        for path in files
        if path.suffix.lower() in ASSET_SUFFIXES
    })
    return dirs[:40]


def read_text_sample(path: Path, max_chars: int = 16000) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="ignore")[:max_chars]
    except Exception:
        return ""


def word_counts(text: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for word in re.findall(r"[A-Za-z][A-Za-z0-9'-]{2,}", text.lower()):
        if word in STOP_WORDS or len(word) > 28:
            continue
        counts[word] = counts.get(word, 0) + 1
    return counts


def merge_counts(target: dict[str, int], source: dict[str, int]) -> None:
    for key, value in source.items():
        target[key] = target.get(key, 0) + value


def extract_headings(text: str) -> list[str]:
    headings: list[str] = []
    patterns = [
        r"<h[1-3][^>]*>(.*?)</h[1-3]>",
        r"<title[^>]*>(.*?)</title>",
        r"^\s*#{1,3}\s+(.+)$",
        r"(?:title|headline|heading)\s*[:=]\s*[\"'`]([^\"'`]{4,120})[\"'`]",
    ]
    for pattern in patterns:
        for match in re.findall(pattern, text, flags=re.IGNORECASE | re.MULTILINE | re.DOTALL):
            clean = re.sub(r"<[^>]+>", " ", match)
            clean = re.sub(r"\s+", " ", clean).strip()
            if 4 <= len(clean) <= 140:
                headings.append(clean)
    return headings[:40]


def analyze_project_context(root: Path, files: list[Path], stack: dict[str, Any]) -> dict[str, Any]:
    rels = [display_path(path, root) for path in files]
    text_files = [path for path in files if path.suffix.lower() in TEXT_SUFFIXES]
    combined_counts: dict[str, int] = {}
    headings: list[str] = []
    sampled: list[str] = []
    for path in text_files[:120]:
        rel = display_path(path, root)
        text = read_text_sample(path)
        if not text:
            continue
        sampled.append(rel)
        if path.suffix.lower() not in STYLE_SUFFIXES:
            merge_counts(combined_counts, word_counts(text))
            headings.extend(extract_headings(text))

    top_terms = [
        word for word, _ in sorted(combined_counts.items(), key=lambda item: (-item[1], item[0]))[:32]
    ]
    all_terms = set(top_terms)
    joined = " ".join(top_terms + headings + rels).lower()

    def has_any(words: list[str]) -> bool:
        for word in words:
            needle = word.lower()
            if " " in needle or "/" in needle:
                if needle in joined:
                    return True
            elif re.search(rf"\b{re.escape(needle)}\b", joined):
                return True
        return False

    intents: list[str] = []
    if has_any(["cart", "checkout", "pricing", "shop", "store", "order", "inventory"]):
        intents.append("commerce")
    if has_any(["blog", "article", "post", "journal", "newsletter", "docs", "documentation", "guide"]):
        intents.append("editorial/docs")
    if has_any(["dashboard", "admin", "analytics", "metrics", "report", "table", "chart"]):
        intents.append("dashboard")
    if has_any(["game", "sprite", "level", "score", "player", "canvas", "phaser"]):
        intents.append("game")
    if has_any(["event", "calendar", "schedule", "venue", "ticket"]):
        intents.append("event")
    if has_any(["donate", "church", "ministry", "sermon", "prayer", "nonprofit"]):
        intents.append("community/nonprofit")
    if has_any(["portfolio", "case study", "gallery", "studio", "creative", "work"]):
        intents.append("portfolio/studio")
    if has_any(["api", "sdk", "developer", "cli", "terminal", "deploy", "codex", "skill", "script", "command"]):
        intents.append("developer tool")
    if not intents:
        intents.append("general website")

    audience_signals: list[str] = []
    if has_any(["customer", "buyer", "checkout", "cart", "shopper", "pricing"]):
        audience_signals.append("buyer/customer")
    if has_any(["developer", "api", "sdk", "cli", "deploy", "terminal"]):
        audience_signals.append("developer/operator")
    if has_any(["admin", "dashboard", "analytics", "metrics", "report"]):
        audience_signals.append("operator/analyst")
    if has_any(["player", "game", "score", "level", "boss", "sprite"]):
        audience_signals.append("player/fan")
    if has_any(["donor", "member", "community", "church", "ministry", "volunteer"]):
        audience_signals.append("member/community")
    if has_any(["reader", "article", "docs", "guide", "newsletter"]):
        audience_signals.append("reader/learner")
    if has_any(["client", "portfolio", "case study", "studio", "services"]):
        audience_signals.append("client/commissioner")
    if not audience_signals:
        audience_signals.append("general visitor")

    media_needs: list[str] = []
    suffixes = {Path(rel).suffix.lower() for rel in rels}
    if {".mp4", ".webm", ".mov"} & suffixes or any(lib in stack.get("motion_and_media", []) for lib in ["Remotion", "GSAP"]):
        media_needs.append("video")
    if {".mp3", ".wav", ".ogg"} & suffixes or has_any(["audio", "sound", "voice", "music", "sfx", "sonic"]):
        media_needs.append("audio")
    if {".glb", ".gltf", ".fbx", ".obj"} & suffixes or any(lib in stack.get("motion_and_media", []) for lib in ["Three.js", "React Three Fiber"]):
        media_needs.append("3d")
    if has_any(["sprite", "pixel", "canvas", "phaser", "pixi"]):
        media_needs.append("2d runtime")
    if has_any(["map", "location", "venue", "region"]):
        media_needs.append("map/location")

    route_names = sorted({
        part
        for rel in rels
        for part in Path(rel).parts
        if part not in {"src", "app", "pages", "routes", "components", "public", "assets"} and not part.startswith(".")
    })[:60]

    asset_inventory = {
        "image": len([path for path in files if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp", ".avif", ".gif", ".svg"}]),
        "video": len([path for path in files if path.suffix.lower() in {".mp4", ".webm", ".mov"}]),
        "model_3d": len([path for path in files if path.suffix.lower() in {".glb", ".gltf", ".fbx", ".obj"}]),
        "audio": len([path for path in files if path.suffix.lower() in {".mp3", ".wav", ".ogg"}]),
    }

    return {
        "sampled_files": sampled[:80],
        "headings": list(dict.fromkeys(headings))[:40],
        "top_terms": top_terms,
        "route_names": route_names,
        "inferred_intents": intents,
        "audience_signals": audience_signals,
        "media_needs": sorted(set(media_needs)),
        "asset_inventory": asset_inventory,
    }


def select_design_dna(context: dict[str, Any], key: str) -> dict[str, str]:
    intents = set(context.get("inferred_intents", []))
    terms = set(context.get("top_terms", []))
    if "dashboard" in intents:
        archetypes = ["quiet operating console", "dense editorial dashboard", "civic data desk"]
        density = "medium-high"
    elif "commerce" in intents:
        archetypes = ["product-led editorial store", "tactile catalog system", "premium conversion showroom"]
        density = "medium"
    elif "game" in intents:
        archetypes = ["playable interface world", "kinetic game cabinet", "arcade editorial system"]
        density = "high"
    elif "community/nonprofit" in intents:
        archetypes = ["trusted community bulletin", "warm civic gathering place", "mission-led archive"]
        density = "medium"
    elif "developer tool" in intents:
        archetypes = ["precision command surface", "developer workbench", "technical field manual"]
        density = "medium-high"
    elif "portfolio/studio" in intents:
        archetypes = ["gallery-led studio monograph", "case-study atelier", "editorial proof wall"]
        density = "low-medium"
    else:
        archetypes = ["editorial product system", "signal-led service site", "structured narrative website"]
        density = "medium"

    layouts = ["asymmetric editorial grid", "modular proof bands", "poster-like stacked sections", "split canvas with utility panels", "gallery rhythm with anchored copy"]
    media = ["documentary/editorial imagery", "abstract product diagrams", "material textures and close crops", "interface-led compositions", "symbolic generated assets"]
    motion = ["measured reveal", "tactile hover", "scroll-linked proof moments", "subtle parallax", "static-first with purposeful accents"]
    texture = ["paper grain", "technical grid", "soft halftone", "fine-line cartography", "quiet material noise"]
    mark = ["signal path", "table/grid", "folded document", "window frame", "protected core", "orbiting nodes"]

    picker_key = key + "|" + "|".join(sorted(terms)[:12])
    return {
        "archetype": stable_pick([{"value": item} for item in archetypes], picker_key + "|arch")["value"],
        "layout_grammar": stable_pick([{"value": item} for item in layouts], picker_key + "|layout")["value"],
        "media_language": stable_pick([{"value": item} for item in media], picker_key + "|media")["value"],
        "motion_language": stable_pick([{"value": item} for item in motion], picker_key + "|motion")["value"],
        "texture": stable_pick([{"value": item} for item in texture], picker_key + "|texture")["value"],
        "mark_logic": stable_pick([{"value": item} for item in mark], picker_key + "|mark")["value"],
        "ui_density": density,
    }


def select_style_mode(context: dict[str, Any], requested: str, key: str) -> str:
    normalized = requested.strip().lower().replace("_", "-").replace(" ", "-")
    aliases = {
        "photo-real": "photoreal",
        "photo-realism": "photoreal",
        "photorealism": "photoreal",
        "3d": "3d-render",
        "3d-rendered": "3d-render",
        "clay": "clay-3d",
        "painting": "painterly",
        "painted": "painterly",
        "vector": "editorial-vector",
        "print": "brutalist-print",
        "comic": "comic-graphic",
    }
    normalized = aliases.get(normalized, normalized)
    if normalized in STYLE_MODES:
        return normalized

    intents = set(context.get("inferred_intents", []))
    media = set(context.get("media_needs", []))
    if "game" in intents:
        choices = ["anime", "comic-graphic", "3d-render"]
    elif "commerce" in intents:
        choices = ["photoreal", "luxury-still-life", "3d-render", "editorial-vector"]
    elif "dashboard" in intents or "developer tool" in intents:
        choices = ["diagrammatic", "editorial-vector", "brutalist-print"]
    elif "community/nonprofit" in intents:
        choices = ["storybook", "painterly", "editorial-vector"]
    elif "portfolio/studio" in intents:
        choices = ["collage", "painterly", "luxury-still-life"]
    elif "3d" in media:
        choices = ["3d-render", "clay-3d", "diagrammatic"]
    else:
        choices = ["editorial-vector", "painterly", "collage", "diagrammatic"]
    return stable_pick([{"value": item} for item in choices], key + "|style")["value"]


def build_style_selection(context: dict[str, Any], requested: str, key: str) -> dict[str, Any]:
    requested_clean = requested.strip().lower()
    selected = select_style_mode(context, requested, key)
    auto_selected = requested_clean in {"", "auto"}
    intents = context.get("inferred_intents", [])
    audience = context.get("audience_signals", [])
    media = context.get("media_needs", [])
    terms = context.get("top_terms", [])[:10]
    if auto_selected:
        rationale = (
            f"Auto-selected `{selected}` from site intent ({', '.join(intents)}), "
            f"audience signals ({', '.join(audience)}), media needs ({', '.join(media) or 'none'}), "
            f"and content terms ({', '.join(terms)})."
        )
    else:
        rationale = (
            f"Used explicit style override `{selected}` while still grounding subjects, "
            f"assets, and media choices in site intent ({', '.join(intents)}) and audience signals ({', '.join(audience)})."
        )
    return {
        "mode": "auto" if auto_selected else "explicit",
        "requested": requested_clean or "auto",
        "style_mode": selected,
        "style_label": STYLE_MODES[selected]["label"],
        "rationale": rationale,
        "evidence": {
            "inferred_intents": intents,
            "audience_signals": audience,
            "media_needs": media,
            "top_terms": terms,
        },
    }


def build_asset_plan(context: dict[str, Any], stack: dict[str, Any], namespace: str) -> list[dict[str, Any]]:
    assets: list[dict[str, Any]] = [
        {"id": "favicon-ico", "name": "favicon.ico", "type": "favicon", "required": True, "output": "public/favicon.ico", "reason": "browser tab and legacy favicon support"},
        {"id": "favicon-svg", "name": "favicon.svg", "type": "favicon", "required": True, "output": "public/favicon.svg", "reason": "modern scalable browser icon"},
        {"id": "apple-touch-icon", "name": "apple-touch-icon.png", "type": "app-icon", "required": True, "output": "public/apple-touch-icon.png", "reason": "iOS home screen icon"},
        {"id": "web-app-icon-192", "name": "icon-192.png", "type": "app-icon", "required": True, "output": asset_path(namespace, "icon-192.png"), "reason": "PWA/web manifest icon"},
        {"id": "web-app-icon-512", "name": "icon-512.png", "type": "app-icon", "required": True, "output": asset_path(namespace, "icon-512.png"), "reason": "PWA/web manifest icon"},
        {"id": "logo-mark", "name": "logo-mark.svg", "type": "logo", "required": True, "output": asset_path(namespace, "logo-mark.svg"), "reason": "site mark and reusable UI identity"},
        {"id": "wordmark", "name": "wordmark.svg", "type": "logo", "required": True, "output": asset_path(namespace, "wordmark.svg"), "reason": "header/footer brand lockup"},
        {"id": "og-image", "name": "og-image.png", "type": "social", "required": True, "output": asset_path(namespace, "og-image.png"), "reason": "Open Graph/social preview"},
        {"id": "social-card-svg", "name": "social-card.svg", "type": "social", "required": False, "output": asset_path(namespace, "social-card.svg"), "reason": "editable social-card source"},
        {"id": "hero-visual", "name": "hero-visual.svg", "type": "hero", "required": True, "output": asset_path(namespace, "hero-visual.svg"), "reason": "first viewport brand signal"},
        {"id": "pattern", "name": "pattern.svg", "type": "texture", "required": True, "output": asset_path(namespace, "pattern.svg"), "reason": "section and panel texture"},
        {"id": "empty-state", "name": "empty-state.svg", "type": "ui-illustration", "required": False, "output": asset_path(namespace, "empty-state.svg"), "reason": "consistent UI empty/error state illustration"},
    ]
    intents = set(context.get("inferred_intents", []))
    media = set(context.get("media_needs", []))
    if "commerce" in intents:
        assets += [
            {"id": "product-placeholder", "name": "product-placeholder.svg", "type": "commerce", "required": False, "output": asset_path(namespace, "product-placeholder.svg"), "reason": "product-card fallback imagery"},
            {"id": "checkout-trust-badge", "name": "checkout-trust-badge.svg", "type": "commerce", "required": False, "output": asset_path(namespace, "checkout-trust-badge.svg"), "reason": "checkout/trust visual language"},
        ]
    if "editorial/docs" in intents:
        assets += [
            {"id": "article-cover", "name": "article-cover.svg", "type": "editorial", "required": False, "output": asset_path(namespace, "article-cover.svg"), "reason": "blog/docs cover placeholder"},
        ]
    if "dashboard" in intents:
        assets += [
            {"id": "chart-texture", "name": "chart-texture.svg", "type": "dashboard", "required": False, "output": asset_path(namespace, "chart-texture.svg"), "reason": "data-panel background and report visuals"},
        ]
    if "2d runtime" in media:
        assets += [
            {"id": "sprite-style-guide", "name": "sprite-style-guide.svg", "type": "2d", "required": False, "output": asset_path(namespace, "sprite-style-guide.svg"), "reason": "2D asset direction placeholder"},
        ]
    if "3d" in media:
        assets += [
            {"id": "model-placeholder", "name": "model-placeholder.svg", "type": "3d", "required": False, "output": asset_path(namespace, "model-placeholder.svg"), "reason": "3D hero/model fallback while GLB is produced"},
        ]
    if "video" in media:
        assets += [
            {"id": "video-poster", "name": "video-poster.svg", "type": "video", "required": False, "output": asset_path(namespace, "video-poster.svg"), "reason": "video poster fallback"},
        ]
    return assets


def build_illustration_plan(context: dict[str, Any], design_dna: dict[str, str], style_selection: dict[str, Any], namespace: str) -> dict[str, Any]:
    intents = context.get("inferred_intents", ["general website"])
    terms = context.get("top_terms", [])
    primary_intent = intents[0] if intents else "general website"
    subject_terms = terms[:8] or ["signal", "system", "people", "place"]
    style_mode = style_selection["style_mode"]
    style = STYLE_MODES[style_mode]
    return {
        "premise": f"An original {design_dna['archetype']} illustration system for a {primary_intent} site.",
        "style_selection": style_selection,
        "style_mode": style_mode,
        "style_label": style["label"],
        "style_prompt": style["prompt"],
        "local_renderer": style["local"],
        "subject_matter": subject_terms,
        "composition_grammar": design_dna["layout_grammar"],
        "shape_language": f"{design_dna['mark_logic']} translated into layered geometric scenes",
        "line_language": "confident thin-to-medium lines with selective filled masses",
        "texture_treatment": design_dna["texture"],
        "palette_rules": "Use brand base, surface, accent, accent-alt, muted, and one tonal tint only.",
        "people_rules": "Include people only when the site context supports it; represent them with dignity and specificity, never as decorative diversity filler.",
        "accessibility_constraints": "No important text baked into raster images; maintain contrast and provide alt text.",
        "do_not_use": [
            "generic SaaS blob people",
            "random floating shapes without metaphor",
            "copied famous artist styles",
            "trademarked characters or brand marks",
            "unreadable AI-generated text",
            "one-off illustration styles that drift between sections",
        ],
        "shots": [
            {
                "id": "hero-illustration",
                "output": asset_path(namespace, "illustrations", "hero-illustration.svg"),
                "job": "First-viewport brand world and visual hook.",
                "composition": "large editorial image with one unmistakable subject, asymmetric negative space, and brand mark logic embedded in the scene",
            },
            {
                "id": "spot-illustration-01",
                "output": asset_path(namespace, "illustrations", "spot-illustration-01.svg"),
                "job": "Feature or proof-point illustration.",
                "composition": "compact spot image with strong silhouette and one product/context detail",
            },
            {
                "id": "process-illustration",
                "output": asset_path(namespace, "illustrations", "process-illustration.svg"),
                "job": "Explains process, system, or transformation.",
                "composition": "beautiful system/process image with layered path, nodes, and before/after tension",
            },
            {
                "id": "empty-state-illustration",
                "output": asset_path(namespace, "illustrations", "empty-state-illustration.svg"),
                "job": "Empty, loading, or error state with brand warmth.",
                "composition": "small quiet scene that reassures without becoming cute filler",
            },
            {
                "id": "social-illustration",
                "output": asset_path(namespace, "illustrations", "social-illustration.svg"),
                "job": "Editorial/social visual for previews and launch content.",
                "composition": "poster-like editorial crop with high contrast and social preview readability",
            },
        ],
        "editorial_quality_rules": [
            "one strong visual idea per image",
            "foreground/midground/background depth",
            "intentional crop, not centered default composition",
            "brand palette plus one controlled tonal tint",
            "no unreadable text baked into the image",
            "subject matter must come from site context terms",
            "each image must feel related but not cloned",
        ],
    }


def select_media_depth(context: dict[str, Any], requested: str) -> str:
    requested = requested.strip().lower()
    if requested in {"light", "standard", "heavy", "cinematic"}:
        return requested
    intents = set(context.get("inferred_intents", []))
    media = set(context.get("media_needs", []))
    if "game" in intents or {"3d", "video", "audio", "2d runtime"} & media:
        return "heavy"
    if "portfolio/studio" in intents or "commerce" in intents:
        return "standard"
    return "light"


def build_media_plan(context: dict[str, Any], stack: dict[str, Any], design_dna: dict[str, str], illustration_plan: dict[str, Any], depth: str, namespace: str) -> dict[str, Any]:
    intents = context.get("inferred_intents", [])
    media = set(context.get("media_needs", []))
    animation_level = {
        "light": "micro-interactions and tasteful reveal classes",
        "standard": "section reveals, hover physics, media poster states, and reduced-motion fallbacks",
        "heavy": "scroll scenes, 2D/3D stage scaffolds, video storyboards, and audio cue manifests",
        "cinematic": "full motion system with video-ready storyboard, 3D scene spec, audio bed, and strict QA receipts",
    }[depth]
    plan: dict[str, Any] = {
        "depth": depth,
        "animation": {
            "level": animation_level,
            "css_classes": ["auntie-kit-reveal", "auntie-kit-float", "auntie-kit-media-stage"],
            "reduced_motion": "All generated motion must have a static equivalent.",
        },
        "video": {
            "enabled": depth in {"standard", "heavy", "cinematic"} or "video" in media,
            "tooling": "HyperFrames or Remotion when available; otherwise storyboard and poster assets.",
            "outputs": [
                asset_path(namespace, "media", "video-poster.svg"),
                asset_path(namespace, "media", "video-storyboard.svg"),
                f"{DOCS_OUT_DIR}/prompts/video-concept.prompt.md",
            ],
        },
        "three_d": {
            "enabled": depth in {"heavy", "cinematic"} or "3d" in media,
            "tooling": "Three.js/React Three Fiber or GLB pipeline when project supports it.",
            "outputs": [
                asset_path(namespace, "media", "3d-scene-spec.json"),
                asset_path(namespace, "media", "3d-poster.svg"),
                "src/components/auntie-kit/BrandMediaStage.tsx",
            ],
        },
        "two_d": {
            "enabled": depth in {"heavy", "cinematic"} or "2d runtime" in media or "game" in intents,
            "tooling": "SVG spritesheet/style guide locally; sprite pipeline for runtime sheets when needed.",
            "outputs": [
                asset_path(namespace, "media", "sprite-style-guide.svg"),
                asset_path(namespace, "media", "spritesheet-contact.svg"),
                f"{DOCS_OUT_DIR}/prompts/two-d-animation.prompt.md",
            ],
        },
        "audio": {
            "enabled": depth in {"heavy", "cinematic"} or "audio" in media or "game" in intents,
            "tooling": "Local WAV stinger plus prompt/spec for richer music/SFX provider.",
            "outputs": [
                asset_path(namespace, "media", "brand-stinger.wav"),
                asset_path(namespace, "media", "sfx-manifest.json"),
                f"{DOCS_OUT_DIR}/prompts/audio-sfx.prompt.md",
            ],
        },
        "style_carryover": {
            "style_mode": illustration_plan["style_mode"],
            "style_prompt": illustration_plan["style_prompt"],
            "motion_language": design_dna["motion_language"],
        },
    }
    return plan


def build_brand(args: argparse.Namespace, root: Path, files: list[Path]) -> dict[str, Any]:
    stack = detect_stack(root, files)
    context = analyze_project_context(root, files, stack)
    brand_inference = infer_brand_name(root, files, stack, args.brand_name)
    context["brand_inference"] = brand_inference
    brand_name = brand_inference["selected"]
    asset_namespace = slugify(brand_name)
    key = "|".join(
        [
            brand_name,
            args.category or "",
            args.vibe or "",
            args.metaphor or "",
            "|".join(context["top_terms"][:12]),
            "|".join(context["inferred_intents"]),
            "|".join(context["audience_signals"]),
        ]
    )
    palette = stable_pick(PALETTES, key)
    type_pair = stable_pick(TYPE_PAIRS, key + "|type")
    design_dna = select_design_dna(context, key)
    style_selection = build_style_selection(context, args.style_mode, key)
    illustration_plan = build_illustration_plan(context, design_dna, style_selection, asset_namespace)
    media_depth = select_media_depth(context, args.media_depth)
    media_plan = build_media_plan(context, stack, design_dna, illustration_plan, media_depth, asset_namespace)
    category = args.category or context["inferred_intents"][0]
    audience = args.audience or "high-intent visitors and returning users"
    vibe = args.vibe or f"{design_dna['archetype']}, {design_dna['media_language']}"
    metaphor = args.metaphor or f"{design_dna['mark_logic']} shaped by {', '.join(context['top_terms'][:5]) or 'the site context'}"
    generated_at = dt.datetime.now().isoformat(timespec="seconds")
    run_id = f"brand-auntie-ai-{dt.datetime.now().strftime('%Y%m%d-%H%M%S')}"
    target_files = choose_targets(root, files)
    asset_dirs = find_asset_dirs(root, files)
    asset_plan = build_asset_plan(context, stack, asset_namespace)
    artifact_root = "."
    roles = [
        {
            "id": "creative-director",
            "role": "Executive Creative Director",
            "skill_lenses": ["brandkit", "high-end-visual-design", "gpt-taste"],
            "owns": "quality bar, visual distinctiveness, taste pass A, and final direction",
            "write_scope": "docs/brand/auntie-ai/workers/creative-director/",
            "contribution_file": "docs/brand/auntie-ai/workers/creative-director/notes.md",
            "handoff_file": "docs/brand/auntie-ai/workers/creative-director/handoff.md",
            "status": "pending",
        },
        {
            "id": "brand-strategist",
            "role": "Brand Strategist",
            "skill_lenses": ["brandkit", "identity-aware review skills", "provenance/memory-safety review"],
            "owns": "positioning, audience, promise, metaphor, voice, avoid list, and provenance",
            "write_scope": "docs/brand/auntie-ai/workers/brand-strategist/",
            "contribution_file": "docs/brand/auntie-ai/workers/brand-strategist/notes.md",
            "handoff_file": "docs/brand/auntie-ai/workers/brand-strategist/handoff.md",
            "status": "pending",
        },
        {
            "id": "asset-director",
            "role": "Illustrator And Asset Director",
            "skill_lenses": ["imagegen", "imagegen-frontend-web", "ai-game-art-pipeline", "sprite-pipeline", "web-3d-asset-pipeline"],
            "owns": "image world, logo direction, icon set, 2D, 3D, video, and prompt quality",
            "write_scope": "docs/brand/auntie-ai/workers/asset-director/",
            "contribution_file": "docs/brand/auntie-ai/workers/asset-director/notes.md",
            "handoff_file": "docs/brand/auntie-ai/workers/asset-director/handoff.md",
            "status": "pending",
        },
        {
            "id": "ui-systems-designer",
            "role": "UI Systems Designer",
            "skill_lenses": ["design-taste-frontend", "ui-ux-pro-max", "redesign-existing-projects"],
            "owns": "tokens, components, responsive layout, theme architecture, and interaction states",
            "write_scope": "docs/brand/auntie-ai/workers/ui-systems-designer/",
            "contribution_file": "docs/brand/auntie-ai/workers/ui-systems-designer/notes.md",
            "handoff_file": "docs/brand/auntie-ai/workers/ui-systems-designer/handoff.md",
            "status": "pending",
        },
        {
            "id": "ux-editor",
            "role": "UX Editor",
            "skill_lenses": ["ui-ux-pro-max", "identity-aware review skills", "accessibility review"],
            "owns": "flow, copy hierarchy, forms, privacy, accessibility, conversion, and cognitive load",
            "write_scope": "docs/brand/auntie-ai/workers/ux-editor/",
            "contribution_file": "docs/brand/auntie-ai/workers/ux-editor/notes.md",
            "handoff_file": "docs/brand/auntie-ai/workers/ux-editor/handoff.md",
            "status": "pending",
        },
        {
            "id": "motion-media-director",
            "role": "Motion And Media Director",
            "skill_lenses": ["HyperFrames", "Remotion", "GSAP", "Three.js"],
            "owns": "motion intent, reduced-motion behavior, video, 3D, and media feasibility",
            "write_scope": "docs/brand/auntie-ai/workers/motion-media-director/",
            "contribution_file": "docs/brand/auntie-ai/workers/motion-media-director/notes.md",
            "handoff_file": "docs/brand/auntie-ai/workers/motion-media-director/handoff.md",
            "status": "pending",
        },
        {
            "id": "implementation-engineer",
            "role": "Implementation Engineer",
            "skill_lenses": ["frontend stack skills", "shadcn", "deployment plugins when needed"],
            "owns": "safe patches, disjoint implementation scopes, theme integration, and build verification",
            "write_scope": "assigned project files only after integration approval",
            "contribution_file": "docs/brand/auntie-ai/workers/implementation-engineer/notes.md",
            "handoff_file": "docs/brand/auntie-ai/workers/implementation-engineer/handoff.md",
            "status": "pending",
        },
        {
            "id": "qa-taste-reviewer",
            "role": "QA And Taste Reviewer",
            "skill_lenses": ["design-taste-frontend", "image-to-code", "Browser", "Playwright"],
            "owns": "taste pass B, screenshots, asset checks, responsive defects, and regression risk",
            "write_scope": "docs/brand/auntie-ai/workers/qa-taste-reviewer/ and QA receipts",
            "contribution_file": "docs/brand/auntie-ai/workers/qa-taste-reviewer/notes.md",
            "handoff_file": "docs/brand/auntie-ai/workers/qa-taste-reviewer/handoff.md",
            "status": "pending",
        },
    ]

    return {
        "artifact_system": {
            "schema_version": "1.0.0",
            "run_id": run_id,
            "generated_at": generated_at,
            "root": artifact_root,
            "output_dir": DOCS_OUT_DIR,
            "asset_namespace": asset_namespace,
            "mode": "dry_run",
            "created_files": [],
            "backups": [],
        },
        "generated_at": generated_at,
        "root": artifact_root,
        "tool": {
            "name": TOOL_NAME,
            "role": "universal brand-kit and asset-production office",
            "rule": "Auntie AI is the maker, not the target brand. Generated visuals must belong to the target brand.",
        },
        "asset_namespace": asset_namespace,
        "brand": {
            "name": brand_name,
            "category": category,
            "audience": audience,
            "vibe": vibe,
            "promise": args.promise or f"{brand_name} makes {category} feel clearer, more ownable, and easier to act on.",
            "core_metaphor": metaphor,
            "visual_tension": args.tension or "editorial authority plus operational clarity",
            "avoid": [
                "generic AI purple glow",
                "stock-template hero layouts",
                "fake luxury without product meaning",
                "default-white or default-male representation assumptions",
                "trademark imitation",
                "unreadable microtext in generated images",
            ],
        },
        "context": context,
        "design_dna": design_dna,
        "style_selection": style_selection,
        "illustration_plan": illustration_plan,
        "media_plan": media_plan,
        "stack": stack,
        "tokens": {
            "palette": palette,
            "typography": type_pair,
            "css_variables": {
                "--brand-base": palette["base"],
                "--brand-surface": palette["surface"],
                "--brand-surface-alt": palette["surface_alt"],
                "--brand-ink": palette["ink"],
                "--brand-muted": palette["muted"],
                "--brand-accent": args.accent or palette["accent"],
                "--brand-accent-alt": palette["accent_alt"],
                "--radius-brand-sm": "8px",
                "--radius-brand-md": "14px",
                "--radius-brand-lg": "24px",
                "--motion-brand-ease": "cubic-bezier(0.32, 0.72, 0, 1)",
            },
            "spacing": {
                "section_y": "clamp(4rem, 8vw, 9rem)",
                "page_x": "clamp(1rem, 4vw, 4rem)",
                "grid_gap": "clamp(1rem, 2.5vw, 2rem)",
            },
        },
        "art_direction": {
            "image_treatment": "warm documentary/editorial crops, clear subjects, subtle material texture, controlled contrast",
            "illustration": "reduced line systems, annotated diagrams, modular marks, no decorative filler",
            "iconography": "thin-line geometric icons with consistent stroke and optical balance",
            "motion": "measured reveal, tactile press states, restrained parallax, reduced-motion fallback",
            "two_d": "transparent-background props, clean silhouettes, contact sheets for curation when runtime use is needed",
            "three_d": "low-complexity GLB hero objects or product metaphors with readable silhouettes and mobile texture budgets",
            "video": "short brand loops, title cards, captions, and website-to-video capture for launch or pitch use",
        },
        "studio_loop": {
            "mode": "subagent office mode when the user explicitly asks for subagents/workers; otherwise serial skill-lens critique",
            "roles": roles,
            "passes": [
                "Pass 0: Intake and evidence",
                "Pass 1: Direction pitch with 2 to 3 options and scoring",
                "Pass 2: Brand system draft",
                "Pass 3: Cross-skill critique",
                "Pass 4: Taste pass A",
                "Pass 5: UI and UX pass",
                "Pass 6: Revision",
                "Pass 7: Taste pass B",
                "Pass 8: Production QA",
            ],
            "contribution_packet_fields": [
                "Role",
                "Skill lenses",
                "Verdict",
                "Top 3 contributions",
                "Implementation implications",
                "Risks",
                "Questions",
                "Files or artifacts affected",
                "Pass/fail checks",
            ],
        },
        "implementation": {
            "target_files": target_files,
            "asset_dirs": asset_dirs,
            "asset_plan": asset_plan,
            "recommended_output_dir": DOCS_OUT_DIR,
            "verification": [
                "run format/lint/build/test commands available in package.json",
                "open the app in browser and capture desktop/mobile screenshots",
                "check contrast, focus states, responsive layout, and asset loading",
                "confirm generated media has alt text or accessible fallback",
            ],
        },
        "implementation_tickets": [
            {
                "id": "ticket-001-theme-tokens",
                "title": "Install brand tokens and global theme",
                "owner": "implementation-engineer",
                "status": "todo",
                "target_files": target_files[:12],
                "dependencies": ["approved BRAND_SYSTEM.md"],
                "acceptance_criteria": ["centralized tokens exist", "old theme is recoverable", "contrast is checked"],
                "rollback_notes": "Restore backed-up theme files or revert the scoped patch.",
                "qa_required": True,
            },
            {
                "id": "ticket-002-shared-components",
                "title": "Apply brand language to shared navigation, buttons, cards, forms, and footer",
                "owner": "implementation-engineer",
                "status": "todo",
                "target_files": [item for item in target_files if "component" in item.lower() or "layout" in item.lower()][:12],
                "dependencies": ["ticket-001-theme-tokens"],
                "acceptance_criteria": ["shared components use tokens", "focus states exist", "mobile states are stable"],
                "rollback_notes": "Revert component-only patch.",
                "qa_required": True,
            },
            {
                "id": "ticket-003-assets",
                "title": "Generate or place approved brand assets",
                "owner": "asset-director",
                "status": "todo",
                "target_files": asset_dirs[:8],
                "dependencies": ["approved ASSET_PROMPTS.md"],
                "acceptance_criteria": ["assets have usage notes", "alt text or fallback exists", "source and export paths are tracked"],
                "rollback_notes": "Keep old assets until cleanup is approved.",
                "qa_required": True,
            },
        ],
        "qa_receipts": [
            {
                "id": "qa-001-build",
                "type": "build",
                "command": "",
                "result": "not_run",
                "evidence_files": [],
                "notes": "Run after implementation.",
                "checked_at": "",
            },
            {
                "id": "qa-002-browser",
                "type": "browser",
                "command": "",
                "result": "not_run",
                "evidence_files": [],
                "notes": "Capture desktop and mobile screenshots after implementation.",
                "checked_at": "",
            },
        ],
    }


def brand_board_prompt(kit: dict[str, Any]) -> str:
    brand = kit["brand"]
    palette = kit["tokens"]["palette"]
    typo = kit["tokens"]["typography"]
    dna = kit["design_dna"]
    context = kit["context"]
    return f"""Create a premium brand-kit overview image for "{brand['name']}".
Category: {brand['category']}.
Audience: {brand['audience']}.
Detected site intent: {', '.join(context['inferred_intents'])}.
Project context terms: {', '.join(context['top_terms'][:14])}.
Core metaphor: {brand['core_metaphor']}.
Visual tension: {brand['visual_tension']}.
Design DNA: {dna['archetype']}; {dna['layout_grammar']}; {dna['media_language']}; {dna['texture']}.
Palette: {palette['name']} with {palette['base']}, {palette['surface']}, {palette['accent']}, {palette['accent_alt']}.
Typography: {typo['display']} display, {typo['body']} body, {typo['mono']} mono.

Show a coherent identity system: logo direction, wordmark behavior, color swatches,
typography, UI components, image treatment, pattern/texture, and one website
application panel. The board should feel like a senior identity studio case
study: sparse, intentional, cinematic, readable, and ownable.

Avoid generic AI purple glow, copied famous marks, cluttered moodboards,
fake luxury, unreadable text, and random decorative assets."""


def section_prompt_template(kit: dict[str, Any]) -> str:
    brand = kit["brand"]
    dna = kit["design_dna"]
    return f"""Create one horizontal website section reference image for "{brand['name']}".
Section: [SECTION_NAME].
Job of section: [HOOK / PROOF / EXPLAIN / CONVERT / SUPPORT].
Brand promise: {brand['promise']}.
Core metaphor: {brand['core_metaphor']}.
Visual tension: {brand['visual_tension']}.
Design DNA: {dna['archetype']}; {dna['layout_grammar']}; {dna['media_language']}; {dna['motion_language']}.

Use the brand palette, typography, image treatment, component language, and
motion implications from the brand kit. Make the layout distinctive but
implementation-friendly. Do not combine multiple sections into one image."""


def render_brand_system(kit: dict[str, Any]) -> str:
    brand = kit["brand"]
    tokens = kit["tokens"]
    art = kit["art_direction"]
    context = kit["context"]
    dna = kit["design_dna"]
    illustration = kit["illustration_plan"]
    media_plan = kit["media_plan"]
    inference = context.get("brand_inference", {})
    inference_line = (
        f"{inference.get('selected', brand['name'])} via {inference.get('source', 'unknown')} "
        f"(confidence {inference.get('confidence', 'n/a')})"
    )

    def evidence_label(item: dict[str, Any]) -> str:
        file_part = f" in `{item['file']}`" if item.get("file") else ""
        return f"{item.get('source', 'unknown')}{file_part}"

    inference_evidence = "\n".join(
        f"- {candidate['name']} ({candidate['score']}): "
        + "; ".join(evidence_label(item) for item in candidate.get("evidence", [])[:2])
        for candidate in inference.get("candidates", [])[:5]
    ) or "- No inference candidates recorded."
    css_vars = "\n".join(f"  {k}: {v};" for k, v in tokens["css_variables"].items())
    targets = "\n".join(f"- `{item}`" for item in kit["implementation"]["target_files"][:40]) or "- No target files detected."
    assets = "\n".join(f"- `{item}`" for item in kit["implementation"]["asset_dirs"]) or "- No asset directories detected."
    asset_plan = "\n".join(
        f"- `{item['output']}` ({item['type']}): {item['reason']}"
        for item in kit["implementation"]["asset_plan"]
    )
    context_terms = ", ".join(context["top_terms"][:18]) or "none detected"
    headings = "\n".join(f"- {item}" for item in context["headings"][:12]) or "- No headings extracted."

    return f"""# Brand System: {brand['name']}

Generated: {kit['generated_at']}

## Brand Spine

- Category: {brand['category']}
- Audience: {brand['audience']}
- Promise: {brand['promise']}
- Core metaphor: {brand['core_metaphor']}
- Visual tension: {brand['visual_tension']}
- Vibe: {brand['vibe']}
- Brand inference: {inference_line}

### Brand Name Evidence

{inference_evidence}

## Site Context Signals

- Inferred intent: {', '.join(context['inferred_intents'])}
- Audience signals: {', '.join(context['audience_signals'])}
- Media needs: {', '.join(context['media_needs']) or 'none detected'}
- Top terms: {context_terms}
- Asset inventory: {context['asset_inventory']}

### Extracted Headings

{headings}

## Design DNA

- Archetype: {dna['archetype']}
- Layout grammar: {dna['layout_grammar']}
- Media language: {dna['media_language']}
- Motion language: {dna['motion_language']}
- Texture: {dna['texture']}
- Mark logic: {dna['mark_logic']}
- UI density: {dna['ui_density']}

## Illustration System

- Premise: {illustration['premise']}
- Style mode: {illustration['style_label']} (`{illustration['style_mode']}`)
- Style selection: {illustration['style_selection']['mode']}
- Style rationale: {illustration['style_selection']['rationale']}
- Style prompt: {illustration['style_prompt']}
- Subject matter: {', '.join(illustration['subject_matter'])}
- Composition grammar: {illustration['composition_grammar']}
- Shape language: {illustration['shape_language']}
- Texture treatment: {illustration['texture_treatment']}
- Quality rules: {', '.join(illustration['editorial_quality_rules'])}

## Media System

- Depth: {media_plan['depth']}
- Animation: {media_plan['animation']['level']}
- Video enabled: {media_plan['video']['enabled']} ({media_plan['video']['tooling']})
- 3D enabled: {media_plan['three_d']['enabled']} ({media_plan['three_d']['tooling']})
- 2D enabled: {media_plan['two_d']['enabled']} ({media_plan['two_d']['tooling']})
- Audio enabled: {media_plan['audio']['enabled']} ({media_plan['audio']['tooling']})

## Avoid

{chr(10).join(f"- {item}" for item in brand['avoid'])}

## Palette

- Name: {tokens['palette']['name']}
- Base: `{tokens['palette']['base']}`
- Surface: `{tokens['palette']['surface']}`
- Surface alt: `{tokens['palette']['surface_alt']}`
- Ink: `{tokens['palette']['ink']}`
- Muted: `{tokens['palette']['muted']}`
- Accent: `{tokens['css_variables']['--brand-accent']}`
- Accent alt: `{tokens['palette']['accent_alt']}`

```css
:root {{
{css_vars}
}}
```

## Typography

- Display: {tokens['typography']['display']}
- Body: {tokens['typography']['body']}
- Mono: {tokens['typography']['mono']}
- Logic: {tokens['typography']['logic']}

## UI Treatment

- Section spacing: {tokens['spacing']['section_y']}
- Page gutters: {tokens['spacing']['page_x']}
- Grid gap: {tokens['spacing']['grid_gap']}
- Surfaces: layered, tactile, restrained, with no generic card spam.
- Buttons: clear primary action, tactile press state, strong focus ring.
- Forms: visible labels, helper/error text, privacy-aware defaults.
- Navigation: brand-forward, compact, readable, and responsive.

## Asset Direction

- Image: {art['image_treatment']}
- Illustration: {art['illustration']}
- Iconography: {art['iconography']}
- Motion: {art['motion']}
- 2D: {art['two_d']}
- 3D: {art['three_d']}
- Video: {art['video']}

## Target Files

{targets}

## Existing Asset Dirs

{assets}

## Asset Plan

{asset_plan}
"""


def render_asset_prompts(kit: dict[str, Any]) -> str:
    illustration = kit["illustration_plan"]
    media_plan = kit["media_plan"]
    return f"""# Asset Prompts

## Brand Board

```text
{brand_board_prompt(kit)}
```

## Website Section Template

```text
{section_prompt_template(kit)}
```

## Icon Set

```text
Design a cohesive icon set for "{kit['brand']['name']}". Use thin-line
geometric icons, consistent optical stroke weight, rounded joins only where
the brand system supports it, and no generic stock symbols. Include icons for
the product's core actions, trust states, navigation, and empty states.
```

## 2D Runtime Asset

```text
Create transparent-background 2D runtime assets for "{kit['brand']['name']}".
Use clean silhouettes, readable forms at small sizes, numbered contact-sheet
output, and consistent lighting. Leave room for post-processing, anchors, and
compression.
```

## 3D Asset

```text
Create a lightweight 3D brand object for "{kit['brand']['name']}" based on the
core metaphor "{kit['brand']['core_metaphor']}". The object must have a clear
silhouette, simple material system, mobile-friendly texture budget, and export
target GLB/glTF.
```

## Video / Motion

```text
Create a short brand motion loop for "{kit['brand']['name']}". Use the visual
tension "{kit['brand']['visual_tension']}", the palette from the brand kit,
clear title-card typography, accessible captions when speech appears, and
motion that can be replicated in web UI.
```

## Editorial Illustration Suite

```text
Create an editorial-ready illustration suite for "{kit['brand']['name']}".
Style mode: {illustration['style_label']}.
Style language: {illustration['style_prompt']}.
Subject matter: {', '.join(illustration['subject_matter'])}.
Composition grammar: {illustration['composition_grammar']}.
Shape language: {illustration['shape_language']}.
Texture: {illustration['texture_treatment']}.

Create five related but not cloned images:
1. Hero illustration
2. Feature/proof spot illustration
3. Process/system illustration
4. Empty-state illustration
5. Social/editorial illustration

Quality bar: one strong visual idea per image, foreground/midground/background
depth, intentional crop, brand palette discipline, no unreadable text baked
into the image, no copied famous artists or studios, and no generic SaaS blobs.
```

## Video Concept

```text
Create a video/motion concept for "{kit['brand']['name']}".
Media depth: {media_plan['depth']}.
Style mode: {illustration['style_label']}.
Motion language: {kit['design_dna']['motion_language']}.
Use the brand metaphor "{kit['brand']['core_metaphor']}" and site context terms:
{', '.join(kit['context']['top_terms'][:12])}.

Output a 15-30 second sequence plan with title card, three visual beats,
caption-safe composition, loop point, poster frame, and reduced-motion fallback.
```

## 3D Scene / Object

```text
Create a 3D brand scene or object for "{kit['brand']['name']}".
Depth: {media_plan['depth']}.
Style mode: {illustration['style_label']}.
The 3D work should express: {kit['design_dna']['mark_logic']}.
Target: GLB/gltf or React Three Fiber scene. Keep silhouette readable, materials
purposeful, texture budget reasonable, and mobile fallback defined.
```

## Audio / SFX

```text
Create a small sonic identity for "{kit['brand']['name']}".
Mood: {kit['brand']['vibe']}.
Motion language: {kit['design_dna']['motion_language']}.
Output: 1 short brand stinger, 3 UI SFX cues, loop-safe notes, loudness guidance,
and accessibility notes for mute/reduced-motion equivalents.
```
"""


def render_implementation_map(kit: dict[str, Any]) -> str:
    stack = kit["stack"]
    frameworks = ", ".join(stack["frameworks"])
    styling = ", ".join(stack["styling"])
    media = ", ".join(stack["motion_and_media"]) or "none detected"
    targets = "\n".join(f"- `{item}`" for item in kit["implementation"]["target_files"]) or "- No target files detected."
    verification = "\n".join(f"- {item}" for item in kit["implementation"]["verification"])
    return f"""# Implementation Map

## Detected Stack

- Frameworks: {frameworks}
- Styling: {styling}
- Motion/media libraries: {media}
- Package manager: {stack['package_manager']}

## Target Files

{targets}

## Suggested Order

1. Add or update centralized CSS variables/theme tokens.
2. Update shared layout, navigation, footer, buttons, cards, and forms.
3. Apply page-level section treatments.
4. Add generated assets under a clearly named public/assets folder.
5. Verify desktop, mobile, contrast, focus, asset loading, and build health.

## Verification

{verification}

## Rollback Notes

- Generated brand docs live under `{DOCS_OUT_DIR}/`.
- Existing generated docs are backed up before replacement.
- Keep old production assets until the user approves cleanup.
"""


def render_illustration_system(kit: dict[str, Any]) -> str:
    illustration = kit["illustration_plan"]
    shots = "\n".join(
        f"- `{shot['id']}` -> `{shot['output']}`: {shot['job']} Composition: {shot['composition']}"
        for shot in illustration["shots"]
    )
    quality = "\n".join(f"- {item}" for item in illustration["editorial_quality_rules"])
    avoid = "\n".join(f"- {item}" for item in illustration["do_not_use"])
    return f"""# Illustration System

## Art Bible

- Premise: {illustration['premise']}
- Style mode: {illustration['style_label']} (`{illustration['style_mode']}`)
- Style selection: {illustration['style_selection']['mode']}
- Rationale: {illustration['style_selection']['rationale']}
- Style prompt: {illustration['style_prompt']}
- Subject matter: {', '.join(illustration['subject_matter'])}
- Composition grammar: {illustration['composition_grammar']}
- Shape language: {illustration['shape_language']}
- Line language: {illustration['line_language']}
- Texture treatment: {illustration['texture_treatment']}
- Palette rules: {illustration['palette_rules']}
- People rules: {illustration['people_rules']}
- Accessibility constraints: {illustration['accessibility_constraints']}

## Shot List

{shots}

## Editorial Quality Rules

{quality}

## Do Not Use

{avoid}
"""


def render_illustration_suite_prompt(kit: dict[str, Any]) -> str:
    illustration = kit["illustration_plan"]
    shots = "\n".join(
        f"{idx + 1}. {shot['id']}: {shot['job']} {shot['composition']}"
        for idx, shot in enumerate(illustration["shots"])
    )
    return f"""Create an editorial-ready illustration suite for "{kit['brand']['name']}".

Style mode: {illustration['style_label']}.
Visual style: {illustration['style_prompt']}.
Brand metaphor: {kit['brand']['core_metaphor']}.
Design DNA: {kit['design_dna']['archetype']}; {kit['design_dna']['layout_grammar']}; {kit['design_dna']['media_language']}.
Subject matter from site context: {', '.join(illustration['subject_matter'])}.
Palette: {kit['tokens']['palette']['name']} with {kit['tokens']['palette']['base']}, {kit['tokens']['palette']['surface']}, {kit['tokens']['palette']['accent']}, {kit['tokens']['palette']['accent_alt']}.

Shot list:
{shots}

The images must feel like one commissioned editorial system: coherent palette,
consistent visual language, different compositions, strong crops, foreground /
midground / background depth, no generic SaaS blobs, no unreadable generated
text, no imitation of named artists or studios, and no trademarked characters.
"""


def render_media_system(kit: dict[str, Any]) -> str:
    plan = kit["media_plan"]
    sections = []
    for key, title in [("animation", "Animation"), ("video", "Video"), ("three_d", "3D"), ("two_d", "2D"), ("audio", "Audio")]:
        value = plan[key]
        if key == "animation":
            sections.append(f"## {title}\n\n- Level: {value['level']}\n- Classes: {', '.join(value['css_classes'])}\n- Reduced motion: {value['reduced_motion']}\n")
        else:
            outputs = "\n".join(f"- `{item}`" for item in value["outputs"])
            sections.append(f"## {title}\n\n- Enabled: {value['enabled']}\n- Tooling: {value['tooling']}\n\n### Outputs\n\n{outputs}\n")
    return f"""# Media System

Depth: {plan['depth']}
Style mode: {plan['style_carryover']['style_mode']}
Motion language: {plan['style_carryover']['motion_language']}

{chr(10).join(sections)}
"""


def render_video_concept_prompt(kit: dict[str, Any]) -> str:
    return f"""Create a cinematic website video concept for "{kit['brand']['name']}".

Brand metaphor: {kit['brand']['core_metaphor']}.
Style mode: {kit['illustration_plan']['style_label']}.
Media depth: {kit['media_plan']['depth']}.
Context terms: {', '.join(kit['context']['top_terms'][:14])}.

Return a 15-30 second sequence with title card, 3-5 visual beats, camera/motion
language, caption-safe zones, poster frame, loop point, reduced-motion fallback,
and output targets for HyperFrames or Remotion.
"""


def render_audio_sfx_prompt(kit: dict[str, Any]) -> str:
    return f"""Create an original sonic identity for "{kit['brand']['name']}".

Vibe: {kit['brand']['vibe']}.
Motion language: {kit['design_dna']['motion_language']}.
Context terms: {', '.join(kit['context']['top_terms'][:12])}.

Create one 1-2 second brand stinger, hover cue, success cue, warning/error cue,
and ambient loop concept if appropriate. Include loudness notes, mute behavior,
and file naming.
"""


def render_two_d_animation_prompt(kit: dict[str, Any]) -> str:
    return f"""Create a 2D animation and sprite direction pack for "{kit['brand']['name']}".

Style mode: {kit['illustration_plan']['style_label']}.
Subject matter: {', '.join(kit['illustration_plan']['subject_matter'])}.

Use clean silhouettes, numbered contact sheets, transparent backgrounds, anchor
points, frame timing, and mobile texture limits. Avoid style drift.
"""


def render_studio_loop(kit: dict[str, Any]) -> str:
    studio = kit["studio_loop"]
    roles = "\n\n".join(
        [
            f"### {item['role']}\n\n"
            f"- Worker id: `{item['id']}`\n"
            f"- Skill lenses: {', '.join(item['skill_lenses'])}\n"
            f"- Owns: {item['owns']}\n"
            f"- Contribution file: `{item['contribution_file']}`\n"
            f"- Write scope: {item['write_scope']}"
            for item in studio["roles"]
        ]
    )
    passes = "\n".join(f"{idx + 1}. {item}" for idx, item in enumerate(studio["passes"]))
    return f"""# Studio Loop

Mode: {studio['mode']}

## Roles

{roles}

## Pass Sequence

{passes}

## Critique Format

```text
Role:
Scope:
Inputs read:
Artifacts produced:
Verdict: approve / revise / escalate
Required change:
Files or artifacts affected:
Conflicts or dependencies:
Confidence:
```

## Integration Rule

Subagents contribute packets. The main agent integrates. Implementation workers
only edit files after the contribution board and integration plan agree on
ownership boundaries.

## Exit Criteria

- Brand spine, UI tokens, art direction, and implementation map agree.
- Taste pass A and taste pass B have no unresolved high-impact issues.
- UI/UX pass covers first viewport, repeated components, forms, mobile, focus,
  contrast, and readable text.
- Image/video/2D/3D prompts share one visual world.
- Verification receipts are recorded or blockers are explicit.
"""


def render_critique_log(kit: dict[str, Any]) -> str:
    brand = kit["brand"]
    rows = [
        (role["role"], " + ".join(role["skill_lenses"][:2]), role["status"], f"Awaiting contribution in `{role['contribution_file']}`.")
        for role in kit["studio_loop"]["roles"]
    ]
    table = "\n".join(
        f"| {role} | {lens} | {status} | {note} |" for role, lens, status, note in rows
    )
    return f"""# Critique Log

Brand: {brand['name']}
Generated: {kit['generated_at']}

| Role | Skill Lens | Status | Note |
|---|---|---|---|
{table}

## Revision Notes

- Add critique findings here as the studio loop runs.
- Each finding should name the artifact or file affected.
- Mark items approved, revised, or escalated.
"""


def render_readme(kit: dict[str, Any]) -> str:
    brand = kit["brand"]
    return f"""# Auntie AI Brand Office

Target brand: {brand['name']}
Run: {kit['artifact_system']['run_id']}

This folder is the design-office workspace for a whole-site brand pass. Auntie
AI is the production tool; the visible assets and UI direction belong to the
target brand.

## Canonical Files

- `manifest.json` indexes the office artifacts.
- `brand-kit.json` is the machine-readable brand state.
- `BRAND_SYSTEM.md` is the readable source of truth.
- `TEAM_BRIEF.md` is the shared brief for all workers.
- `CONTRIBUTION_BOARD.md` tracks worker lanes and ownership.
- `INTEGRATION_PLAN.md` resolves conflicts before implementation.

## Rule

Workers contribute into their own lanes. The main Codex agent integrates their
packets, records decisions, and only then assigns implementation work with
disjoint file ownership.
"""


def render_manifest(kit: dict[str, Any]) -> dict[str, Any]:
    return {
        "artifact_system": kit["artifact_system"],
        "brand": kit["brand"],
        "context": kit["context"],
        "design_dna": kit["design_dna"],
        "style_selection": kit["style_selection"],
        "illustration_plan": kit["illustration_plan"],
        "media_plan": kit["media_plan"],
        "stack": kit["stack"],
        "workers": kit["studio_loop"]["roles"],
        "asset_plan": kit["implementation"]["asset_plan"],
        "implementation_tickets": kit["implementation_tickets"],
        "implementation_applied": kit.get("implementation_applied", {}),
        "qa_receipts": kit["qa_receipts"],
        "canonical_files": {
            "readable_brand_system": "BRAND_SYSTEM.md",
            "machine_brand_state": "brand-kit.json",
            "team_brief": "TEAM_BRIEF.md",
            "contribution_board": "CONTRIBUTION_BOARD.md",
            "integration_plan": "INTEGRATION_PLAN.md",
            "critique_log": "logs/CRITIQUE_LOG.md",
            "decision_log": "logs/DECISION_LOG.md",
        },
    }


def render_team_brief(kit: dict[str, Any]) -> str:
    brand = kit["brand"]
    context = kit["context"]
    dna = kit["design_dna"]
    inference = context.get("brand_inference", {})
    targets = "\n".join(f"- `{item}`" for item in kit["implementation"]["target_files"][:50]) or "- No target files detected."
    asset_plan = "\n".join(f"- `{item['output']}`: {item['reason']}" for item in kit["implementation"]["asset_plan"])
    return f"""# Team Brief

## Shared Source Of Truth

- Brand: {brand['name']}
- Category: {brand['category']}
- Audience: {brand['audience']}
- Promise: {brand['promise']}
- Core metaphor: {brand['core_metaphor']}
- Visual tension: {brand['visual_tension']}
- Brand inference: {inference.get('selected', brand['name'])} via {inference.get('source', 'unknown')} (confidence {inference.get('confidence', 'n/a')})
- Inferred intent: {', '.join(context['inferred_intents'])}
- Audience signals: {', '.join(context['audience_signals'])}
- Top context terms: {', '.join(context['top_terms'][:16])}

## Design DNA

- Archetype: {dna['archetype']}
- Layout grammar: {dna['layout_grammar']}
- Media language: {dna['media_language']}
- Motion language: {dna['motion_language']}
- Texture: {dna['texture']}
- Mark logic: {dna['mark_logic']}
- UI density: {dna['ui_density']}

## Worker Rules

- Read this file, `BRAND_SYSTEM.md`, `IMPLEMENTATION_MAP.md`, and your worker
  brief before contributing.
- Do not edit implementation files during critique office mode.
- Return a contribution packet in your worker `notes.md`.
- Name conflicts and dependencies instead of quietly overriding another role.
- Implementation happens only after integration approval.

## Target Files Detected

{targets}

## Asset Plan

{asset_plan}
"""


def render_contribution_board(kit: dict[str, Any]) -> str:
    rows = "\n".join(
        f"| {role['id']} | {role['role']} | {role['status']} | `{role['contribution_file']}` | {role['write_scope']} |"
        for role in kit["studio_loop"]["roles"]
    )
    return f"""# Contribution Board

| Worker | Role | Status | Contribution | Scope |
|---|---|---|---|---|
{rows}

## Locks

Use this section to record file ownership before production workers edit code.

| Target | Owner | Status | Blocked By | Notes |
|---|---|---|---|---|
| theme/tokens | unassigned | open | approved brand system | |
| shared components | unassigned | open | theme/tokens | |
| page sections | unassigned | open | shared components | |
| assets | unassigned | open | approved prompts | |
| QA receipts | qa-taste-reviewer | open | implementation | |
"""


def render_integration_plan(kit: dict[str, Any]) -> str:
    tickets = "\n".join(
        f"- `{ticket['id']}`: {ticket['title']} ({ticket['status']})"
        for ticket in kit["implementation_tickets"]
    )
    return f"""# Integration Plan

## Merge Gates

1. Pass 0 intake is complete.
2. Worker contribution packets are received or explicitly waived.
3. Conflicts are listed and resolved here.
4. Accepted changes are converted into implementation tickets.
5. Implementation workers receive disjoint file ownership.
6. QA/Taste reviewer runs the final pass.

## Open Conflicts

- None recorded yet.

## Implementation Tickets

{tickets}

## Decision Rule

Resolve conflicts by brand spine first, user goal second, implementation risk
third. Record final calls in `logs/DECISION_LOG.md`.
"""


def render_worker_brief(kit: dict[str, Any], role: dict[str, Any]) -> str:
    brand = kit["brand"]
    dna = kit["design_dna"]
    context = kit["context"]
    inference = context.get("brand_inference", {})
    return f"""# Worker Brief: {role['role']}

Worker id: `{role['id']}`

## Shared Brand Spine

- Brand: {brand['name']}
- Category: {brand['category']}
- Audience: {brand['audience']}
- Promise: {brand['promise']}
- Core metaphor: {brand['core_metaphor']}
- Visual tension: {brand['visual_tension']}
- Brand inference: {inference.get('selected', brand['name'])} via {inference.get('source', 'unknown')}
- Inferred intent: {', '.join(context['inferred_intents'])}
- Audience signals: {', '.join(context['audience_signals'])}
- Design DNA: {dna['archetype']} / {dna['layout_grammar']} / {dna['media_language']}

## Your Lens

- Skill lenses: {', '.join(role['skill_lenses'])}
- Owns: {role['owns']}
- Write scope: {role['write_scope']}

## Instructions

- You are not alone in the codebase.
- Do not overwrite or revert work from other roles.
- During critique office mode, write recommendations only.
- During production office mode, edit only explicitly assigned files.
- Name blockers and conflicts clearly.
"""


def render_worker_notes(role: dict[str, Any]) -> str:
    return f"""# Notes: {role['role']}

Role:
Scope:
Inputs read:
Artifacts produced:
Verdict: pending
Required change:
Files or artifacts affected:
Conflicts or dependencies:
Confidence:

## Top Contributions

1.
2.
3.

## Risks

-

## Questions

-
"""


def render_worker_handoff(role: dict[str, Any]) -> str:
    return f"""# Handoff: {role['role']}

## Summary

Pending.

## Approved Contributions

-

## Deferred Items

-

## Implementation Implications

-
"""


def render_implementation_tickets(kit: dict[str, Any]) -> str:
    chunks = []
    for ticket in kit["implementation_tickets"]:
        targets = "\n".join(f"- `{item}`" for item in ticket["target_files"]) or "- To be assigned."
        criteria = "\n".join(f"- {item}" for item in ticket["acceptance_criteria"])
        chunks.append(
            f"""## {ticket['id']}: {ticket['title']}

- Owner: {ticket['owner']}
- Status: {ticket['status']}
- QA required: {ticket['qa_required']}

### Target Files

{targets}

### Acceptance Criteria

{criteria}

### Rollback

{ticket['rollback_notes']}
"""
        )
    return "# Implementation Tickets\n\n" + "\n".join(chunks)


def render_receipt(title: str, kit: dict[str, Any], body: str) -> str:
    return f"""# {title}

Run: {kit['artifact_system']['run_id']}
Generated: {kit['generated_at']}

{body}
"""


def render_implementation_receipt(kit: dict[str, Any]) -> str:
    applied = kit.get("implementation_applied") or {}
    if not applied:
        body = "Implementation has not run yet.\n"
    else:
        created = "\n".join(f"- `{item}`" for item in applied.get("created", [])) or "- None."
        modified = "\n".join(f"- `{item}`" for item in applied.get("modified", [])) or "- None."
        backups = "\n".join(f"- `{item}`" for item in applied.get("backups", [])) or "- None."
        notes = "\n".join(f"- {item}" for item in applied.get("notes", [])) or "- None."
        body = f"""Mode: {applied.get('mode', 'unknown')}

## Created

{created}

## Modified

{modified}

## Backups

{backups}

## Notes

{notes}
"""
    return render_receipt("Implementation Receipt", kit, body)


def detect_global_css(root: Path) -> Path | None:
    candidates = [
        root / "src" / "app" / "globals.css",
        root / "app" / "globals.css",
        root / "src" / "styles" / "globals.css",
        root / "styles" / "globals.css",
        root / "src" / "index.css",
        root / "src" / "main.css",
        root / "src" / "global.css",
    ]
    for path in candidates:
        if path.exists():
            return path
    css_files = [
        path
        for path in iter_project_files(root, 1000)
        if path.suffix.lower() == ".css" and "node_modules" not in path.parts
    ]
    return css_files[0] if css_files else None


def detect_component_dir(root: Path) -> Path:
    candidates = [
        root / "src" / "components",
        root / "components",
        root / "app" / "components",
    ]
    for path in candidates:
        if path.exists():
            return path
    return root / "src" / "components"


def detect_homepage(root: Path) -> Path | None:
    candidates = [
        root / "src" / "app" / "page.tsx",
        root / "src" / "app" / "page.jsx",
        root / "app" / "page.tsx",
        root / "app" / "page.jsx",
        root / "src" / "pages" / "index.tsx",
        root / "src" / "pages" / "index.jsx",
        root / "pages" / "index.tsx",
        root / "pages" / "index.jsx",
    ]
    for path in candidates:
        if path.exists():
            return path
    return None


def component_import_path(component_path: Path, target_file: Path) -> str:
    rel = os.path.relpath(component_path.with_suffix(""), start=target_file.parent)
    rel = rel.replace("\\", "/")
    if not rel.startswith("."):
        rel = "./" + rel
    return rel


def insert_brand_hero(homepage: Path, component_path: Path) -> tuple[str | None, str]:
    original = homepage.read_text(encoding="utf-8")
    if "BrandHero" in original or "auntie-kit-hero" in original:
        return None, "Homepage already references BrandHero; skipped insertion."
    if "<main" not in original:
        return None, "Homepage did not contain a <main> tag; skipped automatic insertion."
    import_line = f'import {{ BrandHero }} from "{component_import_path(component_path, homepage)}";\n'
    next_text = original
    if "from \"react\"" in next_text or "from 'react'" in next_text or next_text.lstrip().startswith("import "):
        next_text = import_line + next_text
    else:
        next_text = import_line + "\n" + next_text
    next_text = re.sub(r"(<main\b[^>]*>)", r"\1\n      <BrandHero />", next_text, count=1)
    return next_text, "Inserted BrandHero into detected homepage <main>."


def render_logo_svg(kit: dict[str, Any]) -> str:
    brand = html.escape(kit["brand"]["name"])
    colors = kit["tokens"]["css_variables"]
    dna = kit["design_dna"]
    base = colors["--brand-base"]
    surface = colors["--brand-surface"]
    accent = colors["--brand-accent"]
    alt = colors["--brand-accent-alt"]
    mark_title = html.escape(dna["mark_logic"])
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" role="img" aria-labelledby="title desc">
  <title id="title">{brand} mark</title>
  <desc id="desc">Abstract {mark_title} mark generated from the target site's context by Auntie AI.</desc>
  <rect width="512" height="512" rx="112" fill="{base}"/>
  <circle cx="256" cy="256" r="156" fill="{surface}" opacity="0.96"/>
  <path d="{mark_path(dna['mark_logic'], 0)}" fill="{accent}"/>
  <path d="{mark_path(dna['mark_logic'], 1)}" fill="{alt}" opacity="0.88"/>
  <path d="M180 188h152v30H180zM180 236h102v30H180z" fill="{base}" opacity="0.9"/>
</svg>
"""


def mark_path(mark_logic: str, layer: int) -> str:
    if "orbit" in mark_logic or "node" in mark_logic:
        return "M164 256a92 92 0 1 1 184 0 92 92 0 0 1-184 0Zm46 0a46 46 0 1 0 92 0 46 46 0 0 0-92 0Z" if layer == 0 else "M116 252c92-74 186-94 282-60 8 3 12 12 9 20s-12 12-20 9c-84-30-166-12-250 56-7 5-17 4-22-3s-4-16 1-22Z"
    if "document" in mark_logic or "fold" in mark_logic:
        return "M170 118h124l80 80v196H170V118Zm124 28v72h72" if layer == 0 else "M204 278h136v28H204zM204 328h92v28h-92z"
    if "window" in mark_logic or "frame" in mark_logic:
        return "M142 142h228v228H142V142Zm36 36v156h156V178H178Z" if layer == 0 else "M200 200h112v112H200z"
    if "protected" in mark_logic or "core" in mark_logic:
        return "M256 104l142 58v88c0 90-58 142-142 172-84-30-142-82-142-172v-88l142-58Z" if layer == 0 else "M214 248a42 42 0 1 0 84 0 42 42 0 0 0-84 0Z"
    if "table" in mark_logic or "grid" in mark_logic:
        return "M132 150h248v212H132V150Zm34 34v58h76v-58h-76Zm104 0v58h76v-58h-76Zm-104 86v58h76v-58h-76Zm104 0v58h76v-58h-76Z" if layer == 0 else "M118 384h276v32H118z"
    return "M164 280c58-96 126-144 204-144-28 42-38 86-30 132 8 43 30 79 66 108-96 0-176-32-240-96Z" if layer == 0 else "M174 318c54-30 108-44 162-42 22 1 43 5 62 12-28 30-69 52-122 66-41 11-82 11-122 0 4-13 11-25 20-36Z"


def render_wordmark_svg(kit: dict[str, Any]) -> str:
    brand = html.escape(kit["brand"]["name"])
    colors = kit["tokens"]["css_variables"]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 240" role="img" aria-labelledby="title desc">
  <title id="title">{brand} wordmark</title>
  <desc id="desc">Generated wordmark lockup for the brand system.</desc>
  <rect width="960" height="240" rx="40" fill="{colors['--brand-surface']}"/>
  <g transform="translate(48 48)">
    <rect width="144" height="144" rx="36" fill="{colors['--brand-base']}"/>
    <path d="M42 88c22-40 50-62 86-68-10 20-14 40-10 60 4 18 14 34 30 48-42 0-78-14-106-40Z" fill="{colors['--brand-accent']}"/>
    <path d="M43 101c28-14 55-20 82-18-14 13-32 22-56 28-10 2-19 3-28 2 0-4 1-8 2-12Z" fill="{colors['--brand-accent-alt']}"/>
  </g>
  <text x="232" y="128" fill="{colors['--brand-ink']}" font-family="Arial, sans-serif" font-size="58" font-weight="700" letter-spacing="0">{brand}</text>
  <text x="236" y="166" fill="{colors['--brand-muted']}" font-family="Arial, sans-serif" font-size="22" letter-spacing="4">BRAND SYSTEM</text>
</svg>
"""


def render_pattern_svg(kit: dict[str, Any]) -> str:
    colors = kit["tokens"]["css_variables"]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 800" preserveAspectRatio="none">
  <rect width="1200" height="800" fill="{colors['--brand-surface']}"/>
  <g opacity="0.32" stroke="{colors['--brand-base']}" stroke-width="1">
    <path d="M0 120H1200M0 280H1200M0 440H1200M0 600H1200"/>
    <path d="M160 0V800M360 0V800M640 0V800M920 0V800"/>
  </g>
  <g fill="{colors['--brand-accent']}" opacity="0.16">
    <circle cx="180" cy="160" r="70"/>
    <circle cx="990" cy="300" r="110"/>
    <circle cx="610" cy="620" r="150"/>
  </g>
  <path d="M90 580c210-220 438-330 684-330 138 0 250 34 336 102" fill="none" stroke="{colors['--brand-accent-alt']}" stroke-width="18" stroke-linecap="round" opacity="0.42"/>
</svg>
"""


def render_social_card_svg(kit: dict[str, Any]) -> str:
    brand = html.escape(kit["brand"]["name"])
    promise = html.escape(kit["brand"]["promise"])
    label = html.escape(kit["brand"]["category"].upper()[:40])
    colors = kit["tokens"]["css_variables"]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630" role="img" aria-labelledby="title desc">
  <title id="title">{brand} social card</title>
  <desc id="desc">Generated social preview card for the brand.</desc>
  <rect width="1200" height="630" fill="{colors['--brand-base']}"/>
  <circle cx="1020" cy="110" r="230" fill="{colors['--brand-accent']}" opacity="0.28"/>
  <circle cx="170" cy="550" r="190" fill="{colors['--brand-accent-alt']}" opacity="0.18"/>
  <rect x="72" y="72" width="1056" height="486" rx="44" fill="{colors['--brand-surface']}" opacity="0.96"/>
  <text x="112" y="186" fill="{colors['--brand-muted']}" font-family="Arial, sans-serif" font-size="28" letter-spacing="5">{label}</text>
  <text x="112" y="292" fill="{colors['--brand-ink']}" font-family="Arial, sans-serif" font-size="76" font-weight="800">{brand}</text>
  <foreignObject x="112" y="326" width="840" height="120">
    <div xmlns="http://www.w3.org/1999/xhtml" style="font: 30px Arial, sans-serif; color: {colors['--brand-muted']}; line-height: 1.25;">{promise}</div>
  </foreignObject>
  <rect x="956" y="372" width="112" height="112" rx="28" fill="{colors['--brand-base']}"/>
  <path d="M986 438c23-39 51-60 84-64-8 19-10 37-6 54 4 16 13 31 28 44-43-1-78-12-106-34Z" fill="{colors['--brand-accent']}"/>
</svg>
"""


def render_hero_visual_svg(kit: dict[str, Any]) -> str:
    brand = html.escape(kit["brand"]["name"])
    dna = kit["design_dna"]
    colors = kit["tokens"]["css_variables"]
    terms = kit["context"]["top_terms"][:6]
    labels = "".join(
        f'<text x="{110 + (idx % 3) * 280}" y="{560 + (idx // 3) * 58}" fill="{colors["--brand-muted"]}" font-family="Arial, sans-serif" font-size="24">{html.escape(term)}</text>'
        for idx, term in enumerate(terms)
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 760" role="img" aria-labelledby="title desc">
  <title id="title">{brand} hero visual</title>
  <desc id="desc">Project-specific hero visual using {html.escape(dna['archetype'])} and {html.escape(dna['layout_grammar'])}.</desc>
  <rect width="1200" height="760" fill="{colors['--brand-surface']}"/>
  <path d="M0 580C220 420 370 380 560 418c160 32 256 8 382-104 76-68 156-102 258-104v550H0Z" fill="{colors['--brand-surface-alt']}"/>
  <circle cx="900" cy="180" r="180" fill="{colors['--brand-accent']}" opacity="0.18"/>
  <rect x="92" y="92" width="410" height="300" rx="38" fill="{colors['--brand-base']}"/>
  <path d="{mark_path(dna['mark_logic'], 0)}" transform="translate(68 44) scale(.78)" fill="{colors['--brand-accent']}"/>
  <rect x="570" y="128" width="520" height="72" rx="36" fill="{colors['--brand-base']}" opacity="0.92"/>
  <rect x="570" y="236" width="370" height="42" rx="21" fill="{colors['--brand-accent-alt']}" opacity="0.78"/>
  <rect x="570" y="312" width="462" height="42" rx="21" fill="{colors['--brand-muted']}" opacity="0.32"/>
  <rect x="94" y="484" width="1008" height="170" rx="34" fill="{colors['--brand-surface']}" opacity="0.88"/>
  {labels}
</svg>
"""


def render_editorial_illustration_svg(kit: dict[str, Any], shot: dict[str, str], index: int) -> str:
    brand = html.escape(kit["brand"]["name"])
    illustration = kit["illustration_plan"]
    dna = kit["design_dna"]
    colors = kit["tokens"]["css_variables"]
    style_mode = illustration["style_mode"]
    title = html.escape(shot["id"].replace("-", " ").title())
    terms = illustration["subject_matter"]
    term_a = html.escape(terms[index % len(terms)] if terms else "signal")
    term_b = html.escape(terms[(index + 2) % len(terms)] if terms else "system")
    if style_mode in {"anime", "comic-graphic", "storybook"}:
        figure = f"""
  <path d="M360 410c20-86 70-138 150-154 80 16 130 68 150 154" fill="{colors['--brand-accent']}" opacity="0.9"/>
  <circle cx="510" cy="212" r="64" fill="{colors['--brand-surface']}"/>
  <path d="M456 220c40-50 94-54 140-12-18-62-92-94-146-46-18 16-28 36-30 60 12 2 24 1 36-2Z" fill="{colors['--brand-base']}"/>
  <path d="M450 304c44 36 88 36 132 0" fill="none" stroke="{colors['--brand-base']}" stroke-width="12" stroke-linecap="round"/>"""
    elif style_mode in {"3d-render", "clay-3d", "luxury-still-life", "photoreal"}:
        figure = f"""
  <ellipse cx="520" cy="420" rx="250" ry="58" fill="{colors['--brand-base']}" opacity="0.18"/>
  <rect x="360" y="160" width="320" height="240" rx="54" fill="{colors['--brand-accent']}" opacity="0.92"/>
  <circle cx="610" cy="160" r="92" fill="{colors['--brand-accent-alt']}" opacity="0.86"/>
  <rect x="300" y="276" width="190" height="146" rx="38" fill="{colors['--brand-surface']}" stroke="{colors['--brand-base']}" stroke-width="8"/>"""
    elif style_mode in {"diagrammatic", "brutalist-print"}:
        figure = f"""
  <path d="M230 210h220v120H230zM560 150h230v120H560zM506 390h260v118H506z" fill="none" stroke="{colors['--brand-base']}" stroke-width="10"/>
  <path d="M450 270c60 20 96 2 110-54M450 330c50 80 86 104 112 110" fill="none" stroke="{colors['--brand-accent']}" stroke-width="18" stroke-linecap="round"/>
  <circle cx="230" cy="210" r="34" fill="{colors['--brand-accent-alt']}"/>
  <circle cx="790" cy="508" r="34" fill="{colors['--brand-accent']}"/>"""
    elif style_mode == "collage":
        figure = f"""
  <path d="M260 160h360l-48 250H212z" fill="{colors['--brand-accent']}" opacity="0.9"/>
  <path d="M540 110l240 78-90 280-240-80z" fill="{colors['--brand-accent-alt']}" opacity="0.82"/>
  <rect x="330" y="248" width="310" height="190" rx="20" fill="{colors['--brand-surface']}"/>
  <path d="M250 500c160-80 324-88 492-24" fill="none" stroke="{colors['--brand-base']}" stroke-width="24"/>"""
    else:
        figure = f"""
  <path d="M250 420c80-172 190-258 330-258 100 0 178 34 234 102-112-10-196 18-252 84-52 62-156 86-312 72Z" fill="{colors['--brand-accent']}" opacity="0.9"/>
  <path d="M210 498c160-72 320-84 480-36" fill="none" stroke="{colors['--brand-accent-alt']}" stroke-width="28" stroke-linecap="round"/>
  <circle cx="668" cy="196" r="78" fill="{colors['--brand-surface']}" stroke="{colors['--brand-base']}" stroke-width="8"/>"""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 640" role="img" aria-labelledby="title desc">
  <title id="title">{brand} {title}</title>
  <desc id="desc">{html.escape(shot['job'])} Style mode: {html.escape(illustration['style_label'])}. Context: {term_a}, {term_b}.</desc>
  <rect width="960" height="640" fill="{colors['--brand-surface']}"/>
  <path d="M0 500c170-88 310-126 420-114 154 16 254-30 382-138 58-50 108-75 158-76v468H0Z" fill="{colors['--brand-surface-alt']}" opacity="0.78"/>
  <g opacity="0.28" stroke="{colors['--brand-base']}" stroke-width="1">
    <path d="M80 120H880M80 220H880M80 320H880M80 420H880"/>
    <path d="M160 80V560M330 80V560M560 80V560M790 80V560"/>
  </g>
  {figure}
  <text x="80" y="92" fill="{colors['--brand-muted']}" font-family="Arial, sans-serif" font-size="22" letter-spacing="4">{html.escape(style_mode.upper())}</text>
  <text x="80" y="564" fill="{colors['--brand-ink']}" font-family="Arial, sans-serif" font-size="42" font-weight="800">{term_a}</text>
  <text x="80" y="604" fill="{colors['--brand-muted']}" font-family="Arial, sans-serif" font-size="24">{term_b} / {html.escape(dna['mark_logic'])}</text>
</svg>
"""


def render_generic_asset_svg(kit: dict[str, Any], asset: dict[str, Any]) -> str:
    colors = kit["tokens"]["css_variables"]
    title = html.escape(asset["name"])
    reason = html.escape(asset["reason"])
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 540" role="img" aria-labelledby="title desc">
  <title id="title">{title}</title>
  <desc id="desc">{reason}</desc>
  <rect width="960" height="540" rx="40" fill="{colors['--brand-surface']}"/>
  <rect x="54" y="54" width="852" height="432" rx="34" fill="{colors['--brand-base']}" opacity="0.92"/>
  <path d="M120 384c150-132 306-198 468-198 90 0 170 18 240 54" fill="none" stroke="{colors['--brand-accent']}" stroke-width="30" stroke-linecap="round"/>
  <circle cx="240" cy="204" r="70" fill="{colors['--brand-accent-alt']}" opacity="0.82"/>
  <rect x="356" y="320" width="312" height="44" rx="22" fill="{colors['--brand-surface']}"/>
  <rect x="356" y="388" width="190" height="34" rx="17" fill="{colors['--brand-surface']}" opacity="0.7"/>
</svg>
"""


def hex_to_rgb(value: str) -> tuple[int, int, int]:
    value = value.strip().lstrip("#")
    if len(value) != 6:
        return (17, 23, 22)
    return tuple(int(value[i:i + 2], 16) for i in (0, 2, 4))


def png_chunk(kind: bytes, data: bytes) -> bytes:
    return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)


def make_brand_png(kit: dict[str, Any], width: int, height: int, variant: str = "icon") -> bytes:
    colors = kit["tokens"]["css_variables"]
    bg = hex_to_rgb(colors["--brand-base"] if variant == "icon" else colors["--brand-surface"])
    accent = hex_to_rgb(colors["--brand-accent"])
    alt = hex_to_rgb(colors["--brand-accent-alt"])
    surface = hex_to_rgb(colors["--brand-surface"])
    rows = []
    cx, cy = width // 2, height // 2
    radius = max(10, min(width, height) // 4)
    for y in range(height):
        row = bytearray([0])
        for x in range(width):
            r, g, b = bg
            dx, dy = x - cx, y - cy
            dist2 = dx * dx + dy * dy
            if variant != "icon" and (x + y) % 37 < 2:
                r, g, b = tuple((c * 9 + a) // 10 for c, a in zip((r, g, b), accent))
            if dist2 < radius * radius:
                r, g, b = surface if variant == "icon" else accent
            if abs((x - width * 0.28) - (y - height * 0.35)) < max(3, width // 42):
                r, g, b = accent
            if (x > width * 0.58 and y > height * 0.56 and (x - width * 0.70) ** 2 + (y - height * 0.68) ** 2 < (radius * 0.7) ** 2):
                r, g, b = alt
            row.extend([r, g, b, 255])
        rows.append(bytes(row))
    raw = b"".join(rows)
    return b"\x89PNG\r\n\x1a\n" + png_chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)) + png_chunk(b"IDAT", zlib.compress(raw, 9)) + png_chunk(b"IEND", b"")


def make_ico_from_png(png: bytes, width: int, height: int) -> bytes:
    directory = struct.pack("<HHH", 0, 1, 1)
    entry = struct.pack("<BBBBHHII", width if width < 256 else 0, height if height < 256 else 0, 0, 0, 1, 32, len(png), 6 + 16)
    return directory + entry + png


def make_brand_stinger_wav(kit: dict[str, Any]) -> bytes:
    base_freq = 220 + (sum(ord(c) for c in kit["brand"]["name"]) % 180)
    sample_rate = 44100
    duration = 1.35
    total = int(sample_rate * duration)
    buffer = io.BytesIO()
    with wave.open(buffer, "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(sample_rate)
        frames = bytearray()
        for i in range(total):
            t = i / sample_rate
            env = min(1.0, t / 0.08) * max(0.0, 1 - (t / duration) ** 1.8)
            tone = (
                math.sin(2 * math.pi * base_freq * t)
                + 0.45 * math.sin(2 * math.pi * base_freq * 1.5 * t)
                + 0.22 * math.sin(2 * math.pi * base_freq * 2.0 * t)
            )
            value = int(max(-1, min(1, tone * env * 0.32)) * 32767)
            frames.extend(struct.pack("<h", value))
        wav.writeframes(bytes(frames))
    return buffer.getvalue()


def render_video_storyboard_svg(kit: dict[str, Any]) -> str:
    colors = kit["tokens"]["css_variables"]
    beats = kit["context"]["top_terms"][:4] or ["signal", "build", "proof", "launch"]
    cards = []
    for i, beat in enumerate(beats):
        x = 70 + i * 270
        cards.append(f'<rect x="{x}" y="140" width="220" height="180" rx="24" fill="{colors["--brand-surface"]}"/><text x="{x + 24}" y="250" fill="{colors["--brand-ink"]}" font-family="Arial" font-size="26">{html.escape(beat)}</text>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 520">
  <rect width="1200" height="520" fill="{colors['--brand-base']}"/>
  <text x="70" y="80" fill="{colors['--brand-surface']}" font-family="Arial" font-size="42" font-weight="800">Motion storyboard</text>
  {''.join(cards)}
  <path d="M120 390H1080" stroke="{colors['--brand-accent-alt']}" stroke-width="12" stroke-linecap="round"/>
</svg>
"""


def render_brand_media_stage_component(kit: dict[str, Any]) -> str:
    return f"""export function BrandMediaStage() {{
  return (
    <section className="auntie-kit-media-stage auntie-kit-reveal" aria-label="{kit['brand']['name']} media stage">
      <img src="{asset_url(kit, 'illustrations', 'hero-illustration.svg')}" alt="{kit['brand']['name']} editorial illustration" />
    </section>
  );
}}
"""


def render_brand_css(kit: dict[str, Any]) -> str:
    tokens = kit["tokens"]
    css_vars = "\n".join(f"  {key}: {value};" for key, value in tokens["css_variables"].items())
    brand = kit["brand"]
    return f"""{CSS_BEGIN}
:root {{
{css_vars}
  --brand-page-x: {tokens['spacing']['page_x']};
  --brand-section-y: {tokens['spacing']['section_y']};
  --brand-grid-gap: {tokens['spacing']['grid_gap']};
}}

.auntie-kit-shell {{
  color: var(--brand-ink);
  background:
    radial-gradient(circle at top right, color-mix(in srgb, var(--brand-accent) 24%, transparent), transparent 34rem),
    linear-gradient(135deg, var(--brand-surface), var(--brand-surface-alt));
}}

.auntie-kit-hero {{
  min-height: min(760px, 100dvh);
  display: grid;
  grid-template-columns: minmax(0, 1.1fr) minmax(280px, 0.9fr);
  gap: var(--brand-grid-gap);
  align-items: center;
  padding: var(--brand-section-y) var(--brand-page-x);
  overflow: hidden;
}}

.auntie-kit-kicker {{
  color: var(--brand-accent);
  font: 700 0.78rem/1.1 ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  letter-spacing: 0.16em;
  text-transform: uppercase;
}}

.auntie-kit-title {{
  max-width: 12ch;
  margin: 1rem 0;
  color: var(--brand-ink);
  font-family: {tokens['typography']['display']}, {tokens['typography']['body']}, system-ui, sans-serif;
  font-size: clamp(3.25rem, 9vw, 7.75rem);
  line-height: 0.92;
  letter-spacing: 0;
}}

.auntie-kit-copy {{
  max-width: 58ch;
  color: var(--brand-muted);
  font: 500 clamp(1rem, 1.5vw, 1.22rem)/1.65 {tokens['typography']['body']}, system-ui, sans-serif;
}}

.auntie-kit-actions {{
  display: flex;
  flex-wrap: wrap;
  gap: 0.85rem;
  margin-top: 2rem;
}}

.auntie-kit-button {{
  display: inline-flex;
  min-height: 48px;
  align-items: center;
  justify-content: center;
  border: 1px solid color-mix(in srgb, var(--brand-base) 14%, transparent);
  border-radius: 999px;
  padding: 0.85rem 1.15rem;
  color: var(--brand-surface);
  background: var(--brand-base);
  text-decoration: none;
  transition: transform 220ms var(--motion-brand-ease), background 220ms var(--motion-brand-ease);
}}

.auntie-kit-button:hover {{
  background: var(--brand-accent);
}}

.auntie-kit-button:active {{
  transform: translateY(1px) scale(0.99);
}}

.auntie-kit-button:focus-visible {{
  outline: 3px solid color-mix(in srgb, var(--brand-accent-alt) 70%, white);
  outline-offset: 3px;
}}

.auntie-kit-panel {{
  min-height: 420px;
  border: 1px solid color-mix(in srgb, var(--brand-base) 11%, transparent);
  border-radius: var(--radius-brand-lg);
  background:
    url("{asset_url(kit, 'pattern.svg')}") center / cover,
    var(--brand-surface);
  box-shadow: 0 32px 90px color-mix(in srgb, var(--brand-base) 20%, transparent);
}}

.auntie-kit-reveal {{
  animation: auntieBrandRise 760ms var(--motion-brand-ease) both;
}}

.auntie-kit-float {{
  animation: auntieBrandFloat 7s ease-in-out infinite;
}}

.auntie-kit-media-stage {{
  position: relative;
  overflow: hidden;
  border-radius: var(--radius-brand-lg);
  background: var(--brand-base);
  color: var(--brand-surface);
}}

@keyframes auntieBrandRise {{
  from {{ opacity: 0; transform: translateY(24px); }}
  to {{ opacity: 1; transform: translateY(0); }}
}}

@keyframes auntieBrandFloat {{
  0%, 100% {{ transform: translateY(0); }}
  50% {{ transform: translateY(-10px); }}
}}

@media (max-width: 760px) {{
  .auntie-kit-hero {{
    grid-template-columns: 1fr;
    min-height: auto;
  }}

  .auntie-kit-title {{
    max-width: 100%;
  }}
}}

@media (prefers-reduced-motion: reduce) {{
  .auntie-kit-button,
  .auntie-kit-reveal,
  .auntie-kit-float {{
    transition: none;
    animation: none;
  }}
}}
{CSS_END}
"""


def render_brand_hero_component(kit: dict[str, Any]) -> str:
    brand = kit["brand"]
    return f"""type BrandHeroProps = {{
  eyebrow?: string;
  title?: string;
  copy?: string;
  primaryLabel?: string;
  primaryHref?: string;
  secondaryLabel?: string;
  secondaryHref?: string;
}};

export function BrandHero({{
  eyebrow = "{brand['category'].title()}",
  title = "{brand['name']}",
  copy = "{brand['promise']}",
  primaryLabel = "Start Here",
  primaryHref = "#start",
  secondaryLabel = "View System",
  secondaryHref = "#brand-system",
}}: BrandHeroProps) {{
  return (
    <section className="auntie-kit-shell auntie-kit-hero" aria-label="{{title}} brand introduction">
      <div>
        <p className="auntie-kit-kicker">{{eyebrow}}</p>
        <h1 className="auntie-kit-title">{{title}}</h1>
        <p className="auntie-kit-copy">{{copy}}</p>
        <div className="auntie-kit-actions">
          <a className="auntie-kit-button" href={{primaryHref}}>
            {{primaryLabel}}
          </a>
          <a className="auntie-kit-button" href={{secondaryHref}}>
            {{secondaryLabel}}
          </a>
        </div>
      </div>
      <div className="auntie-kit-panel" aria-hidden="true" />
    </section>
  );
}}
"""


def upsert_marked_block(original: str, block: str) -> str:
    markers = [
        (CSS_BEGIN, CSS_END),
        ("/* Brand " + "It Auntie AI: begin */", "/* Brand " + "It Auntie AI: end */"),
    ]
    for begin, end in markers:
        start = original.find(begin)
        finish = original.find(end)
        if start != -1 and finish != -1 and finish > start:
            finish += len(end)
            return original[:start].rstrip() + "\n\n" + block.rstrip() + "\n" + original[finish:].lstrip()
    return original.rstrip() + "\n\n" + block.rstrip() + "\n"


def write_generated(path: Path, content: str | bytes, root: Path, stamp: str, created: list[str], modified: list[str], backups: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        backup = backup_existing(path, stamp)
        if backup:
            backups.append(display_path(backup, root))
        modified.append(display_path(path, root))
    else:
        created.append(display_path(path, root))
    if isinstance(content, bytes):
        path.write_bytes(content)
    else:
        path.write_text(content, encoding="utf-8")


def implement_brand(root: Path, kit: dict[str, Any]) -> dict[str, Any]:
    stamp = now_stamp()
    created: list[str] = []
    modified: list[str] = []
    backups: list[str] = []
    notes: list[str] = []

    public_dir = root / "public" / "brand" / kit["asset_namespace"]
    favicon_png = make_brand_png(kit, 64, 64, "icon")
    asset_manifest = {
        "tool": TOOL_NAME,
        "brand": kit["brand"]["name"],
        "generated_at": kit["generated_at"],
        "design_dna": kit["design_dna"],
        "illustration_plan": kit["illustration_plan"],
        "media_plan": kit["media_plan"],
        "assets": kit["implementation"]["asset_plan"],
        "usage": "Assets are generated baseline implementations from project context. Replace or refine after the asset director approves final production media.",
    }
    generated_assets = {
        root / "public" / "favicon.ico": make_ico_from_png(favicon_png, 64, 64),
        root / "public" / "favicon.svg": render_logo_svg(kit),
        root / "public" / "apple-touch-icon.png": make_brand_png(kit, 180, 180, "icon"),
        public_dir / "icon-192.png": make_brand_png(kit, 192, 192, "icon"),
        public_dir / "icon-512.png": make_brand_png(kit, 512, 512, "icon"),
        public_dir / "og-image.png": make_brand_png(kit, 1200, 630, "social"),
        public_dir / "logo-mark.svg": render_logo_svg(kit),
        public_dir / "wordmark.svg": render_wordmark_svg(kit),
        public_dir / "pattern.svg": render_pattern_svg(kit),
        public_dir / "social-card.svg": render_social_card_svg(kit),
        public_dir / "hero-visual.svg": render_hero_visual_svg(kit),
        public_dir / "empty-state.svg": render_generic_asset_svg(kit, {"name": "empty-state.svg", "reason": "UI empty and error state illustration"}),
        public_dir / "asset-manifest.json": json.dumps(asset_manifest, indent=2) + "\n",
        public_dir / "README.md": f"# {kit['brand']['name']} Brand Assets\n\nGenerated by Auntie AI for this target brand. Keep source and final exports traceable.\n",
    }
    for asset in kit["implementation"]["asset_plan"]:
        output = root / asset["output"]
        if output in generated_assets or output.suffix.lower() in {".png", ".ico"}:
            continue
        generated_assets[output] = render_generic_asset_svg(kit, asset)
    for idx, shot in enumerate(kit["illustration_plan"]["shots"]):
        generated_assets[root / shot["output"]] = render_editorial_illustration_svg(kit, shot, idx)
    media_dir = public_dir / "media"
    generated_assets[media_dir / "video-storyboard.svg"] = render_video_storyboard_svg(kit)
    generated_assets[media_dir / "video-poster.svg"] = render_generic_asset_svg(kit, {"name": "video-poster.svg", "reason": "Video poster and motion fallback"})
    generated_assets[media_dir / "3d-poster.svg"] = render_generic_asset_svg(kit, {"name": "3d-poster.svg", "reason": "3D scene fallback poster"})
    generated_assets[media_dir / "sprite-style-guide.svg"] = render_generic_asset_svg(kit, {"name": "sprite-style-guide.svg", "reason": "2D sprite and animation style guide"})
    generated_assets[media_dir / "spritesheet-contact.svg"] = render_generic_asset_svg(kit, {"name": "spritesheet-contact.svg", "reason": "2D spritesheet contact placeholder"})
    generated_assets[media_dir / "3d-scene-spec.json"] = json.dumps(kit["media_plan"]["three_d"], indent=2) + "\n"
    generated_assets[media_dir / "sfx-manifest.json"] = json.dumps(kit["media_plan"]["audio"], indent=2) + "\n"
    if kit["media_plan"]["audio"]["enabled"]:
        generated_assets[media_dir / "brand-stinger.wav"] = make_brand_stinger_wav(kit)
    for path, content in generated_assets.items():
        write_generated(path, content, root, stamp, created, modified, backups)

    css_path = detect_global_css(root)
    if css_path:
        original = css_path.read_text(encoding="utf-8") if css_path.exists() else ""
        next_css = upsert_marked_block(original, render_brand_css(kit))
        write_generated(css_path, next_css, root, stamp, created, modified, backups)
        notes.append(f"Inserted brand CSS block into `{display_path(css_path, root)}`.")
    else:
        notes.append("No global CSS file found; brand CSS was not wired into the app.")

    frameworks = set(kit["stack"].get("frameworks", []))
    if {"Next.js", "React"} & frameworks:
        component_dir = detect_component_dir(root) / "auntie-kit"
        component_path = component_dir / "BrandHero.tsx"
        write_generated(component_path, render_brand_hero_component(kit), root, stamp, created, modified, backups)
        write_generated(
            component_dir / "README.md",
            f"# {kit['brand']['name']} Brand Components\n\nGenerated by Auntie AI. Import `BrandHero` into a page only after reviewing target-brand copy and route placement.\n",
            root,
            stamp,
            created,
            modified,
            backups,
        )
        if kit["media_plan"]["three_d"]["enabled"] or kit["media_plan"]["video"]["enabled"]:
            write_generated(component_dir / "BrandMediaStage.tsx", render_brand_media_stage_component(kit), root, stamp, created, modified, backups)
        notes.append(f"Created React/Next brand component in `{display_path(component_dir, root)}`.")
        homepage = detect_homepage(root)
        if homepage:
            next_homepage, note = insert_brand_hero(homepage, component_path)
            if next_homepage is not None:
                write_generated(homepage, next_homepage, root, stamp, created, modified, backups)
            notes.append(note)
        else:
            notes.append("No React/Next homepage found for automatic BrandHero insertion.")
    else:
        notes.append("React/Next was not detected; no TSX brand component was generated.")

    return {
        "mode": "safe-baseline",
        "created": created,
        "modified": modified,
        "backups": backups,
        "notes": notes,
    }


def render_decisions(kit: dict[str, Any]) -> str:
    brand = kit["brand"]
    return f"""# Decisions

Date: {kit['generated_at']}

## Direction Chosen

`{brand['name']}` is positioned as {brand['category']} for {brand['audience']}.
The core metaphor is: {brand['core_metaphor']}.

## Why

This direction creates a coherent visual system that can scale across UI,
image generation, video, 2D, 3D, and brand presentation work while keeping
implementation practical and reversible.

## Assumptions

- Existing repository signals may be incomplete.
- Final logo vectorization and production media generation may require a
  follow-up pass.
- Live deployment, analytics, and production brand cleanup should be verified
  before public release.
"""


def backup_existing(path: Path, stamp: str) -> Path | None:
    if not path.exists():
        return None
    backup = path.with_name(f"{path.name}.{stamp}.bak")
    backup.write_bytes(path.read_bytes())
    return backup


def write_outputs(root: Path, kit: dict[str, Any]) -> dict[str, Any]:
    stamp = now_stamp()
    out_dir = root / "docs" / "brand" / "auntie-ai"
    out_dir.mkdir(parents=True, exist_ok=True)
    outputs = {
        "README.md": render_readme(kit),
        "BRAND_SYSTEM.md": render_brand_system(kit),
        "ILLUSTRATION_SYSTEM.md": render_illustration_system(kit),
        "MEDIA_SYSTEM.md": render_media_system(kit),
        "TEAM_BRIEF.md": render_team_brief(kit),
        "CONTRIBUTION_BOARD.md": render_contribution_board(kit),
        "INTEGRATION_PLAN.md": render_integration_plan(kit),
        "IMPLEMENTATION_MAP.md": render_implementation_map(kit),
        "STUDIO_LOOP.md": render_studio_loop(kit),
        "briefs/000-intake-brief.md": render_team_brief(kit),
        "briefs/creative-brief.md": render_worker_brief(kit, kit["studio_loop"]["roles"][0]),
        "briefs/implementation-brief.md": render_worker_brief(kit, kit["studio_loop"]["roles"][6]),
        "briefs/qa-brief.md": render_worker_brief(kit, kit["studio_loop"]["roles"][7]),
        "logs/CRITIQUE_LOG.md": render_critique_log(kit),
        "logs/DECISION_LOG.md": render_decisions(kit),
        "logs/CHANGELOG.md": render_receipt("Changelog", kit, "- Initial brand office scaffold generated.\n"),
        "logs/RISK_REGISTER.md": render_receipt("Risk Register", kit, "- No risks recorded yet.\n"),
        "logs/ASSUMPTIONS.md": render_receipt("Assumptions", kit, "- Existing repository signals may be incomplete until a deeper pass is run.\n"),
        "prompts/ASSET_PROMPTS.md": render_asset_prompts(kit),
        "prompts/brand-board.prompt.md": brand_board_prompt(kit) + "\n",
        "prompts/section.prompt.md": section_prompt_template(kit) + "\n",
        "prompts/hero.prompt.md": section_prompt_template(kit).replace("[SECTION_NAME]", "Hero").replace("[HOOK / PROOF / EXPLAIN / CONVERT / SUPPORT]", "HOOK") + "\n",
        "prompts/icon-set.prompt.md": f"Design a cohesive icon set for \"{kit['brand']['name']}\" using the brand kit.\n",
        "prompts/texture-pattern.prompt.md": f"Design a reusable texture and pattern system for \"{kit['brand']['name']}\" based on {kit['brand']['core_metaphor']}.\n",
        "prompts/two-d-assets.prompt.md": f"Create transparent-background 2D runtime assets for \"{kit['brand']['name']}\" with clean silhouettes and contact-sheet review.\n",
        "prompts/three-d-assets.prompt.md": f"Create lightweight GLB/glTF 3D brand assets for \"{kit['brand']['name']}\" based on {kit['brand']['core_metaphor']}.\n",
        "prompts/motion-video.prompt.md": f"Create a short brand motion loop for \"{kit['brand']['name']}\" using {kit['brand']['visual_tension']}.\n",
        "prompts/illustration-suite.prompt.md": render_illustration_suite_prompt(kit),
        "prompts/video-concept.prompt.md": render_video_concept_prompt(kit),
        "prompts/audio-sfx.prompt.md": render_audio_sfx_prompt(kit),
        "prompts/two-d-animation.prompt.md": render_two_d_animation_prompt(kit),
        "tickets/implementation-tickets.md": render_implementation_tickets(kit),
        "receipts/INSPECTION_RECEIPT.md": render_receipt("Inspection Receipt", kit, f"Files considered: {len(kit['implementation']['target_files'])} target files selected.\n"),
        "receipts/GENERATION_RECEIPT.md": render_receipt("Generation Receipt", kit, "Brand office scaffold generated by auntie_brand.py.\n"),
        "receipts/IMPLEMENTATION_RECEIPT.md": render_implementation_receipt(kit),
        "receipts/QA_RECEIPT.md": render_receipt("QA Receipt", kit, "QA has not run yet.\n"),
        "receipts/screenshots/README.md": "# Screenshots\n\nStore desktop and mobile screenshots for brand QA here.\n",
        "receipts/commands/README.md": "# Commands\n\nRecord lint, build, test, browser, and asset verification command outputs here.\n",
        "assets/README.md": "# Assets\n\nUse `source/`, `generated/`, and `exports/` to separate provenance from production-ready files.\n",
        "assets/source/.gitkeep": "",
        "assets/generated/.gitkeep": "",
        "assets/exports/.gitkeep": "",
    }
    for role in kit["studio_loop"]["roles"]:
        worker_base = f"workers/{role['id']}"
        outputs[f"{worker_base}/brief.md"] = render_worker_brief(kit, role)
        outputs[f"{worker_base}/notes.md"] = render_worker_notes(role)
        outputs[f"{worker_base}/handoff.md"] = render_worker_handoff(role)
    planned_names = ["manifest.json", "brand-kit.json", *outputs.keys()]
    written: list[str] = []
    backups: list[str] = []
    for filename in planned_names:
        path = out_dir / filename
        backup = backup_existing(path, stamp)
        if backup:
            backups.append(display_path(backup, root))
    kit["artifact_system"]["mode"] = "write"
    kit["artifact_system"]["created_files"] = [display_path(out_dir / filename, root) for filename in planned_names]
    kit["artifact_system"]["backups"] = backups
    outputs = {
        "manifest.json": json.dumps(render_manifest(kit), indent=2) + "\n",
        "brand-kit.json": json.dumps(kit, indent=2) + "\n",
        **outputs,
    }
    for filename, content in outputs.items():
        path = out_dir / filename
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        written.append(display_path(path, root))
    return {"out_dir": display_path(out_dir, root), "written": written, "backups": backups}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Create an Auntie AI universal brand-kit scaffold for a target web project.")
    parser.add_argument("--root", default=".", help="Project root to inspect.")
    parser.add_argument("--write", action="store_true", help=f"Write {DOCS_OUT_DIR} artifacts.")
    parser.add_argument("--implement", action="store_true", help="Generate and apply safe baseline assets, CSS tokens, and UI wiring.")
    parser.add_argument("--brand-name", default="", help="Optional target brand override. Default: infer from project title, manifest, package metadata, headings, README, and folder name.")
    parser.add_argument("--category", default="", help="Brand category or product type.")
    parser.add_argument("--audience", default="", help="Primary audience.")
    parser.add_argument("--vibe", default="", help="Desired vibe or visual direction.")
    parser.add_argument("--metaphor", default="", help="Core metaphor.")
    parser.add_argument("--promise", default="", help="Brand promise.")
    parser.add_argument("--tension", default="", help="Visual tension.")
    parser.add_argument("--accent", default="", help="Override accent hex.")
    parser.add_argument("--style-mode", default="auto", help="Illustration/media style mode. Default: auto from site/product/audience context. Examples: anime, painterly, photoreal, 3d-render, collage, diagrammatic.")
    parser.add_argument("--media-depth", default="auto", help="Media depth: auto, light, standard, heavy, or cinematic.")
    parser.add_argument("--max-files", type=int, default=5000, help="Maximum files to inspect.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = Path(args.root).resolve()
    if not root.exists():
        raise SystemExit(f"Root does not exist: {root}")

    files = iter_project_files(root, args.max_files)
    kit = build_brand(args, root, files)
    if args.implement:
        kit["implementation_applied"] = implement_brand(root, kit)
    result: dict[str, Any] = {
        "root": str(root),
        "files_considered": len(files),
        "stack": kit["stack"],
        "brand": kit["brand"],
        "brand_inference": kit["context"].get("brand_inference", {}),
        "asset_namespace": kit["asset_namespace"],
        "target_file_count": len(kit["implementation"]["target_files"]),
        "asset_dir_count": len(kit["implementation"]["asset_dirs"]),
        "dry_run": not (args.write or args.implement),
        "implemented": args.implement,
    }
    if args.write or args.implement:
        result.update(write_outputs(root, kit))
        if args.implement:
            result["implementation_applied"] = kit["implementation_applied"]
    else:
        result["planned_out_dir"] = DOCS_OUT_DIR
        result["next_command"] = "add --write to create brand artifacts"

    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
