# Changelog

Each release names the commit it was cut from. The plans that set each step
and the record of every gate (the gate log) are kept by the maintainers
outside the repository since 2026-11-20; paths under `docs/` in the entries
below refer to the repository before that move.

## 1.1.0 — 2026-12-24

A paper the skills do not cite no longer stops the answer, and a paper index lets the model
check that a cited arXiv ID is the paper a text describes. Port of cosmoskill 1.2 and 1.3,
adapted to theory; not yet benchmarked for thcosmoskill. The content of the domains is unchanged.
Manifest `releases/1.1.0.tsv` (23 sections changed, 0 added, 0 moved, 0 retired, against `v1.0.0`).

- **Paper index.** `theoretical-cosmology/references/coverage/`: 91,802 arXiv papers, one line
  each (ID, first author, year, title), with the places of the skills that cite it, lowest level
  first. It holds every paper the skills cite, every astro-ph.CO paper, the hep-th, hep-ph and
  gr-qc papers cross-listed to astrophysics, and the older astro-ph papers cross-listed to one of
  these three (arXiv metadata, CC0, harvested 2026-12-24). `tools/harvest_arxiv.py` harvests,
  `tools/build_coverage.py` writes. Compared with arXiv's search for three periods (2005, 2018,
  2026; 619 papers): none missing.
- **Look up, then check the ID.** The skills look an arXiv ID up in the index before answering
  from memory. If the title, author or year is not that of the paper a text describes, the
  citation is wrong. The line tells which paper an ID is, not what the paper found.
- **A paper the skills do not cite is silent, not negative.** The rule "say that L4 was required
  and not done; never give its content from memory" is gone. The model answers as it would without
  the skills, marked `memory, not read`, with how sure it is and what to read, or says it cannot
  verify. An equation or a value from memory still never goes into a manuscript, a proposal or a
  referee report as checked. Strict provenance when the asker wants it.
- **Conventions before errors.** An equation from memory is given with the conventions it
  assumes, and a sign or a factor is compared for a difference of convention before an equation
  is called wrong.
- **What settles a check.** An entry read in its own paper (`[src]`) settles a check at its level,
  and L4 confirms it; an entry read in another paper (`[sec]`) or reasoned (`[der]`) does not.
  Each verdict gives its source and how sure the model is.
- **Hub.** The description names citation checks, so that they load the hub. On a topic not
  covered, the model answers from its own knowledge and says so, without asking first.
- Tests: `test_coverage.py`, `test_rule_text.py`.

## 1.0.0 — 2026-12-24

First full release: a hub and eighteen domain skills, 54 dossiers, 1769
distinct sources checked against arXiv. Since 0.8.0 the work went into the
quality of what was there. Manifest `releases/1.0.0.tsv` (1 section added,
215 changed, none moved or retired, against `v0.8.0`).

- **Original papers credited.** In gravitational waves, baryogenesis and
  cosmological perturbations, about 230 edits, most of which name the paper
  that prints a result where a review alone was cited. The most cited first
  author went from 23 to 16 %, from 18 to 13 % and from 19 to 15 % of the
  citations. Six skills keep a first author slightly to clearly above 15 %
  (thermal history 23 %, CMB physics 21 %, the others about 16 % or less).
- **Errors corrected on the way**, among them: the relation between two
  second-order definitions of ζ, which the skill said no paper gives; the
  range of validity of the gravitational-wave amplitude from an axion
  coupled to gauge fields, and the powers of H in its non-Gaussianity; the
  one-flavour condition of the neutrino-mass bound from leptogenesis.
- **Newer versions of cited papers.** 30 papers compared with their latest
  arXiv version. The no-go claim for phantom crossing of arXiv:2610.14354
  was withdrawn by its author and is no longer given as a result.
- **New.** Relative velocity of baryons and dark matter (cosmic dawn); the
  2022 fit of the fuzzy-dark-matter cut-off by Passaglia & Hu; eleven more
  entries in the register of printed slips and superseded claims.
- **Places.** Section numbers that came from arXiv's web version replaced by
  the printed ones for about ten more papers.
- **Hub.** Every citation of the hub now has its row in `sources.tsv` (331
  were missing).
- **Icon** for the plugin listing (`tools/make_icon.py`).
- **Check.** Every changed line was re-read in the cited paper by an
  independent reviewer: 9 rows wrong of 473, then 7 of 187, fixed. Most were
  wording, scope or section numbers, so a few of that kind are likely to
  remain elsewhere: read the paper before an equation or a number goes into
  a manuscript.
- **Not covered.** Theory codes; dossiers for thermal history and CMB
  physics.

## 0.8.0 — 2026-12-23

Wave 6: the last planned domain, and the hub completed for it. Manifest
`releases/0.8.0.tsv` (113 sections added, 49 changed, none moved or
retired, against `v0.7.0`).

- **`thcosmo-tensions-model-building`** (new; 12 subtopics, 214 sources,
  three dossiers): what a solution of the Hubble tension must satisfy, one
  card per class of response with its support, critique and theoretical
  cost, the three published uniform comparisons of models, tension and
  model-comparison metrics and where they disagree, the neutrino-mass,
  optical-depth and S8 debates, other anomalies in brief. The dossiers
  cover the necessary conditions, why published limits on axion-like early
  dark energy differ, and the CMB–BAO mismatch and its readings.
- **Hub.** Recurrent slips, referee checklists, methods index, stale claims
  and the field-state digest now cover the eighteen domains. 18 more printed
  slips or internal inconsistencies of papers in `stale-claims.md`.
- **Other domains.** Recent papers added on magnetic fields and the Hubble
  tension, the optical depth, modified recombination, Majorons and sterile
  neutrinos.
- **Places.** Section labels taken from arXiv's web version replaced by the
  printed ones ("Sect. V.A", not "V.1") in ten files. Labels "(planned)"
  that 0.7.0 still showed for built domains removed.
- **Check.** Every line of the last additions to the domain and every line
  added to the hub was re-read in the cited paper by an independent
  reviewer: 4 errors in 124 rows and 5 in 97, fixed. The domain's first draw
  failed (15 of 196 statements, mostly written from abstracts); all its
  statements were then checked again. The last draws found 4 wording errors
  in 228 statements, and 6 in 307 for the dossiers, fixed, so a few of that
  kind are likely to remain.
- **Thin.** The part on other anomalies gives one or two responses each.

## 0.7.0 — 2026-12-23

Wave 5: two new domains, and the hub completed for them. Manifest
`releases/0.7.0.tsv` (227 sections added,
20 changed, none moved or retired, against `v0.6.0`).

- **`thcosmo-fundamental-theory`** (new; 10 subtopics, 122 sources, three
  dossiers): moduli stabilisation, de Sitter constructions and their
  critiques, swampland conjectures, trans-Planckian censorship, string
  inflation and quintessence, the no-boundary and tunnelling states, loop
  quantum cosmology, cosmological holography, bounces and ekpyrosis.
- **`thcosmo-cosmic-dawn-igm`** (new; 14 subtopics, 174 sources, three
  dossiers): thermal and ionisation state of the intergalactic medium, Lyα
  forest theory and its effective field theory, ultraviolet background,
  21 cm spin temperature, global signal, power spectrum and forest,
  Population III feedback, clumping, bubble models and photon conservation.
- **Hub.** Recurrent slips, referee checklists, methods index, stale claims
  and the field-state digest now cover the seventeen domains.
- **Printed slips in the literature.** 28 more rows in `stale-claims.md`. The
  one to know: the coefficient 1.12 in the common fit of the Lyα coupling
  suppression, $S_\alpha$ (0.803 in its other form), is not the first-order
  term it is said to keep; 1.79 is.
- **Author credits.** "et al." on one- and two-author papers corrected in all
  skills, against the arXiv author lists.
- **Check.** Every line added to the hub was re-read in the cited paper by an
  independent reviewer: 3 wording errors in 121 rows, fixed. The two domains
  and their dossiers went through independent draws until the last found no
  equation or number error; those last draws found up to 3 wording slips in
  59 items (a dropped hedge, condition or place), fixed, so a few more of
  that kind are likely to remain.

## 0.6.0 — 2026-12-21

Hub completed after wave 4. Manifest `releases/0.6.0.tsv` (36 sections added,
38 changed, none moved or retired, against `v0.5.2`).

- **Review rubric.** "Recurrent slips": for each of the fifteen domains, the
  errors its skill records, each with the paper that corrects it.
- **Review checklists.** One referee checklist per domain, condensed from
  each skill's "Checks a referee makes", with pointers to the domain files.
- **Methods index.** Complete for the fifteen domains (98 methods), with an
  anchor paper per method; no home is "planned" any more.
- **Stale claims.** Corrected statements and printed slips of the eleven
  domains not covered before (64 rows, 10 errata).
- **Field state 2026** (`references/field-state-2026.md`, new): a short
  cross-domain digest of the results and open problems an expert holds in
  mind, each with its paper and place; the domain skills supersede it.
- **Domain corrections.** Statements the hub took from domain skills were
  re-read in print; about twenty domain statements regained a dropped hedge,
  scope or dataset, or a quote as printed (e.g. van Daalen et al. "k ≳ 70 h
  Mpc⁻¹", the Bakx et al. halo-shape scope, the NANOGrav "at this stage"),
  and the thermal-history lithium quote now follows the printed v3.
- **Check.** Every hub addition was re-read in the cited paper; two
  independent draws followed. The last found no number, equation or random-draw
  error and six wording or place slips among the items the tools could not
  pass, all fixed.

## 0.5.2 — 2026-12-17

Correction release: the line-by-line verification announced in 0.5.1.
Manifest `releases/0.5.2.tsv` (103 sections changed, none added,
moved or retired, against `v0.5.1`). No statement content changed beyond
its places and quoted text.

- **Every edited line verified.** Each of the 1,603 lines edited by the
  0.5.1 audit that cites a paper whose print numbers differently from its
  HTML was read in full against the printed PDF of the cited version; 111
  places fixed. Classes: a second label of a pair, list or range left in
  HTML numbering ("II.B–II.3"); labels converted with the map of another
  paper cited on the same line, now restored; quotes of papers printed
  author-year that carried HTML bracket numbers or the HTML's reordered
  "(X, e.g.)"; footnotes printed with symbols (†, ‡, +) cited by HTML
  count; "text after Fig. n" locators following the HTML float order;
  figures numbered by chapter (Figure 5.9); displays the print numbers and
  the HTML leaves unnumbered; an offset kernel set (Bernardeau et al.
  2002, (611)–(613)); quotes the HTML garbled and the print does not.
- **Check.** A fresh draw of 59 whole lines found no conversion error;
  three older place slips (two locators, one range end) and one quote taken
  from the arXiv listing abstract instead of the printed one, all fixed.
  Tables keep arabic numbers where revtex prints "TABLE I".

## 0.5.1 — 2026-12-15

Correction release: equation, section and reference numbers given as
printed. Manifest `releases/0.5.1.tsv` (801 sections changed, none added,
moved or retired, against `v0.5.0`). No statement content changed beyond
its places and quoted numbers.

- **Printed numbering, package-wide.** The arXiv HTML rendering numbers
  about half of the cited papers differently from the printed PDF:
  appendix equations continued as integers where the print has (A1),
  section-numbered equations flattened ((2.7) shown as 7), offsets where
  the HTML numbers a display the print leaves unnumbered (or the
  reverse), revtex subsections shown as II.3 where the print has II.C,
  arabic sections shown as roman, bibliography numbers shifted or
  reordered. All 651 cited papers were compared with the printed PDF of
  the cited version; about 3,400 places now give the printed label,
  `Eq. n (PDF vN)` where it differs from the HTML, and quotes carry the
  printed in-text numbers.
- **Known residual.** Three independent checks of 59 random changes found
  every changed label right in the last one, but some edited lines still
  carry another label of the same or a neighbouring paper in HTML
  numbering (7 of 59 lines; those seven fixed). A line-by-line
  verification of every edited line is the next maintenance step. Figure
  and table numbers were not audited (some reviews number figures by
  chapter, e.g. Figure 5.8).
- **Tools.** `check_numbers` skips parenthesised equation labels
  ("Eq. (2.16)"); `check_transcription` compares an arabic section flag
  with a roman HTML heading converted. Places marked `(PDF vN)` are not
  compared with the HTML by `check_transcription` (reported unreadable).

## 0.5.0 — 2026-12-11

Waves 3 and 4: five domain skills built, three domains deepened, and the
equation places of renumbering papers given as printed. Manifest
`releases/0.5.0.tsv` (389 sections added, 103 changed, none moved or
retired, against `v0.4.0`).

- **New domain skills** (each through gates G1 and G2):
  `thcosmo-cosmological-perturbations` (FLRW background, gauges, ζ, δN,
  Einstein–Boltzmann hierarchy), `thcosmo-thermal-history` (freeze-out, BBN
  theory, recombination), `thcosmo-cmb-physics` (acoustic physics,
  polarisation, secondary anisotropies, spectral distortions),
  `thcosmo-nonlinear-structure` (collapse, mass function, halo model,
  Vlasov–Poisson, baryonic effects) and `thcosmo-relativistic-cosmology`
  (relativistic number counts, wide-angle terms, lensing beyond Born,
  averaging and backreaction, LTB and Szekeres, numerical relativity,
  relativistic N-body). The hub routes to fifteen built domains.
- **Dossiers** (each through G3): cosmological perturbations (three),
  nonlinear structure (excursion sets and the peak-background split;
  halo-model construction), relativistic cosmology (number-count
  derivation with wide-angle terms; post-Born lensing; averaging and
  backreaction).
- **Deepening runs** (each through G2): cosmological perturbations
  (distances and horizons, second order, Bianchi I); relativistic cosmology
  (second-order number counts and the light-cone bispectrum, averages of
  distances and fluxes, timescape equations).
- **Strict qualifier sweeps** (hedges, conditions, scope, places,
  attributions, credits on equations) of `thcosmo-inflation` and the new
  skills, and a side-findings pass over cmb-physics, inflation and
  perturbations.
- **Printed equation numbering.** For some papers the arXiv HTML rendering
  numbers equations differently from the printed paper (an offset, or
  section labels such as (2.7) shown as (7), or no tags). Places of such
  papers in `thcosmo-relativistic-cosmology` are given as printed,
  `Eq. n (PDF vN)`, with sections as printed; the automatic transcription
  check compares with the HTML and reads these places as unreadable. Other
  skills have not yet been audited for this.
- **Stale-claims register**: printed slips confirmed at source and added
  for, among others, Durrer, Malik & Wands, Seljak & Zaldarriaga, Baumann,
  Nakamura, Einasto, Hui et al., Musso & Sheth, Seljak, Challinor & Lewis,
  Cooray & Hu, Petri et al., Breton & Fleury and Wiltshire.
- **Tools**: the default archive path of `--write` moved to the
  maintainers' archive.

## 0.4.0 — 2026-11-20

The adapters and extension runs of cosmoskill 1.1.0, ported, and the
maintainer files moved out of the repository. Manifest `releases/0.4.0.tsv`
(9 sections added, 17 changed, none moved or retired, against `435ce96`).
No research content changed.

- **Adapters.** arXiv MCP (`arxiv-mcp-server`, suggested) and Valency
  (optional) are used when their tools are among Claude's tools, in a fixed
  order per task, and switch off silently when absent: no answer mentions a
  missing adapter, and with neither installed the suite behaves as 0.3.0.
  The hub's new `references/adapters.md` holds the routes, the day-to-day
  budget, the refusal rules, the silence rule, the status check
  ("thcosmoskill status") and what each adapter sends; for theory it adds
  that an equation read in arXiv MCP's LaTeX source is quoted with the
  equation number the paper prints. It is read only for an outward task.
- **Level block.** At L4, a paper without an HTML rendering is read with
  arXiv MCP when it is among the tools, before the web-tool fallback. Each
  block gains its sweep line ("Not swept for newer papers since the
  snapshot ...") and one sentence routing outward tasks to `adapters.md`.
- **Extension run** in `thcosmoskill-refine`, on request only, and **sweep
  records** (the hub's `references/sweeps.tsv`, empty in this release,
  written by `promote.py <skill> sweep` and rendered by
  `tools/sync_blocks.py`); the owner's route for strengthening the base is
  in `suite-conventions.md`.
- **Layer additions** (`docs/layers-v1.md`, section 7): `--via
  valency|arxiv-mcp|web` and a `via:` meta line; `<skill>/found-via.tsv` and
  `layers.py found`; `<skill>/_progress.md` and `layers.py progress`;
  `<skill>/sweeps.tsv` and `layers.py sweep`. `verify_sources.cited_ids`
  skips `_`-prefixed files.
- **READMEs**: suggested companions, a host-table row, what each adapter
  sends.
- **Scenario checks** (self-tests, not evidence of quality): with no
  adapter, an N_eff question answered from L3 without web search and
  without naming an adapter; the status check prints the status line and
  the install lines of `adapters.md`. Runs with adapters were done for
  cosmoskill 1.1.0 on the same machinery and not repeated.
- For layer users: every block's `levels-and-layers` section changed (sweep
  line, L4 step, outward-task sentence), so `sync_layers.py` reports the
  entries attached to it as `changed`; the hub's `hub-files` and
  `refreshing-a-domain` changed too.
- Maintainer files moved out of the repository: plans and decisions,
  specs, domain scopes and anchor papers, agent briefs, gate log, G2/G3
  sheets, gap audits, transcription and place reports, run prompts (all of
  `docs/` except `layers.md` and `layers-v1.md`). Skill text that pointed to
  them now says "the maintainers' archive". `tools/check_transcription.py`
  and `tools/check_places.py --write` save their reports there
  (`THCOSMOSKILL_ARCHIVE`). `.gitignore` excludes `CLAUDE.md`, `.claude/`
  and `.superpowers/`.

## 0.3.0 — 2026-11-20

Waves W1 and W2: six domain skills added, dossiers for every built domain,
and a strict reading of hedges at every gate. Plan:
`docs/plans/2026-10-30-plan-v2.md`, stage 5; every gate in
`docs/history/tests/gate-log.md`; manifest `releases/0.3.0.tsv` (841
sections added, 23 changed, none moved or retired, against `d69c4d3`).

- **New domains**: `thcosmo-dark-energy`, `thcosmo-dark-matter-models`,
  `thcosmo-neutrinos-light-relics` (W1);
  `thcosmo-cosmological-gravitational-waves`,
  `thcosmo-baryogenesis-phase-transitions`, `thcosmo-pbh-defects` (W2).
  Each passed G1 (tools) and G2 (re-read in the papers).
- **Dossiers**: 37 in all, three to six per domain, each answering the
  gap-audit questions that caused it and gated at G3. **Deepening runs**
  for the thin subtopics of modified gravity, the three W2 domains and the
  light sterile neutrinos.
- **Strict reading (owner decisions D35, D36, in
  `docs/plans/2026-10-30-decisions.md`)**: a dropped hedge, condition,
  premise, range or scope, a wrong place or a wrong attribution counts as
  an error in a draw. A draw that still fails on wording after one full
  qualifier sweep is closed once every error is fixed at source, with the
  residual logged; equation and number errors keep the zero-in-59 rule. The
  dark-energy and dark-matter dossiers were re-gated under this reading.
  The agent briefs carry a mandatory qualifier pass.
- **Hub**: router marks ten domains built; `stale-claims.md` holds 90
  rows, among them the printed slips confirmed at source in W1–W2.
- **Tools**: `check_transcription.py` reads section-prefixed equation
  labels (`II.19`) and attributes an equation to the paper cited before
  it when its flag closes that citation; `latex_norm.py` normalises
  `\mspace` and `\rightarrow`; `verify_sources.py` keeps balanced
  parentheses in DOIs; `sample_statements.py --changed-since` draws a
  deepening's new lines only.
- 1019 sources checked against arXiv; 159 tests pass.

## 0.2.0 — 2026-11-03

First milestone: the hub and four domain skills. Plan:
`docs/plans/2026-10-30-plan-v2.md`, stages 3 and 4; every gate in
`docs/history/tests/gate-log.md`. Owner decision of 2026-11-02: the pilot
review (P2) skipped, the pilot accepted on its gates; pace as fast as
limits allow.

- **`thcosmo-lss-perturbation-theory`** (pilot): SPT, LPT, EFTofLSS, IR
  resummation, bias, redshift space, consistency relations, PNG, velocity
  statistics, intrinsic alignments, large deviations, field-level forward
  models; six dossiers in `deep/`. Gates G1, G2 (59/59), G3 (59/59).
- **`thcosmo-inflation`**: slow roll and flow parameters, single-field
  models, attractors, ultra-slow and constant roll, multi-field, reheating
  and preheating, initial conditions, stochastic and eternal inflation,
  n_s and r after ACT DR6. Gates G1, G2 (59/59).
- **`thcosmo-primordial-correlators`**: in-in, EFT of inflation, shapes,
  consistency relations, collider, bootstrap, features, loops,
  decoherence, QFT in de Sitter. Gates G1, G2 (59/59).
- **`thcosmo-modified-gravity`**: Horndeski to DHOST, f(R), massive
  gravity and bigravity, vector–tensor, teleparallel and f(Q), non-local
  gravity, screening, consistency and positivity, EFT of dark energy, the
  tensor sector, screening in simulations. Gates G1, G2 (59/59).
- **Hub `theoretical-cosmology`**: conventions atlas (G2 59/59); router
  marks the four domains built; `methods-index.md` names the home section
  of each method; `stale-claims.md` holds 26 corrected statements and 17
  printed slips confirmed at source.
- **Brief**: numbers in the form printed, qualitative claims quoted, hedges
  and qualifiers kept (from the G2 and G3 findings).
- 301 sources checked against arXiv; tests pass.
- **For layer users:** `releases/0.2.0.tsv` lists 345 added and 14
  changed sections.

## 0.1.0 — 2026-10-30

Base release: the machinery of cosmoskill 1.0.3, adapted to theoretical
cosmology. No domain skill yet. Plan: `docs/plans/2026-10-30-plan.md`.

- **Hub `theoretical-cosmology`**: router table of the twenty planned
  domains, levels, review rules; skeleton references (`conventions`,
  `review-rubric`, `review-checklists`) and `suite-conventions` with the
  theory file contract (`formalism`, `models`, `results`, `approximations`,
  `open-questions`) and the equation-provenance rules.
- **Scripts** from cosmoskill, renamed: `fetch_paper.py`, `verify_sources.py`
  (source roles `textbook`, `lectures`, `model`, `constraint` added),
  `layers.py`, `sync_layers.py`, `promote.py`; layers in `~/.thcosmoskill/`
  and `.thcosmoskill/`, cache in `~/.cache/thcosmo-skill-verify/`.
- **`thcosmoskill-refine`** with an example layer attached to the hub.
- **Tools and tests** from cosmoskill; the level block states the equation
  rule; layer tests run against the fixture base; 112 tests.
- **Docs**: design, domain scopes and boundary with cosmoskill, research
  brief for theory, 66 verified anchor papers, plan.
