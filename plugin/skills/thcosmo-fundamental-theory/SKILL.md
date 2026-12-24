---
name: thcosmo-fundamental-theory
description: Use when deriving, checking or reviewing string cosmology and quantum-gravity claims about the early or late universe — moduli stabilisation, KKLT, LVS, anti-brane uplift, de Sitter no-go and swampland conjectures, weak gravity, distance conjecture, TCC, string inflation (monodromy, fibre, brane, DBI), string quintessence, dark dimension, Wheeler–DeWitt, no-boundary and tunnelling wave functions, loop quantum cosmology, dS/CFT and holographic cosmology, bounces, ekpyrosis, string gas.
---

# Fundamental theory and cosmology — expert reference

Snapshot 2026-12-23. Every equation and number names its paper and
the place it was read; no equation or number is derived by an agent.
Conventions: reduced Planck mass and mostly-plus signature in Baumann & McAllister (arXiv:1404.2601), whose equations are cited with their printed book-format numbers (3.113), not the arXiv HTML ones; swampland and TCC bounds in Planck units, TCC results in d dimensions; ħ mostly explicit in quantum cosmology (arXiv:2303.08802). <!-- num: not a value --> Re-read the cited paper before
an equation or a number enters a manuscript.

## File map
<!-- key: file-map -->

| Question | Load |
|---|---|
| Conventions; flux compactification, KKLT and LVS potentials, uplift terms; swampland conjectures (WGC, distance, de Sitter, refined, strong, asymptotic) and TCC; eta problem, brane–antibrane potential, DBI action and sound speed; string quintessence (critical slope, open curvature, several fields, event horizon); Wheeler–DeWitt equation and no-boundary wave function; LQC effective equation; dS/CFT and holographic cosmology; matter bounce, ekpyrosis, string gas | `references/formalism.md` |
| One card per construction: KKLT, LVS, KKLMMT, axion monodromy, fibre and DBI inflation, exponential quintessence, dark dimension, no-boundary and tunnelling states, LQC, holographic cosmology, holographic landscape constraints, matter bounce, ekpyrosis, string gas | `references/models.md` |
| No-go results and the state of de Sitter in string theory; consequences of swampland and TCC for inflation and dark energy; quantum-cosmology theorems; bounce theorems; history of key results | `references/results.md` |
| Validity of α′ and $g_s$ expansions, two-step stabilisation, KKLT and LVS control, uplift additivity, swampland regimes, minisuperspace and saddle points, LQC effective equations, bounce matching; convention traps; referee checklist | `references/approximations.md` |
| Debates (de Sitter in string theory, string theory and DESI, inflation and quantum gravity, no-boundary contour and normalisation, LQC consistency, a holographic dual of de Sitter space, bounces versus inflation), unresolved calculations, misconceptions | `references/open-questions.md` |
| How a KKLT or LVS de Sitter vacuum is built step by step; singular bulk, anti-brane metastability and conifold runaway, nilpotent goldstino, 10D versus 4D gaugino condensation; what the classical no-go theorems assume and how the refined de Sitter and TCC slope bounds follow <!-- num: not a value --> | `deep/kklt-de-sitter-control.md` |
| How the no-boundary and tunnelling wave functions are defined; what Picard–Lefschetz finds for each lapse contour; the perturbative-stability objections and replies | `deep/no-boundary-and-tunnelling.md` |
| How a bounce violates or avoids the NEC; the Horndeski no-go theorem and its loopholes; why single-field ekpyrosis fails and how the entropic mechanism works; anisotropy and mixmaster suppression | `deep/bounces-and-the-null-energy-condition.md` |
| Bibliography with versions read; subtopics and where they come from | `references/sources.tsv`, `references/subtopics.tsv` |

## What an expert holds in mind
<!-- key: what-an-expert-holds-in-mind -->

- KKLT: $K=-3\ln[-i(\rho-\overline{\rho})]$, $W=W_{0}+Ae^{ia\rho}~.$ with a supersymmetric AdS minimum, for $\rho=i\sigma$ and A, a and $W_0$ real with $W_0$ negative, at $W_{0}=-Ae^{-a\,\sigma_{cr}}(1+{2\over 3}\,a\,\sigma_{cr})$ and an anti-D3 uplift $\delta V={8D\over(\rm Im\,\rho)^{3}}$ (arXiv:hep-th/0301240) [src: Eqs. 11, 12, 13, 16]; control needs σ ≫ 1 and aσ > 1, and "it is reasonable to expect that by tuning fluxes one can arrange so that $W_0 \ll 1$" [src: Sect. II.C].
- LVS balances the leading α′ correction, proportional to $W_0^2$ and falling as the inverse cube of the volume, against non-perturbative terms on small cycles with $a_s\tau_s=\ln{\cal V}$; the review assumes $\hat\xi>0$ ("In this section we will assume that $\hat\xi>0$"); the hierarchy "is only possible" for $h^{1,1}_{+}>1$; the further necessary conditions (blow-up cycles, flat directions for $N_b>1$) are in the LVS card of `references/models.md`; it gives a non-supersymmetric AdS minimum, and needs an uplift like KKLT (arXiv:1404.2601) [src: Eqs. 3.118, 3.120 (PDF v1); Sect. 3.3.3].
- Dine–Seiberg: "when corrections are important, they are not computable, and when they are computable, they are not important" (arXiv:1404.2601) [src: Sect. 3.3.3]; the explicit de Sitter candidates of arXiv:2406.13751 and arXiv:2612.06295 are constructed "at leading order in the α′ and g_s expansions" [src: abstracts].
- Anti-brane uplift: numerically constructed, fully backreacted solutions for anti-D3 branes "smeared over the tip of the Klebanov-Strassler throat" exist "only if the number of antibranes does not exceed $g_s M^2 / 93$", M being the RR three-form flux (Lüst 2026, arXiv:2612.25294) [src: abstract].
- Refined de Sitter conjecture: $\left|\nabla V\right|\geq\frac{c}{M_{p}}\cdot V\;,$ (arXiv:1810.05506) [src: Eq. 2] or ${\rm min}\left(\nabla_{i}\nabla_{j}V\right)\leq-\frac{c^{\prime}}{M_{p}^{2}}\cdot V\;,$ [src: Eq. 3], with c, c′ of order one, supported "only in parametrically controlled regimes of string theory" [src: text after Eq. 3]; in field-space asymptotics the strong version has $c=\sqrt{2}$ (arXiv:2603.25797) [src: Eq. 2.77], in 4d according to Andriot's summary [src: Sect. 2.4].
- Distance conjecture: a tower $M(Q)\sim M(P)\,e^{-\lambda\Delta\phi}$ at infinite distance, λ "expected to be an O(1) constant" but not fixed (arXiv:2102.01111) [src: Eq. 6.2 (PDF v2); Sect. 6.2].
- TCC: $\displaystyle\frac{a_{f}}{a_{i}}\cdot l_{pl}<\frac{1}{H_{f}}\Rightarrow\int_{t_{i}}^{t_{f}}Hdt<{\rm\ln}{M_{pl}\over H_{f}}.$ (arXiv:1909.11063) [src: Eq. 2.1 (PDF v5)]; it "forbids long-lived meta-stable dS spaces, but allows sufficiently short-lived ones" [src: abstract]; if inflation is to provide a successful scenario of structure formation, its energy scale must be below $10^9$ GeV, and demanding the correct amplitude of the perturbations then leads to negligible tensors (arXiv:1909.11106) [src: abstract].
- Andriot's 2026 reading: "there is up to now no example of a fully well-controlled 4d de Sitter solution from string theory"; exponential quintessence from string asymptotics is discarded by the latest observations, a matter coupling can give an effective phantom regime (arXiv:2603.25797) [src: Sect. 3.3].
- Critical slope of an exponential potential in flat 4d space: $\text{Acceleration with }P_{\varphi}\quad\Leftrightarrow\quad\lambda<\sqrt{2}\ .$ (arXiv:2603.25797) [src: Eq. 3.15]; for an open universe and steeper potentials some string solutions accelerate forever while approaching $\ddot{a}=0$, but solutions with a radiation and a matter era "have only transient acceleration today" [src: Sects. 3.2.2, 3.2.3].
- String inflation after ACT DR6: the original fibre inflation has a "model prediction satisfying the Planck data [4] but not the more recent ACT data", according to Chakraborty et al. (arXiv:2511.19610) [src: Sect. 5]; brane–antibrane inflation with perturbative stabilisation, matched to Planck data at $N_e\simeq56$, gives $n_s\simeq0.970$, $r\simeq2\times10^{-8}$ (arXiv:2410.00097) [src: Eq. 60, inline].
- Eta problem: $m_{\phi}^{2}=\frac{V(0)}{M_{\rm pl}^{2}}+\cdots=3H^{2}+\cdots\qquad\Rightarrow\qquad\eta=1+\cdots\ .$ for a generic F-term inflaton in ${\cal N}=1$ supergravity (arXiv:1404.2601) [src: Eq. 4.19 (PDF v1)]; "no model is completely successful on all points of the above checklist" [src: Sect. 4.6].
- Wheeler–DeWitt in minisuperspace: $\left[\frac{\hbar^{2}}{48\pi^{4}}\left(\frac{1}{a}\frac{\partial^{2}}{\partial a^{2}}-\frac{6}{a^{3}}\frac{\partial^{2}}{\partial\phi^{2}}\right)-3a+a^{3}V(\phi)\right]\Psi(a,\phi)=0\,.$ (arXiv:2303.08802) [src: Eq. 63]; the no-boundary weight $\displaystyle\Psi^{\star}\Psi\approx e^{\frac{8\pi^{2}}{\hbar H^{2}}}$ [src: Eq. 113], with which "smaller potential values come out as preferred" [src: Sect. 3.2, text after Eq. 113].
- In a minisuperspace calculation with a positive cosmological constant, the Lorentzian path integral with no-boundary conditions has a dominant saddle that "contributes a semiclassical exponential factor which is precisely the inverse of the famous Hartle-Hawking result" (arXiv:1703.02076) [src: abstract]; "the standard no-boundary wave function has a natural expression in terms of a Lorentzian path integral with its contour defined by Picard-Lefschetz theory" (arXiv:1705.05340) [src: abstract].
- LQC, FLRW with a massless scalar field, trajectory followed by the peak of sharply peaked states: $\left[\frac{\dot{a}(t)}{{a(t)}}\right]^{2}=\frac{8\pi G}{3}\rho(t)\left[1-\frac{\rho(t)}{\rho_{\mathrm{max}}}\right],\qquad\rho(t)=\frac{C^{2}}{2a^{6}(t)},$ with $\rho_{\rm{max}}\approx 0.41\,\rho_{{}_{\rm Pl}}$ for the LQG area gap (arXiv:2612.10143) [src: Eq. 2; Sect. 2.2].
- A regular bounce with flat sections in GR requires violating the NEC (arXiv:1603.05834) [src: Sect. V.G]; ekpyrosis uses $V(\phi)\,=-|V_{0}|\exp\left(\sqrt{\frac{2}{p}}\frac{\phi}{m_{\mathrm{Pl}}}\right)$ with $p\ll1$, so w ≫ 1 [src: Eq. 35; Sect. II.D].

## Checks a referee makes
<!-- key: checks-a-referee-makes -->

- The regime of every string-theory claim: order in α′ and $g_s$, $g_sM$, volume, parametric control.
- A de Sitter construction: all moduli stabilised, uplift backreaction and anti-brane bounds addressed.
- A swampland argument: which conjecture, which constant, which regime; never cited as a theorem.
- A quantum-cosmology prediction: contour, lapse range and normalisation stated.
- A bounce: how the NEC is violated and whether that sector is stable; anisotropy through contraction.
- Details and the full list: `references/approximations.md`, last section.

## Errors that recur
<!-- key: errors-that-recur -->

- Citing Baumann & McAllister with arXiv-HTML equation numbers (319, 393) instead of the printed ones (3.113, 4.19) (arXiv:1404.2601). <!-- num: not a value -->
- Calling the 2024–2026 KKLT-type vacua established: they are candidates at leading order in α′ and $g_s$ (arXiv:2406.13751; arXiv:2612.06295) [src: abstracts].
- Stating that the de Sitter conjecture excludes KKLT: the asymptotic version "does not constrain KKLT-like constructions [108] since those vacua are not at parametric control" (arXiv:2102.01111) [src: Sect. 9.1].
- Stating that the TCC forbids de Sitter space outright; it limits its lifetime, $T\leq H_{f}^{-1}\ln(H_f^{-1}).$ for $w\geq-1$ (arXiv:1909.11063) [src: Eq. 2.4 (PDF v5)].
- Using the original de Sitter conjecture (c > 0 for every V > 0) where only the refined or asymptotic version is supported, or the strong version's $c=\sqrt{2}$ away from field-space asymptotics (arXiv:2603.25797) [src: Eq. 2.77]; the refined form is in arXiv:1810.05506 [src: Eqs. 2, 3].
- Treating the LQC effective equation as an EFT: it "tracks the trajectory followed by the peak" of sharply peaked states (arXiv:2612.10143) [src: Sect. 2.2].
- Taking the red tilt as unique to inflation; it arises in the matter bounce and string gas cosmology (arXiv:1603.05834) [src: Sect. VI].
- Mixing $\ell_s$ and $M_s$ definitions that differ by 2π (arXiv:1404.2601, Notation and Conventions), or 4d and d-dimensional TCC constants (arXiv:1909.11063, Sect. 3.1).

## Related skills
<!-- key: related-skills -->

- `thcosmo-inflation`: inflation models without a UV embedding (Starobinsky, Higgs, α-attractors), slow roll, reheating, $n_s$–$r$ status after ACT DR6. Here only string embeddings and the swampland and TCC constraints on inflation.
- `thcosmo-primordial-correlators`: QFT in de Sitter as a calculational framework, the wave function of the universe as a generator of correlators, cosmological bootstrap, non-Gaussianity of DBI and monodromy features. Here dS/CFT only as a proposal for quantum gravity in de Sitter.
- `thcosmo-dark-energy`: quintessence model building, phantom crossing, interacting dark energy after DESI; here only string realisations and swampland bounds.
- `thcosmo-cosmological-gravitational-waves`: tensor spectra of bounces and ekpyrosis as gravitational-wave sources.
- `thcosmo-pbh-defects`: cosmic strings from brane inflation and string theory.
- `theoretical-cosmology` (hub): conventions atlas, stale-claims register.
- cosmoskill `cosmo-inflation-primordial` (measured $n_s$, r, features), `cosmo-dark-energy-modified-gravity` (measured $w_0w_a$), `cosmo-cmb` ($A_L$, large-angle anomalies), `cosmo-tensions-anomalies`.

<!-- thcosmoskill:block:start — generated by tools/sync_blocks.py, do not edit by hand -->
## Levels and layers
<!-- key: levels-and-layers -->

Answer at the lowest level that answers the question, then stop.

| Level | Read | Holds |
|---|---|---|
| L1 | this file only | the headline equations and values, the state of the domain, the checks a referee makes, the errors that recur |
| L2 | one file of `references/` | what this file does not hold: the formalism and its conventions, the model landscape, other results and their history, the validity of each approximation, open questions |
| L3 | one dossier of `deep/` | how a result is obtained and how to choose a method |
| L4 | the cited paper itself | what L1 to L3 quote; required before an equation or a number is written as checked into a manuscript, a proposal or a referee report, and when two statements of the skills disagree |

Sizes, in thousands of tokens: L1 6k; approximations 4k; formalism 15k; models 15k; open 4k; results 4k; deep/bounces-and-the-null-energy-condition 9k; deep/kklt-de-sitter-control 15k; deep/no-boundary-and-tunnelling 8k.

Not swept for newer papers since the snapshot at the top of this file.

- L2: when the file map names several files, search them for the term
  before reading, and read only the passage.
- L4 starts from the L2 entry: its citation and flag say where to look. Read
  the paper with
  `python3 "${CLAUDE_SKILL_DIR}"/../*theoretical-cosmology/scripts/fetch_paper.py <arXiv id>`
  (`--abstract`, `--outline`, `--section`, `--grep`). `${CLAUDE_SKILL_DIR}` is
  the folder of this file; if it reaches you unexpanded, write that folder's
  path in its place. If the script reports that the paper has no HTML
  rendering, and a tool named `get_paper_latex` or `read_paper` is among
  your tools (loaded or deferred), read the paper with that tool. Otherwise,
  if the script cannot run, or reports that arXiv cannot be reached, do not
  run it again: read `https://arxiv.org/abs/<id>` or
  `https://arxiv.org/html/<id>` with a web tool if you have one. If the paper
  cannot be read, say that L4 was not done.
- Look up a paper: Grep its arXiv ID in the directory
  `"${CLAUDE_SKILL_DIR}"/../*theoretical-cosmology/references/coverage/`
  before answering from memory. A line gives the paper (ID, first author,
  year, title), then the places of the skills that cite it, lowest level
  first: read the one the question needs. An entry flagged `[src: …]`
  settles a check at its level, named with its file and key, and L4 confirms
  it. An entry flagged `[sec: …]` (read in another paper) or `[der]` does
  not: say so, and read the paper itself.
- Check the ID against its line: if the title, first author or year show
  that the ID is not the paper the text describes, the citation is wrong,
  whatever you recall of the result. The line tells which paper an ID is,
  not what the paper found.
- A line without places, or no line: the skills do not cite the paper,
  which is no evidence about it (the index holds the papers the skills cite,
  every astro-ph.CO paper, and the hep-th, hep-ph and gr-qc papers
  cross-listed to astrophysics; of the astro-ph papers from before 2009, only
  those cross-listed to these three). Answer as you would without the skills:
  what you know of the paper, marked `memory, not read`, with how sure you
  are (50–100 %), and what to read to settle it. If you do not know the
  paper, say you cannot verify it; a guess is not a verdict. An arXiv ID
  recalled from memory is often wrong: be less sure of the ID than of the
  result.
- An equation from memory is given with the conventions it assumes. Before
  calling an equation of a text wrong, compare its conventions with the
  source's: a sign or a factor may come from the metric signature, the
  curvature sign, the Planck mass or the Fourier normalisation.
- An equation or a value from memory never goes into a manuscript, a
  proposal or a referee report as checked: write it there as "to check
  against <paper>". If the asker wants strict provenance, give no content
  from memory.
- When you check claims, give each verdict its source (L1–L3 with the file
  and key, L4 with the paper and place, or `memory, not read`) and how sure
  you are.
- Papers newer than the sweep date above, papers that cite a given paper,
  and papers not on arXiv are outward tasks. Only when the question asks for
  them, follow `references/adapters.md` of the hub `theoretical-cosmology`.
  Never name a tool that is not among your tools.
- Quote a number or an equation only with its paper and the place it was
  read (an equation with its equation number), or, for a code fact, its
  `[doc]` page and read date, as the skill gives them, or mark it `memory,
  not read`; the skill holds no
  number and no equation of its own making. State the conventions the
  equation assumes (metric signature, units, Fourier and normalisation
  conventions) when the skill gives them. A formula may be applied, or a
  derivation carried out, for the asker; label the result as derived.

Local layers: if a directory `.thcosmoskill/` exists in the working directory,
in one of its parents, or in the home directory, or if `THCOSMOSKILL_HOME` is
set, run
`python3 "${CLAUDE_SKILL_DIR}"/../*theoretical-cosmology/scripts/layers.py thcosmo-fundamental-theory`
and read what it prints before answering. A note applies when its subject is
the question's; you need not open the section it is attached to. An
override replaces its base section for this researcher: use it, and quote
the base value beside it, both labelled. A suppressed section is left out
and named as suppressed; use it only when the question asks for that
section's own content, and then say that the layer hides it. Say which
statements come from a local layer.

End the answer with one line, `<file>` being `skill` for this file or the
name of the reference file without extension:
`[thcosmoskill L<level> · <base, personal, project, or several joined by +> · thcosmo-fundamental-theory/<file>#<key>]`
The key is the comment under the heading of the section used; leave `#<key>`
out if you did not read that heading. At L4, put the paper and the place
read instead: `arXiv:<id>, <abstract or section>`. For an answer from
memory, write `[thcosmoskill — not cited by the skills; memory, not read]`.
<!-- thcosmoskill:block:end -->
