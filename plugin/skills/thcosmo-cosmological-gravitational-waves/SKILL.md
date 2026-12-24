---
name: thcosmo-cosmological-gravitational-waves
description: Use when deriving, checking or reviewing theory of cosmological gravitational-wave backgrounds — Omega_GW, h_c and S_h normalisations, primordial tensors and transfer functions, n_T = -r/8, axion-gauge chiral tensors, preheating, first-order phase-transition templates (alpha, beta/H, v_w, K, sound waves, turbulence), cosmic strings and domain walls, scalar-induced waves and their gauge issue, GW friction and d_L^GW, PTA cosmological interpretations.
---

# Cosmological gravitational waves — expert reference

Snapshot 2026-11-12. Every equation and number names its paper and
the place it was read; no equation or number is derived by an agent.
Conventions: signature (−,+,+,+), conformal time, $ds^{2}=a^{2}(\eta)\,\left[-d\eta^{2}+(\delta_{ij}+h_{ij})\,dx^{i}dx^{j}\right]\,.$ (arXiv:1801.04268) [src: Eq. 62 (PDF v3)], Fourier kernel $e^{-i\mathbf{k}\cdot\mathbf{x}}$ with $d^3k/(2\pi)^3$, polarisation tensors normalised to 2; see `references/formalism.md` and the hub's `references/conventions.md`. <!-- num: not a value --> Re-read the cited paper before
an equation or a number enters a manuscript.

## File map
<!-- key: file-map -->

| Question | Load |
|---|---|
| Conventions; tensor equation of motion; $h_c$, $S_h$, $\Omega_{\rm GW}$ and redshifting; inflationary tensor spectrum and transfer function; axion–gauge-field production; preheating; phase-transition parameters and templates; string loops and domain walls; scalar-induced kernels; friction and $d_L^{\rm GW}$ | `references/formalism.md` |
| One card per source: slow-roll inflation, axion inflation, preheating by parametric resonance, gauge preheating, oscillons, sound-wave and supercooled transitions, cosmic strings, biased domain walls, scalar-induced waves; their status | `references/models.md` |
| Radiation bound (BBN and CMB forms, adiabatic or homogeneous initial conditions, current data); preheating peaks; amplitude of the irreducible background; neutrino damping; PT, defect and SIGW results; propagation; history of key results | `references/results.md` |
| Averaging and sub-horizon conditions; shortwave approximation and initial conditions of the radiation bound; classical lattice simulations of preheating; transfer-function approximations; homogeneous backreaction; PT template validity; Nambu–Goto versus field theory; SIGW gauge and order; normalisation traps; referee checklist | `references/approximations.md` |
| PTA interpretation, string-loop and backreaction debates, initial conditions of the CMB bound, oscillon GW peaks, classical against quantum preheating, SIGW gauge; forecasts; stale claims | `references/open-questions.md` |
| How the sound-wave spectrum of a first-order transition is derived (sound-shell model against lattice and Higgsless fits), the source-lifetime suppression and when it fails, turbulence models, and what changed between the 2019 and 2024 LISA templates | `deep/phase-transition-spectra.md` |
| How a string-network background is assembled from a loop density and a power per loop (VOS and simulation-based densities, cusps, kinks, harmonics), what field-theory simulations change, and how pulsar-timing fits depend on these choices | `deep/cosmic-string-spectra.md` |
| How the second-order scalar-induced kernel is derived in radiation and matter domination, how other equations of state are reached, the terms from local non-Gaussianity, what the gauge debate settled, and what fixes the infrared tail | `deep/scalar-induced-kernels.md` |
| Bibliography with versions read; subtopics and where they come from | `references/sources.tsv`, `references/subtopics.tsv` |

## What an expert holds in mind
<!-- key: what-an-expert-holds-in-mind -->

- $\Omega_{\rm gw}(f)=\frac{4\pi^{2}}{3H_{0}^{2}}f^{3}S_{h}(f)\,.$ (Maggiore 2000, arXiv:gr-qc/9909001) [src: Eq. 18] holds with $h_c$ normalised by $\langle h_{ab}(t)h^{ab}(t)\rangle=2\int_{f=0}^{f=\infty}d(\log f)\,\,h_{c}^{2}(f)\,.$ [src: Eq. 11]; the convention of Romano & Cornish 2017 (arXiv:1608.06889) [src: Eq. 2.14] differs by a factor two, as the review of Caprini & Figueroa notes (arXiv:1801.04268) [src: Sect. 3.2, text before Eq. 90 (PDF v3)].
- A background produced in radiation domination today has $\Omega_{GW}=\Omega_{GW*}\left(\frac{R_{*}}{R_{0}}\right)^{4}\left(\frac{H_{*}}{H_{0}}\right)^{2}=1.67\times 10^{-5}h^{-2}\left(\frac{100}{g_{*}}\right)^{1/3}\Omega_{GW*},$ (Kamionkowski, Kosowsky & Turner 1993, arXiv:astro-ph/9310044) [src: Eq. 41 (PDF v1)] at $f_{0}=f_{*}\left(\frac{R_{*}}{R_{0}}\right)=1.65\times 10^{-7}\,{\rm Hz}\left(\frac{f_{*}}{H_{*}}\right)\left(\frac{T_{*}}{1\,{\rm GeV}}\right)\left(\frac{g_{*}}{100}\right)^{1/6}$ [src: Eq. 40 (PDF v1)], for adiabatic expansion since production; causality limits the wavelength at production to "of order $H_{*}^{-1}$ or smaller" (arXiv:gr-qc/9909001) [src: Sect. 8.1, text before Eq. 155].
- The integrated density obeys the nucleosynthesis bound $\int_{f=0}^{f=\infty}d(\log f)\,\,h_{0}^{2}\Omega_{\rm gw}(f)\leq 5.6\times 10^{-6}(N_{\nu}-3)\,.$ (arXiv:gr-qc/9909001) [src: Eq. 118], which "holds only for GWs that were already produced at time of nucleosynthesis" [src: Sect. 7.1, text after Eq. 117]; for the CMB version in $\Delta N_{\rm eff}$ and the restriction to sub-horizon waves see `references/results.md#integrated-bound-from-extra-radiation`.
- The CMB bound on the integrated background depends on the initial conditions of the GW gas: 95 % upper limits with Planck 2018 + BAO, $\Omega_{\textnormal{gw}}h^{2}<1.7\times 10^{-6}\quad\text{(Shortwave, adiabatic)}\,,$ (arXiv:2004.11396) [src: Eq. 4.8 (PDF v2)] against $\Omega_{\textnormal{gw}}h^{2}<2.9\times 10^{-7}\quad\text{(Shortwave, homogeneous)}\,.$ [src: Eq. 4.9 (PDF v2)]; inflationary waves should have "no primordial perturbation to the CGWB amplitude" "in linear theory" (arXiv:astro-ph/0603144) [src: text before Fig. 2, inline].
- In the $\lambda\phi^{4}$ preheating simulations of arXiv:0707.0875 the peak frequency "depends directly on the resonant momentum $k_{*}$ amplified by preheating" [src: Sect. VI.B]; for $\frac{1}{2}m^{2}\phi^{2}$, $f_{p}=\epsilon_{\rm f}^{1/4}\left(\frac{q}{10^{4}}\right)^{0.67}\times 2.0\cdot 10^{8}\ {\rm Hz}\,,$ with $q\equiv g^{2}\phi_{\rm i}^{2}/(4m^{2})$ and $\epsilon_{\rm f}$ defined in `references/models.md` (arXiv:1707.04533) [src: Eq. 5.6 (PDF v2) and text before], "always peaked at high frequencies $f_p \gtrsim 10^{7}$ Hz" [src: abstract, inline]; for gauge preheating, "with existing Planck limits, gravitational waves from preheating already place the strongest constraints on the inflaton's possible axial coupling to Abelian gauge fields" (arXiv:1909.12843) [src: abstract].
- Slow-roll inflation gives $r=-8n_{t}.$ (Boyle & Steinhardt 2008, arXiv:astro-ph/0512014) [src: Eq. 29] and $\Omega_{\rm GW}\simeq 5\cdot 10^{-16}\left({H_{k}\over H_{\rm max}}\right)^{2}\,,$ (arXiv:1801.04268) [src: Eq. 200 (PDF v3)]; a stiff epoch lasting "until just before BBN" can raise this by $\sim 10^{7}$ at LISA frequencies for "a super stiff phase with $w\simeq+1$" [src: Sect. 5.2, inline, text after Eq. 222 (PDF v3)].
- Neutrino free streaming cuts the squared tensor amplitude "by 35.6 % for wavelengths that enter the horizon during the radiation-dominated phase" (arXiv:astro-ph/0306304) [src: abstract].
- Axion–gauge-field production gives a chiral, non-Gaussian, blue background, $\Omega_{\rm GW}h^{2}\simeq 1.5\cdot 10^{-13}\frac{H^{4}}{M_{\rm Pl}^{4}}\frac{e^{4\pi\xi}}{\xi^{6}}\;\;\;\;,\;\;\;\;\xi\gg 1\,.$ (Bartolo et al. 2016, arXiv:1610.06481) [src: Eq. 3.10 (PDF v2)]; a detectable signal needs "significant backreaction" (arXiv:2510.17207) [src: abstract], where lattice and homogeneous treatments disagree (arXiv:2411.16368; arXiv:2510.17207) [src: abstract].
- The 2024 LISA sound-wave template is a double broken power law with slopes 3, 1, −3 and amplitude $h^{2}\Omega_{\mathrm{int}}=h^{2}F_{\mathrm{GW},0}\,A_{\text{sw}}\,K^{2}\left(H_{*}\tau_{\rm sw}\right)\left(H_{*}R_{*}\right),$ (arXiv:2403.03723) [src: Eq. 2.10 (PDF v2); Table 1], with $H_{*}\tau_{\rm sw}={\rm min}\left[H_{*}\tau_{\rm sh},1\right]$ [src: Sect. 2.2.1, inline, text after Eq. 2.11 (PDF v2)].
- Strong deflagrations: current modelling "substantially overestimates the gravitational wave signal", "in the most extreme case by a factor of $10^{3}$" (arXiv:1906.00480) [src: abstract]; the daisy-resummed potential carries "two to three orders-of-magnitude uncertainty in the peak gravitational wave amplitude" (arXiv:2009.10080) [src: abstract].
- String bounds depend on the loop picture: field-theory loops decaying within a Hubble time give "much weaker gravitational wave constraints on their tension" than Nambu–Goto loops (arXiv:1703.06696) [src: abstract].
- NANOGrav 15-year: all tested cosmological sources "with the exception of stable cosmic strings of field theory origin" can reproduce the signal; compared with inspiraling supermassive black-hole binaries, "many cosmological models seem to provide a better fit resulting in Bayes factors in the range from 10 to 100", results that "strongly depend on modeling assumptions about the cosmic SMBHB population" and, "at this stage, should not be regarded as evidence for new physics" (arXiv:2306.16219) [src: abstract].
- Scalar-induced waves have an infrared tail $\frac{d\ln\Omega_{\rm GW}^{\rm induced}}{d\ln k}(k\ll k_{\rm rh})\approx 3\,,$ (arXiv:2109.01398) [src: Eq. 2.23], and $3-2\vert b\vert$ in an intermediate range of a constant-$w$ era [src: Eq. 2.22] ($b$ and the exception for a Dirac-delta spectrum in `references/formalism.md#scalar-induced-gravitational-waves`); the scaling survives higher orders and non-Gaussianity (arXiv:2609.17928) [src: abstract].
- The gauge issue of induced waves is not solved by gauge-invariant variables: "There are infinitely many ways to define gauge invariant variables" (arXiv:2109.01398) [src: Sect. 7.2].
- Modified friction: $\frac{d_{L}^{\,\rm gw}(z)}{d_{L}^{\,\rm em}(z)}=\Xi_{0}+\frac{1-\Xi_{0}}{(1+z)^{n}}\,.$ (arXiv:1805.08731) [src: Eq. 22]; it matters "even in theories where the speed of gravity is equal to $c$" [src: abstract].

## Checks a referee makes
<!-- key: checks-a-referee-makes -->

- Normalisation of $h_c$, $\mathcal{P}_h$ and polarisation tensors, the Planck mass, $\Omega_{\rm GW}$ or $h^2\Omega_{\rm GW}$, and the $g_*$, $g_S$ at production.
- Sub-horizon production, causal $f^3$ tail, radiation bound applied to the integrated density.
- PT: template and its validity (Chapman–Jouguet speed, shock time, turbulence, the 0.6 factor in K, expanding versus Minkowski simulations, thermal-potential method). <!-- num: not a value -->
- Strings: loop picture, loop distribution, harmonic or burst formalism; walls: bias mechanism.
- Radiation bound: integration range, BBN or CMB, adiabatic or homogeneous initial conditions, prior on $\Omega_{\rm gw}h^2$. Preheating: resonance parameter definition, post-production equation of state, convergence with oscillons.
- Axion inflation: backreaction treatment and $\Delta N_{\rm eff}$. SIGW: gauge, Gaussianity, constant-w and reheating assumptions, order in a matter era. Details: `references/approximations.md`, last section.

## Errors that recur
<!-- key: errors-that-recur -->

- Mixing the $S_h$ and $h_c$ conventions of Maggiore 2000 (arXiv:gr-qc/9909001) [src: Eqs. 10–12] with that of Romano & Cornish 2017 (arXiv:1608.06889) [src: Eq. 2.14]: they differ by a factor two (`references/formalism.md#characterisation-of-a-stochastic-background`). <!-- num: not a value -->
- Using the 2019 Eq. 29 when shocks form within a Hubble time; the 2019 report says Eq. 32 is "often the relevant expression" for LISA models (arXiv:1910.13125) [src: Sect. 3.3, inline, text after Eq. 32]. <!-- num: not a value -->
- Taking $K=\kappa\alpha/(1+\alpha)$ of one bubble for the sound-wave source; the 2024 template uses $K\simeq 0.6\,\kappa\,\alpha/(1+\alpha)$ (arXiv:2403.03723) [src: Sect. 2.2.1, inline, text after Eq. 2.11 (PDF v2)].
- Using the envelope approximation for strong transitions: with the collided walls kept, the high-frequency slope is $2.42\pm 0.11$ for gauge-symmetry breaking against $0.98\pm 0.05$ in the envelope approximation (Lewicki & Vaskonen 2023, arXiv:2208.11697) [src: Table I].
- Quoting a $G\mu$ bound without its loop model; or quoting a PTA fit as evidence for new physics (arXiv:2306.16219) [src: abstract].
- Applying the radiation bound to a "very narrow peak" (arXiv:gr-qc/9909001) [src: Sect. 7.1, text after Eq. 118] or to super-horizon modes (arXiv:1801.04268) [src: Sect. 4.1, text after Eq. 126 (PDF v3)].
- Copying printed slips: the exponent after Eq. 222 (PDF v3) of arXiv:1801.04268 is printed as a product, $\dot l$ before its Eq. 361 (PDF v3) lacks μ, Eq. 116 of arXiv:2401.04388 has limits from ∞ to ∞, and Eq. 61 of arXiv:1807.09241 squares $(1+\cos\iota)$ (see `formalism.md`, `approximations.md`). <!-- num: not a value -->
- Translating an $N_{\rm eff}$ posterior into a GW bound for inflationary waves, for which "in linear theory, there should be no primordial perturbation to the CGWB amplitude" (arXiv:astro-ph/0603144) [src: text before Fig. 2]: the translation holds for adiabatic initial conditions only, and "the effect of gravitational waves can not be absorbed into $N_{\rm eff}$" otherwise (arXiv:2507.06930) [src: Sect. 2].
- Citing the "dominant, growing high frequency peak" of the oscillon signal in the fiducial "hill-top model" of arXiv:1607.01314: it "is a numerical artifact" (arXiv:1803.08047) [src: abstract].
- Treating the speed of tensors here: its constraints on theories are in `thcosmo-modified-gravity`.

## Related skills
<!-- key: related-skills -->

- `thcosmo-modified-gravity`: the speed of tensors after GW170817, graviton decay and the Horndeski and DHOST conditions (`deep/speed-of-tensors-constraints.md`); here only the propagation equations.
- `thcosmo-inflation`: inflationary dynamics, $r$ and $n_s$ of each model; `thcosmo-primordial-correlators`: tensor non-Gaussianity and loops.
- `thcosmo-baryogenesis-phase-transitions`: nucleation, wall velocity, effective potential; here only the GW spectra.
- `thcosmo-pbh-defects`: defect networks and PBH abundance; here only their GW signals.
- `thcosmo-cosmological-perturbations`: the gauge question of second-order tensors.
- `thcosmo-neutrinos-light-relics`: the Standard-Model $N_{\rm eff}$ behind the radiation bound.
- cosmoskill `cosmo-early-universe-exotica` (measured backgrounds, PTA fits), `cosmo-multimessenger` (standard sirens), `cosmo-cmb` and `cosmo-inflation-primordial` (r bounds).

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

Sizes, in thousands of tokens: L1 6k; approximations 7k; formalism 20k; models 8k; open 4k; results 8k; deep/cosmic-string-spectra 10k; deep/phase-transition-spectra 10k; deep/scalar-induced-kernels 8k.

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
`python3 "${CLAUDE_SKILL_DIR}"/../*theoretical-cosmology/scripts/layers.py thcosmo-cosmological-gravitational-waves`
and read what it prints before answering. A note applies when its subject is
the question's; you need not open the section it is attached to. An
override replaces its base section for this researcher: use it, and quote
the base value beside it, both labelled. A suppressed section is left out
and named as suppressed; use it only when the question asks for that
section's own content, and then say that the layer hides it. Say which
statements come from a local layer.

End the answer with one line, `<file>` being `skill` for this file or the
name of the reference file without extension:
`[thcosmoskill L<level> · <base, personal, project, or several joined by +> · thcosmo-cosmological-gravitational-waves/<file>#<key>]`
The key is the comment under the heading of the section used; leave `#<key>`
out if you did not read that heading. At L4, put the paper and the place
read instead: `arXiv:<id>, <abstract or section>`. For an answer from
memory, write `[thcosmoskill — not cited by the skills; memory, not read]`.
<!-- thcosmoskill:block:end -->
