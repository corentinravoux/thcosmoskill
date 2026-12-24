---
name: thcosmo-pbh-defects
description: Use when deriving, checking or reviewing theory of primordial black holes or topological defects — collapse threshold, compaction function, critical collapse, Press-Schechter or peak theory, non-Gaussian PBH abundance, beta and f_PBH, initial clustering, PBH spin, Hawking evaporation, memory burden; cosmic strings, Nambu-Goto, Abelian-Higgs, loops, superstrings, metastable strings, domain walls, monopole problem, Parker bound, global strings, textures.
---

# Primordial black holes and topological defects — expert reference

Snapshot 2026-11-13. Every equation and number names its paper and
the place it was read; no equation or number is derived by an agent.
Conventions: each source keeps its own signature, units and Planck mass (reduced in Saikawa, non-reduced in Copeland & Kibble); table in `references/formalism.md` and the hub's `references/conventions.md`. Re-read the cited paper before
an equation or a number enters a manuscript.

## File map
<!-- key: file-map -->

| Question | Load |
|---|---|
| Conventions of the main sources; Misner–Sharp setting, compaction function, $q$, analytic thresholds, apparent horizon and critical scaling; Press–Schechter and peak-theory set-up, local non-Gaussianity, Poisson clustering; PBH two-point function at formation, super-Hubble bias, spin from peak theory and in a matter era; $\beta$, $f$, mass at formation; Hawking temperature, lifetime, $M_*$, memory burden; other formation channels; vacuum manifold and homotopy; Nambu–Goto, scaling, loops, intercommutation; domain walls, scaling, ZKO bound, bias; metastable strings; $\pi_n$ classification and the $\sigma$ model of global defects, global-string tension and network scaling, monopole annihilation, yield and Parker bound | `references/formalism.md` |
| One card per PBH channel (radiation-era collapse, matter era, delayed decay, supercooled remnants, string loops, walls and bubbles) and per defect class (Nambu–Goto, Abelian-Higgs, metastable, superstrings, global strings, global monopoles and textures, walls, GUT monopoles); their status | `references/models.md` |
| Threshold values and their assumptions; non-Gaussian and statistical systematics; initial clustering, isocurvature from $f_{\rm NL}$, spin at formation and after accretion; $\beta$ limits; evaporation numbers; memory-burden bounds; PT-PBH results; string scaling, reconnection, field theory against Nambu–Goto; wall area parameter and annihilation; global-string scaling density; monopole simulations, Parker-type bounds, global monopoles, textures; history of key results | `references/results.md` |
| Spherical symmetry, gradient expansion, critical scaling, PS against peaks, Gaussianity, monochromatic mass function, semiclassical evaporation, Nambu–Goto, exact wall scaling, high-threshold limit for clustering and spin, $\sigma$-model and one-scale models of global defects and monopoles; notation clashes and printed slips; referee checklist | `references/approximations.md` |
| Threshold universality, statistics, single-field loop debate, PBHs from slow transitions, memory burden, field-theory loops, PBH clustering beyond Poisson, first- or second-order spin, global-string scaling, monopole one-scale models and global monopoles; unresolved calculations; stale claims | `references/open-questions.md` |
| How the PBH collapse threshold is computed in numerical relativity (Misner–Sharp–Hernandez equations, gradient-expansion initial data, horizon finding), how the shape parameter and the analytic formulae compare with simulations, the dependence on w and profile, and which threshold variable to quote | `deep/collapse-threshold.md` |
| How the PBH abundance is computed from the curvature power spectrum (Press–Schechter, excursion sets, peak theory), how windows and critical values are paired, the nonlinear δ–ζ relation and local non-Gaussianity, and how far the routes differ for one spectrum | `deep/abundance-statistics.md` |
| How a domain-wall network is evolved and annihilated (one-scale equations and their calibration, the lattice area parameter, bias and annihilation time, domination and BBN bounds) | `deep/domain-wall-networks.md` |
| Bibliography with versions read; subtopics and where they come from | `references/sources.tsv`, `references/subtopics.tsv` |

## What an expert holds in mind
<!-- key: what-an-expert-holds-in-mind -->

- Threshold criterion: following its Ref. [56], the review takes "a good criterion" to be the peak of the compaction function [src: Sect. II.C, inline, text after Eq. II.17], at leading order of the gradient expansion $\mathcal{C}(r)\simeq f(w)K(r)r^{2}=f(w)\mspace{-1.5mu}\left(1-\big[1+\tilde{r}\zeta^{\prime}(\tilde{r})\big]^{2}\right)$ (arXiv:2211.05767) [src: Eq. II.19], with $f(w)\coloneqq\frac{3(1+w)}{(5+3\mspace{1.5mu}w)}$ [src: Eq. II.17].
- Profile dependence enters through $q =-\frac{\mathcal{C}^{\prime\prime}(r_{\mathrm{m}})r^{2}_{\mathrm{m}}}{4\mathcal{C}(r_{\mathrm{m}})}$ (arXiv:2211.05767) [src: Eq. II.25a]; as shown in its Ref. [78] "employing detailed numerical simulations", profiles with the same $q$ share $\delta_{\mathrm c}$ "upon deviation of $\mathcal{O}(2\,\text{--}\,3)\%$" in radiation domination [src: Sect. II.D, inline, text after Eq. II.25b].
- For radiation and a threshold "from an initial spherically symmetric perturbation", Escrivà, Germani & Sheth "argued, supported by the numerical simulations", that the "so-called Harada-Yoo-Kohri limit", which, "for a black hole to form", each shell of the averaged compaction function "should have an amplitude exceeding", "is $\delta_c = 0.40$, which is slightly below the one quoted in the literature" (arXiv:1907.13311) [src: abstract, inline]; HYK give $\tilde\delta_{c}\simeq 0.4135$ "For a radiation fluid", $\tilde\delta_c$ being "the amplitude measure used in numerical simulations" (arXiv:1309.4201) [src: abstract, inline]; Carr's $\delta_{\mathrm{c},\mspace{1.5mu}\rm Carr}=w$ (arXiv:2211.05767) [src: Eq. II.31] was obtained "using a Jeans-length approximation" [src: Sect. II.F, first paragraph].
- Near threshold $M=\mathcal{K}M_{H}(t_{H})\big(\delta_{\mathrm{m}}-\delta_{\mathrm{c}}\big)^{\mspace{-2mu}\gamma}$, valid for "$\delta_{\mathrm{m}}-\delta_{\mathrm{c}}\lesssim 10^{-2}$" (arXiv:2211.05767) [src: Eq. II.30; Sect. II.E, text before Eq. II.30]; for the spherical collapse of radiation fluid "A critical exponent $\beta\simeq 0.36$ is found for supercritical ($\eta>\eta_c$) models" (arXiv:gr-qc/9402041) [src: abstract, inline].
- Statistics are non-Gaussian even for Gaussian $\zeta$: "for both narrow and broad power spectra the gaussian case from threshold statistics is reproduced by increasing the amplitude of the power spectrum by a factor ${\cal O}(2÷3)$" (arXiv:1904.00970) [src: abstract]; for local non-Gaussianity "the perturbative approach is intrinsically flawed when considering broad spectra" (arXiv:2211.01728) [src: abstract].
- Constraints on $\mathcal P_\zeta$ from PS and peak theory "remain largely similar for the monochromatic case" but "differ in the case of a broad primordial power spectrum", for Gaussian primordial curvature perturbations (arXiv:2603.23025) [src: abstract]; for PBHs the equality of the two contributions that justifies the PS factor 2 for haloes "no longer holds" (arXiv:2509.25871) [src: abstract].
- $\beta(M)\approx 7.06\times 10^{-18}\,\gamma^{-1/2}\,\left(\frac{h}{0.67}\right)^{2}\,\left(\frac{g_{*\mathrm{i}}}{106.75}\right)^{1/4}\,\Omega_{\mathrm{PBH}}(M)\,\left(\frac{M}{10^{15}\,\mathrm{g}}\right)^{1/2}$ (arXiv:2002.12778) [src: Eq. 6], for radiation-era formation with adiabatic expansion afterwards [src: Sect. I.C].
- Semiclassical lifetime $\tau\approx 407\,\left(\frac{f(M)}{15.35}\right)^{-1}\,M_{10}^{3}\,\mathrm{s}$ (arXiv:2002.12778) [src: Eq. 14]; $M_*=5.00\times 10^{14}$ g from MacGibbon's calculations as quoted there [src: Sect. I.D.1, last paragraph]; from "a prototype model", memory burden "Applied to black holes" predicts "a drastic deviation from Hawking evaporation, at the latest after losing half of the mass" (arXiv:2006.00011) [src: abstract].
- Initial clustering of PBHs formed from "the gravitational collapse of large density fluctuations": "we do not expect clustering on very small scales beyond what is expected from a random, Poisson distribution", illustrated "in the case where the underlying density field is Gaussian" (arXiv:1805.05912) [src: abstract]; initial clustering "induced by local-type non-Gaussianity" "can substantially modify cosmological constraints on PBH abundance" (arXiv:2609.11306) [src: abstract]; on super-Hubble scales, in a functional-integration formulation, PBH clustering "could never be induced in the case where the initial primordial fluctuations are Gaussian, while it can be enhanced by the so-called local-type trispectrum" (arXiv:1906.04958) [src: abstract].
- Spin at formation in radiation domination: "Assuming an ellipsoidal shape", the typical $a_{\rm s}$ "is about $σ_δ\sqrt{1-γ^2}/2π$", "at the percent level" (arXiv:1903.01179) [src: abstract, inline]; Mirbabayi et al. find that "the spin also vanishes at first order in $ζ_{\rm rms}$, suggesting the dimensionless spin parameter $a_{\rm rms} \sim ζ_{\rm rms}^2$" (arXiv:1901.05963) [src: abstract, inline]; for a matter-dominated phase "if it lasts sufficiently long", Harada et al. find that "most of the formed PBHs are rapidly rotating near the extreme value $a_{*}=1$" (arXiv:1707.03595) [src: abstract, inline], while Ye et al. find, "in contrast to the previous estimates", a spin "very small for $σ_h^*\ll 1$ but could be larger for larger $σ_h^*$ and broader power spectra" (arXiv:2508.10070) [src: abstract, inline].
- Defects follow from the vacuum manifold $\mathcal{M}=G/H,$ (arXiv:0911.1345) [src: Eq. 2.8 (PDF v3)]: walls for $\pi_0$, strings for $\pi_1$, monopoles for $\pi_2$ non-trivial [src: Sect. 2, text after Eq. 2.8 (PDF v3)]; deficit angle "$\delta=8\pi G\mu$" [src: Sect. 10(a), inline, paragraph beginning "The deficit angle"]. <!-- num: not a value -->
- String networks scale with $\gamma=\xi/t$ "typically of order 0.3 and 0.55" in radiation and matter (arXiv:0911.1345) [src: Sect. 4, inline, second paragraph]; network loops in Abelian-Higgs simulations decay fast, and "one can estimate that $f_\text{NG}<0.1$ at $95$% confidence level" (arXiv:2103.16248) [src: abstract, inline].
- In the semiclassical approximation, metastable strings decay at a rate per unit length $\Gamma_{d}=\frac{\mu}{2\pi}\exp\left(-\pi\kappa\right)\qquad\text{with}\qquad\kappa=\frac{m_{M}^{2}}{\mu}$ (arXiv:2307.04691) [src: Eq. 1]; the "originally favoured GUT-scale strings" are "firmly excluded" by PTA results [src: Sect. 1, fourth paragraph].
- Walls scale as $\rho_{\rm wall}(t)=\mathcal{A}\frac{\sigma}{t},$ (arXiv:1703.02576) [src: Eq. 2.17] with $\mathcal{A}\simeq 0.8\pm 0.1,$ [src: Eq. 2.18] for $Z_2$ walls in the simulations of its Ref. [46] [src: Sect. 2.2, text before Eq. 2.18], or "$\xi_{max} \approx 1.2$" with IR modes maximally suppressed, proposed as universal "Assuming that physically the memory of initial conditions is erased" (arXiv:2509.25367) [src: abstract, inline]; walls with a tension above the bound $\sigma^{1/3}\lesssim\mathcal{O}(\mathrm{MeV}).$ (arXiv:1703.02576) [src: Eq. 2.22] "must not exist in the universe at the present time" [src: Sect. 2.2, text after Eq. 2.22].
- Global strings carry $\mu(R)=2\pi\int_{0}^{R}T_{0}^{0}\rho d\rho\sim\pi\eta^{2}\ln(\sqrt{\lambda}\eta R)~.$ (arXiv:astro-ph/0110348) [src: Eq. 27]; Gorghetto et al. find a growth of the number of strings per Hubble patch "compatible with the asymptotic form" $\xi(t)=\alpha\log\left(\frac{m_{r}}{H}\right)+\beta\,.$ (arXiv:1806.04677) [src: Eq. 12; Sect. 3.2, text before Eq. 12], while Hindmarsh et al. find, for axion strings in the radiation era, a VOS asymptote "$ζ_*=1.20\pm0.09$ (calculated from the string length in the cosmic rest frame)" (arXiv:2102.07723) [src: abstract, inline]. In the Zel'dovich–Khlopov and Preskill picture, as written by Hindmarsh et al., the monopole yield freezes at $Y_{\text{m}}(T_{\text{f}})\sim\frac{1}{g_{\text{m}}^{6}}\frac{M_{\text{m}}}{M_{\text{Pl}}}.$ (arXiv:2511.14204) [src: Eq. 7].

## Checks a referee makes
<!-- key: checks-a-referee-makes -->

- Threshold variable, profile family, $q$ and $w$ stated; averaged-compaction formulae used only inside their validated range of $w$ (`references/formalism.md`, analytical threshold formulae).
- Nonlinear $\delta$–$\zeta$ relation and non-perturbative non-Gaussianity included; statistical formalism and window function stated.
- Critical scaling only near threshold; monochromatic or extended mass function; thermal-history assumptions behind $\beta\leftrightarrow f$.
- Semiclassical or memory-burdened evaporation, with the onset model.
- Nambu–Goto or field-theory strings, loop model, $f_{\rm NG}$, $P$ for superstrings, $\sqrt\kappa$ for metastable strings; wall area parameter, bias mechanism and $C_{\rm ann}$. Details: `references/approximations.md`, last section.

## Errors that recur
<!-- key: errors-that-recur -->

- Quoting a threshold without its variable or profile, or mixing the compaction peak with $\mu_{\mathrm c}$ of $\zeta$ (for a monochromatic power spectrum and radiation, the review's examples using "$w=1/3$", $\delta_{\mathrm{c}}\approx 0.588$ against $\mu_{\mathrm{c}}\approx 0.628$ from Eq. II.34, arXiv:2211.05767) [src: Sect. II.G.2, inline, Example B.1; Sect. II.G, text before Fig. 9].
- Thresholding $\mathcal R_c$ or $\zeta$ directly (arXiv:1405.7023; arXiv:1805.03946) [src: abstract].
- Applying the critical-scaling law or the PS factor 2 outside their ranges (arXiv:2211.05767) [src: Sect. III.A, text after Eq. III.6]; (arXiv:2509.25871) [src: abstract].
- Using $M=\gamma M_{\rm H}$ for matter-era PBHs or for the low-mass PBHs forming through critical collapse, or normalising to the particle horizon after inflation (arXiv:2002.12778) [src: Sect. I.C, text after Eq. 4].
- Confusing Carr et al.'s two $f(M)$ (dark-matter fraction, emitted species) and the several $\gamma$ of the domain (`references/approximations.md`).
- Treating all PBHs below $M_*$ as evaporated without saying semiclassical evaporation is assumed (arXiv:2211.05767) [src: Sect. V.B].
- Using Nambu–Goto bounds on $G\mu$ for Abelian-Higgs strings (arXiv:2103.16248) [src: abstract]; quoting the "originally favoured GUT-scale strings" as a PTA explanation (arXiv:2307.04691) [src: Sect. 1].
- Extrapolating the large-separation PBH correlation $1+\xi_{\nu}(r)\approx\textrm{e}^{w\nu^{2}},\ \ \ w\ll 1/\nu\ll 1.$ (arXiv:1805.05912) [src: Eq. 18] to zero separation, which "mislead to the conclusion that PBHs form in clusters" (as printed) [src: Sect. III, fourth paragraph after Eq. 18]; confusing the normalised correlation $w$ there with the equation of state.
- Comparing the global-string $\xi$ of $\rho_{s}(t)=\xi(t)\frac{\mu_{\rm eff}(t)}{t^{2}}~,$ (arXiv:1806.04677) [src: Eq. 10] with a $\zeta$ or a mean separation "$ξ= t/\sqrtζ$" (arXiv:1908.03522) [src: abstract, inline] without the papers' own definitions (`references/approximations.md`).
- Copying printed slips: Eqs. III.6 (last row) and III.7 of arXiv:2211.05767 v5, Eq. 4 of arXiv:2002.12778 v2 (see `references/approximations.md`). <!-- num: not a value -->

## Related skills
<!-- key: related-skills -->

- `thcosmo-cosmological-gravitational-waves`: scalar-induced backgrounds (`deep/scalar-induced-kernels.md`), cosmic-string spectra with the VOS model, loop densities and emission per loop (`deep/cosmic-string-spectra.md`), domain-wall spectra; here only formation and network dynamics.
- `thcosmo-dark-matter-models`: PBHs as dark matter and their observational status; axion strings and walls as sources of axion dark matter and the post-inflationary axion abundance (`deep/axion-relic-abundance.md`); here only the network dynamics of global strings.
- `thcosmo-inflation`: models producing a peak in $\mathcal P_\zeta$ and the stochastic tail of $\zeta$ (`deep/stochastic-delta-n-tails.md`); `thcosmo-primordial-correlators`: loop corrections from PBH-scale modes (`deep/loop-corrections.md`).
- `thcosmo-baryogenesis-phase-transitions`: the first-order transition itself (nucleation, $\beta/H$, supercooling, walls) behind PT-PBHs and strings from $B-L$ breaking.
- cosmoskill: `cosmo-early-universe-exotica` (measured PBH, string and wall limits, PTA and LVK backgrounds), `cosmo-neutrinos-dark-matter` (PBH dark-matter limits), `cosmo-cmb` (CMB limits on $G\mu$).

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

Sizes, in thousands of tokens: L1 7k; approximations 7k; formalism 22k; models 8k; open 6k; results 15k; deep/abundance-statistics 12k; deep/collapse-threshold 15k; deep/domain-wall-networks 9k.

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
`python3 "${CLAUDE_SKILL_DIR}"/../*theoretical-cosmology/scripts/layers.py thcosmo-pbh-defects`
and read what it prints before answering. A note applies when its subject is
the question's; you need not open the section it is attached to. An
override replaces its base section for this researcher: use it, and quote
the base value beside it, both labelled. A suppressed section is left out
and named as suppressed; use it only when the question asks for that
section's own content, and then say that the layer hides it. Say which
statements come from a local layer.

End the answer with one line, `<file>` being `skill` for this file or the
name of the reference file without extension:
`[thcosmoskill L<level> · <base, personal, project, or several joined by +> · thcosmo-pbh-defects/<file>#<key>]`
The key is the comment under the heading of the section used; leave `#<key>`
out if you did not read that heading. At L4, put the paper and the place
read instead: `arXiv:<id>, <abstract or section>`. For an answer from
memory, write `[thcosmoskill — not cited by the skills; memory, not read]`.
<!-- thcosmoskill:block:end -->
