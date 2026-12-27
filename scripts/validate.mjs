import fs from "fs";
import path from "path";

const root = process.cwd();
const errors = [];
const warnings = [];
const required = new Set();

function walk(dir, acc = []) {
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    if (entry.name === ".git" || entry.name === "node_modules") continue;
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) walk(full, acc);
    else acc.push(path.relative(root, full).replaceAll("\\", "/"));
  }
  return acc;
}

function readText(relPath) {
  required.add(relPath);
  const p = path.join(root, relPath);
  if (!fs.existsSync(p)) {
    errors.push(`AUSENTE: ${relPath}`);
    return null;
  }
  const buf = fs.readFileSync(p);
  if (buf.length >= 3 && buf[0] === 0xEF && buf[1] === 0xBB && buf[2] === 0xBF) {
    errors.push(`BOM UTF-8 detetado: ${relPath}`);
  }
  try {
    return new TextDecoder("utf-8", { fatal: true }).decode(buf);
  } catch {
    errors.push(`UTF-8 inválido: ${relPath}`);
    return null;
  }
}

const requiredFiles = [
  "SKILL.md",
  "README.md",
  "LICENSE",
  "CONTRIBUTING.md",
  "CHANGELOG.md",
  ".gitignore",
  ".markdownlint-cli2.jsonc",
  "install.ps1",
  "install.sh",
  "references/01-comparacao-2-grupos.md",
  "references/02-comparacao-3-grupos.md",
  "references/03-categoricas.md",
  "references/04-correlacao.md",
  "references/05-regressao.md",
  "references/06-fiabilidade.md",
  "references/07-pressupostos.md",
  "references/08-poder-e-erros-comuns.md",
  "references/templates/relatorio.md",
  "examples/dataset_sintetico.csv",
  "examples/analise_exemplo.py",
  "scripts/validate.mjs",
  "scripts/verify_examples.py",
  "scripts/verify_formulas.py",
  ".github/workflows/validate.yml",
];
const texts = Object.fromEntries(requiredFiles.map((f) => [f, readText(f)]));

const allFiles = walk(root);
for (const f of allFiles) {
  if (!/\.(md|ya?ml|json|jsonc|mjs|py|ps1|sh|csv|txt)$/i.test(f) || required.has(f)) continue;
  const buf = fs.readFileSync(path.join(root, f));
  if (buf.length >= 3 && buf[0] === 0xEF && buf[1] === 0xBB && buf[2] === 0xBF) {
    errors.push(`BOM UTF-8 detetado: ${f}`);
  }
}

const skill = texts["SKILL.md"];
const readme = texts["README.md"];

if (skill) {
  const fm = skill.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  if (!fm) {
    errors.push("SKILL.md sem frontmatter válido");
  } else {
    const body = fm[1];
    const nameM = body.match(/^name:\s*(.+)$/m);
    const descM = body.match(/^description:\s*(.+)$/m);
    if (!nameM) {
      errors.push("Frontmatter sem name");
    } else {
      const name = nameM[1].trim();
      if (!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(name)) errors.push("name inválido (kebab-case)");
      if (name.length < 1 || name.length > 64) errors.push("name fora do limite 1–64");
    }
    if (!descM) {
      errors.push("Frontmatter sem description");
    } else {
      const d = descM[1].trim();
      if (d.length < 1 || d.length > 1024) errors.push("description fora do limite 1–1024");
    }
    const allowedFmKeys = new Set([
      "name",
      "description",
      "license",
      "compatibility",
      "metadata",
      "allowed-tools",
    ]);
    for (const m of body.matchAll(/^([A-Za-z0-9_-]+):/gm)) {
      if (!allowedFmKeys.has(m[1])) {
        errors.push(`SKILL.md: campo de frontmatter fora da especificação Agent Skills: ${m[1]}`);
      }
    }
    const compatM = body.match(/^compatibility:\s*(.+)$/m);
    if (compatM && compatM[1].trim().length > 500) {
      errors.push("SKILL.md: compatibility excede 500 caracteres");
    }
    if (!/^metadata:/m.test(body)) {
      errors.push("SKILL.md: frontmatter sem metadata");
    } else if (!/^\s+norma:\s*pt-pt\s*$/m.test(body)) {
      errors.push("SKILL.md: metadata.norma: pt-pt em falta");
    }
    if (nameM && nameM[1].trim() !== path.basename(root)) {
      warnings.push(`name (${nameM[1].trim()}) difere do nome da pasta (${path.basename(root)})`);
    }
  }
  for (const sec of [
    "Regras Obrigatórias",
    "Árvore de Decisão",
    "Formato de Saída",
    "Exemplo de Aplicação",
    "Referências (DOI)",
  ]) {
    if (!skill.includes(sec)) errors.push(`SKILL.md: secção em falta: ${sec}`);
  }
  const refsInSkill = [...skill.matchAll(/`(references\/[^`]+\.md)`/g)].map((m) => m[1]);
  for (const r of new Set(refsInSkill)) {
    if (!fs.existsSync(path.join(root, r))) errors.push(`SKILL.md referencia ficheiro inexistente: ${r}`);
  }
  for (const f of allFiles.filter((f) => f.startsWith("references/") && f.endsWith(".md"))) {
    if (!refsInSkill.includes(f)) warnings.push(`references não indexado no SKILL.md: ${f}`);
  }
  for (const ref of ["references/08-poder-e-erros-comuns.md", "references/templates/relatorio.md"]) {
    if (!skill.includes(ref)) errors.push(`SKILL.md não referencia: ${ref}`);
  }
  for (const sec of ["Poder Estatístico e Tamanho de Amostra", "Erros Comuns a Evitar"]) {
    if (!skill.includes(sec)) errors.push(`SKILL.md: secção em falta: ${sec}`);
  }
}

for (const f of allFiles.filter((f) => /^references\/0\d-.*\.md$/.test(f))) {
  const t = texts[f] ?? readText(f);
  if (!t) continue;
  for (const key of ["**Porquê:**", "**Como:**", "**Conclusões:**"]) {
    if (!t.includes(key)) errors.push(`${f}: campo em falta: ${key}`);
  }
  if (!/^## \d+\.\d+/m.test(t)) errors.push(`${f}: sem secções ## N.N`);
}

if (readme) {
  for (const s of [
    "install.sh",
    "install.ps1",
    "ExecutionPolicy",
    "@stats-skills-pt",
    "Exemplo de saída",
    "LICENSE",
    "Agent Skills",
    "Claude Code",
    "Codex CLI",
    "Gemini CLI",
    "GitHub Copilot",
    ".agents/skills/",
    "--project",
    "verify_formulas.py",
  ]) {
    if (!readme.includes(s)) errors.push(`README não menciona: ${s}`);
  }
}

const installTargets = ["opencode", "claude", "codex", "gemini", "cursor", "copilot", "agents", "all"];
for (const f of ["install.ps1", "install.sh"]) {
  const t = texts[f];
  if (!t) continue;
  if (!t.includes("references")) errors.push(`${f} não copia references/`);
  if (!t.includes(".bak")) errors.push(`${f} não cria backup .bak`);
  for (const target of installTargets) {
    if (!t.includes(target)) errors.push(`${f} não suporta o alvo: ${target}`);
  }
  if (f === "install.sh") {
    if (!t.startsWith("#!/usr/bin/env bash")) errors.push("install.sh sem shebang");
    if (!t.includes("--project")) errors.push("install.sh sem opção --project");
  } else if (!/-(Project|project)/.test(t)) {
    errors.push("install.ps1 sem opção -Project");
  }
}

for (const f of ["README.md", "SKILL.md", "CONTRIBUTING.md", "CHANGELOG.md"]) {
  const t = texts[f];
  if (!t) continue;
  for (const m of t.matchAll(/\[[^\]]*\]\(([^)]+)\)/g)) {
    const target = m[1].split("#")[0].trim();
    if (!target || /^(https?:|mailto:|#)/.test(target)) continue;
    if (!fs.existsSync(path.join(root, target))) errors.push(`${f}: link relativo quebrado: ${m[1]}`);
  }
}

const csv = texts["examples/dataset_sintetico.csv"];
if (csv) {
  const lines = csv.trim().split(/\r?\n/);
  if (lines[0] !== "grupo,genero,autoeficacia,idade") errors.push("dataset: cabeçalho inesperado");
  if (lines.length - 1 !== 40) warnings.push(`dataset: ${lines.length - 1} linhas de dados (esperado 40)`);
}

if (errors.length) {
  console.error("Falhas de validação:");
  for (const e of errors) console.error(" - " + e);
  for (const w of warnings) console.warn(" Aviso: " + w);
  process.exit(1);
}
console.log(`Validação OK (${required.size} ficheiros obrigatórios verificados)`);
for (const w of warnings) console.warn(" Aviso: " + w);
