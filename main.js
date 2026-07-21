const commands = {
  audit: {
    text: `auntie ai
infer the target brand and create the brand kit first`,
    note: "First pass reads title, manifest, package metadata, headings, README, routes, and assets before touching production UI.",
  },
  implement: {
    text: `auntie ai
infer the target brand, then implement assets, design system, and homepage UI`,
    note: "Implementation mode writes target-brand assets under the inferred slug, injects marked tokens, wires UI when safe, and records backups.",
  },
  cinematic: {
    text: `auntie ai
use auto style selection with cinematic media depth`,
    note: "Cinematic mode asks Auntie to consider editorial images, video posters, motion rules, 3D scene specs, and audio cues.",
  },
  office: {
    text: `auntie ai
run the subagent design office and let every worker contribute`,
    note: "Office mode splits strategy, brand eye, asset direction, UI systems, UX, motion, and QA into contribution packets before implementation.",
  },
};

const output = document.querySelector("#command-output code");
const note = document.querySelector("#command-note");
const buttons = document.querySelectorAll("[data-command]");

buttons.forEach((button) => {
  button.addEventListener("click", () => {
    const command = commands[button.dataset.command];
    output.textContent = command.text;
    note.textContent = command.note;
    buttons.forEach((item) => item.classList.remove("active"));
    button.classList.add("active");
  });
});
