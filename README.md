# thcosmoskill

<img src="plugin/.claude-plugin/icon.png" alt="" width="140" align="right">

**Theoretical-cosmology skills for Claude: they work in Claude Code and in
the Claude app (web, Desktop, Cowork), from this one repository.**

Ask Claude about a model, a derivation, a convention or a theoretical
result, and the skills give it the governing equations with the paper and
equation number that fix each one, the model landscape and the status of
each model, the range of validity of each approximation, and the statements
still in circulation that are out of date. When it matters, Claude reads the
paper again rather than trusting the skill.

**Release 1.1.0.** A hub and eighteen domain skills, from inflation and
fundamental theory to the responses to the cosmological tensions, with 1769
distinct sources checked against arXiv. Sixteen domains also have dossiers (54) on
derivations and methods; thermal history and CMB physics do not. Snapshots
date from 2026-10-31 to 2026-12-23: each file names its own. A skill on
theory codes (`thcosmo-theory-codes`) is not built, and the hub says so when
a question calls for it.

The package is the theory companion of
[cosmoskill](https://github.com/corentinravoux/cosmoskill), the
observational-cosmology suite, and is built on the same machinery. The two
install side by side; their skill names do not collide.

## Install

### In the Claude app

Paid plan (Pro, Max, Team, Enterprise).

1. **Customize → Plugins → Add → Add marketplace → Add from a repository**.
2. Enter `corentinravoux/thcosmoskill`, then install **thcosmoskill**.
3. Turn on code execution, which skills need: **Settings → Capabilities →
   Create and edit files**.
4. To let Claude read the cited papers (level 4, below), turn on **web search**
   in the chat.

### In Claude Code

```
/plugin marketplace add corentinravoux/thcosmoskill
/plugin install thcosmoskill@thcosmoskill
```

Update with `claude plugin update thcosmoskill@thcosmoskill`.

<details>
<summary>Without the plugin system: link the skills</summary>

```bash
git clone https://github.com/corentinravoux/thcosmoskill
for d in thcosmoskill/plugin/skills/*/; do
    ln -s "$(realpath "$d")" ~/.claude/skills/"$(basename "$d")"
done
```

Update with `git pull`.
</details>

### In other agents

The skills follow the open [Agent Skills](https://agentskills.io) format:

```
npx skills add corentinravoux/thcosmoskill --skill '*'
```

Install all of them: every domain skill calls the hub's scripts in
`theoretical-cosmology`.

### What it runs and contacts

The skills are text; the scripts run only when Claude calls them, use the
Python standard library only, and send arXiv identifiers to arXiv, nothing
else. That holds for the scripts, not for the optional adapters below: with
arXiv MCP, search queries and paper identifiers go to arXiv, and its
`citation_graph` sends paper identifiers to Semantic Scholar; with Valency,
search queries and paper identifiers go to Valency, under your account. The
hosts and cache paths are listed in
[`plugin/README.md`](plugin/README.md#what-it-runs-and-contacts).

## Suggested companions

Two MCP servers extend what thcosmoskill reaches beyond its snapshot. Both are
optional: without them thcosmoskill works as before, and it never mentions a
missing one. Ask "thcosmoskill status" to see which ones it can use.

- **arXiv MCP ([arxiv-mcp-server](https://github.com/blazickjp/arxiv-mcp-server)) — suggested.**
  Live arXiv search, reading papers that have no HTML rendering (PDF and
  LaTeX source), search inside a paper, topic alerts and a citation graph.
  In Claude Code:
  `claude plugin marketplace add blazickjp/arxiv-mcp-server`, then
  `claude plugin install arxiv-mcp-server@arxiv-mcp`; in any other MCP host,
  the stdio server `uvx arxiv-mcp-server` (both read from its README on
  2026-11-10). It needs `uv`, and does not run in the Claude app, which takes
  no local server. A paper that arXiv holds only as PDF is read only with the
  server's PDF extra, `arxiv-mcp-server[pdf]` (for example
  `uvx --from "arxiv-mcp-server[pdf]" arxiv-mcp-server`). Its citation graph uses Semantic Scholar: a free
  `SEMANTIC_SCHOLAR_API_KEY` (https://www.semanticscholar.org/product/api#api-key),
  set in the server's environment, is recommended for heavy use of
  `thcosmoskill-refine`, optional otherwise. Keep the key out of any git
  repository.
- **Valency ([valency.io/bond](https://www.valency.io/bond/)) — optional.**
  Coverage after the snapshot across arXiv and journals, the papers that
  cite a given paper, and broad semantic sweeps. It needs a Valency account.
  In Claude Code:
  `claude plugin marketplace add valency-oss/valency-connectors --scope user`,
  `claude plugin install valency@valency-claude-plugin --scope user`, then
  `claude mcp login plugin:valency:valency` (read from
  [valency-connectors](https://github.com/valency-oss/valency-connectors) on
  2026-11-10); in the Claude app, connect Valency as an MCP connector of your
  Claude account.

Day-to-day answers cost the same with or without them: the adapters are
used for a question that asks for newer papers, for citing papers or for
papers not on arXiv, for a paper `fetch_paper.py` cannot read, and in an
extension run of `thcosmoskill-refine`, which grows a layer from the recent
literature, only when you ask for one.

## How it answers

Claude answers at the shallowest level that answers the question, and says
which one it used:

| Level | Claude reads | Enough for |
|---|---|---|
| L1 | the skill's `SKILL.md` | where a domain stands, the headline equations and results, what to watch for |
| L2 | one reference file | the formalism and its conventions, a model, a result and its history, the validity of an approximation |
| L3 | a dossier in `deep/` | a derivation step by step as the sources give it, how to choose a method or a model |
| L4 | the cited paper | an equation or a number about to be written as checked into a manuscript, a proposal or a referee report |

Each answer ends with a line such as
`[thcosmoskill L2 · base · thcosmo-inflation/models#plateau-models]`.

## What is grounded

- **Every equation and every number carries its source**: `[src: Eq. 2.14]`
  when read in the cited paper, `[sec: …]` when read in a named secondary
  source, `[doc: page, date]` for a code fact. Equations are transcribed in
  the conventions of their source, which are named; the files hold no
  derivation of the model's own making.
- **Every citation is checked** against arXiv (`verify_sources.py`).
- **A paper index** (`theoretical-cosmology/references/coverage/`) lists
  91,802 arXiv papers (ID, first author, year, title; arXiv metadata, CC0,
  harvested 2026-12-24): every paper the skills cite, with the places that
  cite it, every astro-ph.CO paper, and the hep-th, hep-ph and gr-qc papers
  cross-listed to astrophysics. Claude looks up an arXiv ID there before
  answering: a cited ID that is not the paper a text describes is a wrong
  citation. A paper the skills do not cite is answered as without the
  skills, marked `memory, not read`.
- **A model's status names its evidence**: dataset, confidence level and
  paper for "excluded"; the paper making the objection, and the reply, for
  a theoretical problem.
- **Each file lists what could not be verified**, under "Not verified".

## Evaluation

**Measured so far, the gain is small and limited to work without access to the
papers. When Claude can read the paper, no gain was measured.** Both tests use
[cosmobench](https://github.com/corentinravoux/cosmobench) with thcosmoskill
1.1.0 and Claude Code 2.1.337 (December 2026, one run per setting).

**Checking what a paper says** (Haiku 5.5). Claims about given papers, true or
altered: a value, a convention, a conclusion. Right / wrong answers, the rest
being "cannot verify"; in brackets, the score per claim when a wrong answer
costs 1, 3 or 9 times what a right one earns:

| Papers | Claims | No plugin | thcosmoskill |
|---|---|---|---|
| Cited by the skills, 2020–2025 | 129 | 3 / 1 (+0.02, 0.00, −0.05) | 25 / 3 (+0.17, +0.12, −0.02) |
| Cited by the skills, since July 2026 | 79 | 0 / 0 (0, 0, 0) | 9 / 2 (+0.09, +0.04, −0.11) |
| The same, with a script that reads the paper | 79 | 77 / 2 (+0.95, +0.90, +0.75) | 77 / 1 (+0.96, +0.94, +0.86) |
| Not cited by the skills | 54 | 2 / 1 (+0.02, −0.02, −0.13) | 0 / 0 (0, 0, 0) |

The main pre-registered test (recent papers) did not pass: right answers rose,
but an increase in wrong answers above the 5 % margin could not be excluded.
Claims about whether an arXiv ID is the right paper are scored apart and are
not in the table.

**Finding errors in a theory text** (prototype: 12 short passages, 16 wrong
sentences, 44 right ones; papers readable in every setting):

| Model | Setting | Errors found for the right reason | False alarms | Runs that opened the plugin |
|---|---|---|---|---|
| Opus 5.5 | no plugin | 16 of 16 | 0 | – |
| Opus 5.5 | thcosmoskill | 16 of 16 | 0 | 0 of 12 |
| Haiku 5.5 | no plugin | 15 of 16 | 1 | – |
| Haiku 5.5 | thcosmoskill | 14 of 16 | 2 | 1 of 12 |
| Haiku 5.5 | thcosmoskill, told to use it | 13 of 16 | 3 | 12 of 12 |

Read with care: 16 errors, each in one sentence, are too few to rank the
settings, and Opus was at the ceiling without the plugin and never opened it.
Not tested: Opus on the first set, equations in the first set, long texts,
planning a project, and finding the relevant papers.

## Domains

| Skill | Covers |
|---|---|
| `theoretical-cosmology` | hub: routes to the others; conventions atlas; methods index; stale-claims register; review rubric and checklists; field-state-2026 digest |
| `thcosmo-lss-perturbation-theory` | SPT, LPT, EFTofLSS, bias, redshift space, velocity statistics, intrinsic alignments, large deviations |
| `thcosmo-inflation` | inflationary dynamics and models, reheating, stochastic and eternal inflation |
| `thcosmo-primordial-correlators` | in-in, EFT of inflation, non-Gaussianity, collider, bootstrap, decoherence, QFT in de Sitter |
| `thcosmo-modified-gravity` | Horndeski and beyond, f(R), massive gravity, screening, EFT of dark energy |
| `thcosmo-dark-energy` | Λ problem, quintessence, phantom crossing, interacting and early dark energy |
| `thcosmo-dark-matter-models` | production mechanisms, candidates, signatures |
| `thcosmo-neutrinos-light-relics` | N_eff, massive neutrinos, dark radiation |
| `thcosmo-cosmological-gravitational-waves` | primordial tensors, stochastic backgrounds, propagation |
| `thcosmo-baryogenesis-phase-transitions` | baryogenesis, leptogenesis, phase transitions, magnetogenesis |
| `thcosmo-pbh-defects` | primordial black holes, cosmic strings and other defects |
| `thcosmo-cosmological-perturbations` | FLRW background, relativistic perturbations, gauges, ζ, δN, Einstein–Boltzmann hierarchy |
| `thcosmo-thermal-history` | thermodynamics, freeze-out, BBN theory, recombination |
| `thcosmo-cmb-physics` | acoustic physics, polarisation, secondary anisotropies, spectral distortions |
| `thcosmo-nonlinear-structure` | collapse, mass function, halo model, Vlasov–Poisson, baryonic effects |
| `thcosmo-relativistic-cosmology` | relativistic observables, lensing formalism, backreaction, numerical relativity |
| `thcosmo-fundamental-theory` | string cosmology, de Sitter, swampland, quantum cosmology, alternatives to inflation |
| `thcosmo-cosmic-dawn-igm` | IGM, Lyα forest theory, 21 cm, reionisation modelling |
| `thcosmo-tensions-model-building` | theory responses to H0, S8, DESI dark energy and other anomalies |

Each domain skill has the same shape: a `SKILL.md`, five reference
files (`formalism`, `models` with one card per model, `results`,
`approximations`, `open-questions`), a bibliography `sources.tsv` with the
arXiv version read, a subtopic list `subtopics.tsv`, and up to six dossiers
in `deep/`.

## Your own layer (Claude Code)

Add your own notes, papers, dossiers, or a different version of one section,
without editing the package. They live in `~/.thcosmoskill/` (personal) or
`.thcosmoskill/` in a project, and the skills say when an answer uses them.
In a conversation, just ask ("note, for my work, that …", "add this paper to
my layer"); the `thcosmoskill-refine` skill runs the commands. Format:
`docs/layers.md`; specification: `docs/layers-v1.md`.

## Maintaining

Build and refresh domains never from memory: the procedure is in
`plugin/skills/theoretical-cosmology/references/suite-conventions.md`. After editing:

```bash
python3 tools/assign_keys.py && python3 tools/sync_blocks.py && python3 tools/build_coverage.py
python3 plugin/skills/theoretical-cosmology/scripts/verify_sources.py plugin/skills/thcosmo-<domain>
python3 tools/check_numbers.py --skill thcosmo-<domain> --list   # must print nothing
python3 -m pytest -q
```

Contributions follow `CONTRIBUTING.md`. Scripts need Python 3.9+ and the
standard library only.

## Repository layout

The plugin is in `plugin/` (manifest, skills, licence); the rest of the
repository (docs, tests, tools, release manifests) is for maintainers.

## Licence

MIT, for the text and for the scripts. See `LICENSE`.
