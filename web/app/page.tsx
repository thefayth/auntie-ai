"use client";

import {
  ArrowRight,
  Check,
  ChevronRight,
  CircleDot,
  Clipboard,
  Code2,
  Download,
  ExternalLink,
  Eye,
  FileJson,
  FileText,
  Github,
  Layers3,
  Play,
  RotateCcw,
  Sparkles,
  UsersRound,
} from "lucide-react";
import { useEffect, useMemo, useRef, useState } from "react";
import { analyzeBrief, kitAsMarkdown, type BrandKit, type Brief } from "./lib/auntie";
import { fixtures } from "./lib/fixtures";

type Tab = "studio" | "brand" | "office" | "assets" | "proof";

const tabs: Array<{ id: Tab; label: string; icon: typeof Eye }> = [
  { id: "studio", label: "Studio", icon: Eye },
  { id: "brand", label: "Brand", icon: Sparkles },
  { id: "office", label: "Office", icon: UsersRound },
  { id: "assets", label: "Assets", icon: Layers3 },
  { id: "proof", label: "Proof", icon: Code2 },
];

const runLabels = ["Context", "Strategy", "Creative", "Images", "Voice", "UI", "Motion", "Taste", "Ship"];

function downloadFile(name: string, content: string, type: string) {
  const blob = new Blob([content], { type });
  const url = URL.createObjectURL(blob);
  const anchor = document.createElement("a");
  anchor.href = url;
  anchor.download = name;
  anchor.click();
  URL.revokeObjectURL(url);
}

function Metric({ label, value }: { label: string; value: string }) {
  return (
    <div className="metric">
      <span>{label}</span>
      <strong>{value}</strong>
    </div>
  );
}

function EmptyState() {
  return (
    <div className="empty-state">
      <div className="empty-mark" aria-hidden="true"><Sparkles size={28} /></div>
      <p className="eyebrow">Office waiting</p>
      <h2>Give Auntie something real to read.</h2>
      <p>Choose a sample or paste the language from a project. The office will infer the brand without stamping Auntie AI on the client.</p>
    </div>
  );
}

function BrandBoard({ kit }: { kit: BrandKit }) {
  const style = {
    "--brand-signature": kit.palette[0].value,
    "--brand-structure": kit.palette[1].value,
    "--brand-accent": kit.palette[2].value,
    "--brand-canvas": kit.palette[3].value,
    "--brand-ink": kit.palette[4].value,
  } as React.CSSProperties;

  return (
    <section className="brand-board" style={style} aria-label={`${kit.name} visual direction`}>
      <div className="brand-board__main">
        <div className="brand-board__kicker">Context-built identity / {kit.category}</div>
        <h2>{kit.name}</h2>
        <p>{kit.designDNA}</p>
        <div className="persona-row">
          {kit.personality.map((trait) => <span key={trait}>{trait}</span>)}
        </div>
      </div>
      <div className="brand-board__signal" aria-hidden="true">
        <span className="signal-orbit signal-orbit--one" />
        <span className="signal-orbit signal-orbit--two" />
        <span className="signal-core">{kit.name.slice(0, 1).toUpperCase()}</span>
      </div>
      <div className="palette-strip">
        {kit.palette.map((color) => (
          <div key={color.value} style={{ background: color.value, color: color.role === "canvas" ? kit.palette[4].value : undefined }}>
            <span>{color.name}</span><code>{color.value}</code>
          </div>
        ))}
      </div>
    </section>
  );
}

function StudioView({ kit }: { kit: BrandKit }) {
  return (
    <div className="view-stack">
      <BrandBoard kit={kit} />
      <div className="summary-grid">
        <article className="summary-panel summary-panel--wide">
          <p className="eyebrow">Art direction</p>
          <h3>{kit.artDirection}</h3>
          <div className="hero-note"><ArrowRight size={18} /><p>{kit.heroConcept}</p></div>
        </article>
        <article className="summary-panel">
          <p className="eyebrow">Type system</p>
          <dl className="type-list">
            <div><dt>Display</dt><dd>{kit.typography.display}</dd></div>
            <div><dt>Body</dt><dd>{kit.typography.body}</dd></div>
            <div><dt>Utility</dt><dd>{kit.typography.utility}</dd></div>
          </dl>
        </article>
        <article className="summary-panel">
          <p className="eyebrow">Motion language</p>
          <p className="large-copy">{kit.motion}</p>
        </article>
      </div>
    </div>
  );
}

function BrandView({ kit }: { kit: BrandKit }) {
  return (
    <div className="view-stack">
      <header className="view-header">
        <div><p className="eyebrow">Strategic source of truth</p><h2>{kit.name}</h2></div>
        <span className="confidence"><CircleDot size={16} /> {kit.confidence}% context confidence</span>
      </header>
      <div className="strategy-band">
        <div><span>Purpose</span><p>{kit.purpose}</p></div>
        <div><span>Audience</span><p>{kit.audience}</p></div>
        <div><span>Voice</span><p>{kit.voice}</p></div>
      </div>
      <section className="evidence-section">
        <p className="eyebrow">Why the office chose this</p>
        <div className="evidence-row">
          {kit.evidence.map((item) => <span key={item}><Check size={15} /> {item}</span>)}
        </div>
      </section>
      <section className="taste-section">
        <div className="section-heading"><div><p className="eyebrow">Taste constitution</p><h3>Guardrails before generation</h3></div><span>Pass 2 accepted</span></div>
        {kit.tasteNotes.map((note, index) => <div className="taste-row" key={note}><strong>0{index + 1}</strong><p>{note}</p></div>)}
      </section>
    </div>
  );
}

function OfficeView({ kit }: { kit: BrandKit }) {
  return (
    <div className="view-stack">
      <header className="view-header">
        <div><p className="eyebrow">Shared contribution board</p><h2>Nine workers. One accepted direction.</h2></div>
        <span className="confidence"><UsersRound size={16} /> all passes visible</span>
      </header>
      <div className="office-flow" aria-label="Office contribution loop">
        {kit.officePasses.map((pass, index) => (
          <article className={`office-pass ${pass.status === "revised" ? "office-pass--revision" : ""}`} key={pass.role}>
            <div className="pass-index">{String(index + 1).padStart(2, "0")}</div>
            <div className="pass-body"><span>{pass.decision}</span><h3>{pass.role}</h3><p>{pass.contribution}</p></div>
            <div className="pass-status">{pass.status === "revised" ? <RotateCcw size={15} /> : <Check size={15} />}{pass.status}</div>
            {index < kit.officePasses.length - 1 && <ChevronRight className="pass-arrow" size={19} aria-hidden="true" />}
          </article>
        ))}
      </div>
    </div>
  );
}

function AssetsView({ kit }: { kit: BrandKit }) {
  const launch = kit.assets.filter((asset) => asset.priority === "launch").length;
  return (
    <div className="view-stack">
      <header className="view-header">
        <div><p className="eyebrow">Adaptive asset tree</p><h2>{kit.assets.length} files and systems this site needs</h2></div>
        <div className="metric-pair"><Metric label="Launch" value={String(launch)} /><Metric label="Later" value={String(kit.assets.length - launch)} /></div>
      </header>
      <div className="asset-table" role="table" aria-label="Recommended website assets">
        <div className="asset-table__head" role="row"><span>Path</span><span>Format</span><span>Owner</span><span>Why</span><span>Stage</span></div>
        {kit.assets.map((asset) => (
          <div className="asset-row" role="row" key={asset.path}>
            <code>{asset.path}</code><span>{asset.format}</span><span>{asset.owner}</span><p>{asset.reason}</p><b data-priority={asset.priority}>{asset.priority}</b>
          </div>
        ))}
      </div>
    </div>
  );
}

function ProofView({ kit }: { kit: BrandKit }) {
  const command = 'python "$env:USERPROFILE\\.codex\\skills\\auntie-ai\\scripts\\auntie_brand.py" --root . --implement';
  const [copied, setCopied] = useState(false);
  const copy = async () => {
    await navigator.clipboard.writeText(command);
    setCopied(true);
    window.setTimeout(() => setCopied(false), 1500);
  };
  return (
    <div className="view-stack">
      <header className="view-header"><div><p className="eyebrow">From sandbox to repository</p><h2>The demo and the Codex skill share one method.</h2></div></header>
      <div className="proof-grid">
        <section className="proof-panel proof-panel--dark">
          <div className="proof-title"><Code2 size={19} /><span>Installable Codex skill</span></div>
          <code className="command">{command}</code>
          <button className="icon-text-button button-light" type="button" onClick={copy}>{copied ? <Check size={17} /> : <Clipboard size={17} />}{copied ? "Copied" : "Copy command"}</button>
        </section>
        <section className="proof-panel">
          <div className="proof-title"><Eye size={19} /><span>Browser sandbox</span></div>
          <p>Deterministic, account-free, and local to this page. Content is not uploaded or stored. Use it to inspect the reasoning before running the full skill in a project.</p>
        </section>
      </div>
      <section className="implementation-list">
        <p className="eyebrow">Implementation packet</p>
        {kit.implementation.map((step, index) => <div key={step}><span>{index + 1}</span><p>{step}</p></div>)}
      </section>
      <div className="test-cases">
        <p className="eyebrow">Built-in contrast test</p>
        <p>The three fixtures produce different categories, palettes, art direction, hero concepts, and asset requirements. That difference is the test: context directs the system.</p>
      </div>
    </div>
  );
}

export default function Home() {
  const [brief, setBrief] = useState<Brief>(fixtures[0]);
  const [kit, setKit] = useState<BrandKit>(() => analyzeBrief(fixtures[0]));
  const [tab, setTab] = useState<Tab>("studio");
  const [running, setRunning] = useState(false);
  const [activePass, setActivePass] = useState(-1);
  const [runCount, setRunCount] = useState(1);
  const timer = useRef<ReturnType<typeof setInterval> | null>(null);

  useEffect(() => () => { if (timer.current) clearInterval(timer.current); }, []);

  const fileStem = useMemo(() => kit.name.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "") || "brand-kit", [kit.name]);

  function chooseFixture(index: number) {
    const next = fixtures[index];
    setBrief(next);
    setKit(analyzeBrief(next));
    setActivePass(-1);
    setTab("studio");
  }

  function runOffice() {
    if (timer.current) clearInterval(timer.current);
    setRunning(true);
    setActivePass(0);
    let pass = 0;
    timer.current = setInterval(() => {
      pass += 1;
      if (pass >= runLabels.length) {
        if (timer.current) clearInterval(timer.current);
        timer.current = null;
        setKit(analyzeBrief(brief));
        setRunCount((count) => count + 1);
        setRunning(false);
        setActivePass(-1);
        setTab("studio");
        return;
      }
      setActivePass(pass);
    }, 140);
  }

  return (
    <main className="app-shell">
      <header className="topbar">
        <a className="brand-lockup" href="#top" aria-label="Auntie AI home">
          <span className="auntie-mark" aria-hidden="true"><span /></span>
          <span><strong>Auntie AI</strong><small>Context-built brand office</small></span>
        </a>
        <div className="topbar-actions">
          <span className="build-badge"><span /> Build Week release</span>
          <a className="icon-button" href="https://github.com/thefayth/auntie-ai" target="_blank" rel="noreferrer" aria-label="Open Auntie AI on GitHub" title="Open GitHub repository"><Github size={19} /></a>
        </div>
      </header>

      <div className="workbench" id="top">
        <aside className="brief-panel">
          <div className="panel-heading"><div><p className="eyebrow">Project intake</p><h1>What are we branding?</h1></div><span className="run-number">RUN {String(runCount).padStart(2, "0")}</span></div>
          <div className="fixture-control" aria-label="Example projects">
            {fixtures.map((fixture, index) => <button key={fixture.label} type="button" onClick={() => chooseFixture(index)} className={brief.title === fixture.title ? "active" : ""}>{fixture.label}</button>)}
          </div>
          <label className="field"><span>Project or product</span><input value={brief.title} onChange={(event) => setBrief({ ...brief, title: event.target.value })} /></label>
          <label className="field field--grow"><span>Website content and intent</span><textarea value={brief.content} onChange={(event) => setBrief({ ...brief, content: event.target.value })} /></label>
          <label className="field"><span>Audience</span><textarea className="textarea-small" value={brief.audience ?? ""} onChange={(event) => setBrief({ ...brief, audience: event.target.value })} /></label>
          <label className="field"><span>Constraints</span><textarea className="textarea-small" value={brief.constraints ?? ""} onChange={(event) => setBrief({ ...brief, constraints: event.target.value })} /></label>
          <button className="run-button" type="button" onClick={runOffice} disabled={running || brief.content.trim().length < 20}>
            {running ? <RotateCcw className="spin" size={19} /> : <Sparkles size={19} />}
            <span>{running ? `Office pass: ${runLabels[activePass]}` : "Brand it, Auntie AI"}</span>
            {!running && <ArrowRight size={18} />}
          </button>
          <div className="run-track" aria-label="Office run progress">
            {runLabels.map((label, index) => <span key={label} className={activePass === index ? "active" : activePass > index ? "done" : ""} title={label} />)}
          </div>
          <p className="privacy-note">Runs in this browser. No account, API key, or uploaded client data.</p>
        </aside>

        <section className="output-panel">
          <nav className="tabs" aria-label="Brand kit sections">
            {tabs.map(({ id, label, icon: Icon }) => <button key={id} type="button" aria-current={tab === id ? "page" : undefined} className={tab === id ? "active" : ""} onClick={() => setTab(id)}><Icon size={17} /><span>{label}</span></button>)}
            <div className="tab-downloads">
              <button className="icon-button" type="button" title="Download JSON kit" aria-label="Download JSON kit" onClick={() => downloadFile(`${fileStem}.brand-kit.json`, JSON.stringify(kit, null, 2), "application/json")}><FileJson size={18} /></button>
              <button className="icon-button" type="button" title="Download Markdown brief" aria-label="Download Markdown brief" onClick={() => downloadFile(`${fileStem}.brand-kit.md`, kitAsMarkdown(kit), "text/markdown")}><FileText size={18} /></button>
              <a className="icon-button" href="https://github.com/thefayth/auntie-ai#install" target="_blank" rel="noreferrer" aria-label="View install instructions" title="View install instructions"><ExternalLink size={18} /></a>
            </div>
          </nav>
          <div className="output-scroll">
            {!kit ? <EmptyState /> : tab === "studio" ? <StudioView kit={kit} /> : tab === "brand" ? <BrandView kit={kit} /> : tab === "office" ? <OfficeView kit={kit} /> : tab === "assets" ? <AssetsView kit={kit} /> : <ProofView kit={kit} />}
          </div>
        </section>
      </div>

      <footer className="footer">
        <span>Auntie AI reads the project. The project keeps its own name.</span>
        <span><Play size={14} /> OpenAI Build Week 2026 · Developer Tools</span>
        <span><Download size={14} /> Exportable by design</span>
      </footer>
    </main>
  );
}
