---
name: thcosmo-relativistic-cosmology
description: Use when deriving, checking or reviewing relativistic cosmology — relativistic number counts, Doppler, gravitational-redshift and lensing-magnification terms, magnification and evolution bias, odd multipoles and the relativistic dipole, wide-angle and plane-parallel effects, light-cone projection effects in the bispectrum, Born and post-Born lensing, reduced shear, distance averages, backreaction, Buchert equations, timescape, LTB voids, Szekeres, numerical relativity, gevolution, N-body gauge.
---

# Relativistic cosmology — expert reference

Snapshot 2026-12-10. Every equation and number names its paper and
the place it was read; no equation or number is derived by an agent.
Conventions: no common convention; Challinor & Lewis use $(+,-,-,-)$ with $\psi$ in $g_{00}$ and the line of sight ${\hat{\mathbf{n}}}$ (arXiv:1105.5292, Sect. III, Eq. 6), Bonvin & Durrer use $(-,+,+,+)$, conformal time and a direction ${\mathbf{n}}$ along which the photon propagates, the source being "seen under the direction $-{\mathbf{n}}$" (arXiv:1105.5280, Sect. II.A, Eq. 4 and text after), gevolution uses $(-,+,+,+)$ in Poisson gauge with $\Psi$ in $g_{00}$ (arXiv:1604.06065, Sect. 2, Eq. 2.1 (PDF v2)); see `references/formalism.md`, Conventions. Re-read the cited paper before
an equation or a number enters a manuscript.

## File map
<!-- key: file-map -->

| Question | Load |
|---|---|
| Conventions; linear relativistic number counts (Bonvin–Durrer, Challinor–Lewis), magnification and luminosity-function terms, odd multipoles; second-order counts (Yoo–Zaldarriaga, Bertacca et al., Di Dio et al. dominant terms) and the local light-cone bispectrum kernels; wide-angle expansion; Born lensing, amplification matrix, reduced shear, post-Born corrections, Doppler magnification, distance averages (directional, source and areal; biases of order $\langle\kappa^2\rangle$; area of constant-redshift surfaces); Buchert equations; LTB and Szekeres metrics; ADM split for numerical relativity; relativistic N-body metric, N-body gauge | `references/formalism.md` |
| Cards: timescape (two-scale Buchert solution, dressed geometry, distance–redshift relation), Buchert scaling cosmologies, LTB giant voids, ΛLTB local voids, Szekeres and Swiss cheese; relativistic simulation schemes (gevolution, GRAMSES, full NR with dust, Newtonian N-body in N-body gauge) | `references/models.md` |
| Size of relativistic, wide-angle and bispectrum projection effects; post-Born and Born-versus-ray-tracing results; mean magnification and distance biases; Green–Wald theorem and Newtonian backreaction; kSZ exclusion of void models; numerical-relativity and code-comparison findings; history of key results | `references/results.md` |
| Validity of the plane-parallel limit, the Newtonian limit of N-body, the Born approximation, weak-field schemes, averaging; gauge and convention traps; referee checklist | `references/approximations.md` |
| Backreaction debate; local voids and $H_0$; relativistic effects versus $f_{\rm NL}$; accuracy of Newtonian simulations; stale claims | `references/open-questions.md` |
| How the linear relativistic number counts are derived step by step (redshift perturbation, volume distortion, lensing, evolution and magnification bias, observer terms), how gauge invariance is argued, where the bias is defined, and how wide-angle terms and line-of-sight choices combine with the Doppler term | `deep/relativistic-number-counts-derivation.md` |
| How post-Born corrections to galaxy lensing are derived (ray deflection or geodesic terms, lens–lens coupling, cross terms, reduced shear, ellipticity estimator, lensing bias, rotation and B modes), how the second-order-squared and first–third-order terms cancel, and how large they are for spectra, skewness, PDF and bispectrum | `deep/post-born-lensing.md` |
| How the Buchert averaged equations are derived (foliation, averaging operator, commutation rule, kinematical backreaction, integrability condition, closure problem), and what the Green–Wald framework assumes and proves, with the critique of Buchert et al. and the reply, in the authors' words | `deep/averaging-and-backreaction.md` |
| Bibliography with versions read; subtopics and where they come from | `references/sources.tsv`, `references/subtopics.tsv` |

## What an expert holds in mind
<!-- key: what-an-expert-holds-in-mind -->

- Linear number counts in Bonvin & Durrer's form: $\Delta({\mathbf{n}},z)=D_{g}+\Phi+\Psi+\frac{1}{{\cal H}}\left[\dot{\Phi}+\partial_{r}({\mathbf{V}}\cdot{\mathbf{n}})\right]+\left(\frac{\dot{{\cal H}}}{{\cal H}^{2}}+\frac{2}{r_{S}{\cal H}}\right)\left(\Psi+{\mathbf{V}}\cdot{\mathbf{n}}+\int_{0}^{r_{S}}d\lambda(\dot{\Phi}+\dot{\Psi})\right)+\frac{1}{r_{S}}\int_{0}^{r_{S}}d\lambda\left[2-\frac{r_{S}-r}{r}\Delta_{\Omega}\right](\Phi+\Psi).$ (arXiv:1105.5280) [src: Sect. II.B, Eq. 31]; the redshift-space distortion "is the largest single correction on intermediate scales" and the lensing term "is especially relevant on large scales" [src: text after Eq. 31].
- For a magnitude-limited sample, "For non-evolving source populations", Eq. 37 "can be approximated on small scales as" $\Delta_{N}({\hat{\mathbf{n}}},z,m<m_{*})\approx\delta_{N}-\frac{1}{\mathcal{H}}{\hat{\mathbf{n}}}\cdot\frac{\partial{\mathbf{v}}}{\partial\chi}-\left(\kappa+\frac{{\hat{\mathbf{n}}}\cdotp[{\mathbf{v}}-{\mathbf{v}}_{oA}]}{\mathcal{H}\chi}\right)(2-5s).$ (arXiv:1105.5292) [src: Sect. V, Eq. 39 and text before]; "These ${\cal O}({\mathbf{v}}/\mathcal{H}\chi)$ terms may be non-negligible compared to the neglected terms if the sources are close" [src: text after Eq. 39].
- "Differences between the general-relativistic and Newtonian predictions are in most cases below cosmic variance (depending on exactly what is compared), though potentially a source of bias in cross-correlation studies" (arXiv:1105.5292) [src: Sect. I, fourth paragraph]; in a **forecast**, neglecting GR effects "can bias $f_{\rm NL}$ constraints at the $1$-$3σ$ level for Euclid and SPHEREx" (arXiv:2607.06697) [src: abstract].
- The cross-correlation of two populations is asymmetric under exchange of their line-of-sight positions, and "the asymmetry arises from terms that are suppressed by the ratio H/k"; the gravitational-redshift term "is exactly canceled by some of the others, assuming geodesic motion" (arXiv:1309.1321) [src: abstract]; with DESI DR1, over $0.10<z<0.30$, Liu reports "to our knowledge, the first observational evidence for this relativistic dipole at comoving pair separations of $30$--$120{\rm Mpc}/h$", with "an amplitude relative to the linear prediction of $A=1.01\pm0.24$ (statistical) $\pm0.07$ (systematic)" (arXiv:2612.09545) [src: abstract].
- Wide-angle corrections "start at $\mathcal{O}(x^{2})$", $x$ the ratio of pair separation to line-of-sight distance, "$x\simeq 0.045$" for a BAO-scale pair at $z=1$, with a bisector line of sight (arXiv:1709.09730) [src: Sect. 2.1, inline, text after Eq. 14]; the most commonly used FFT estimators "rely on a specific choice of the line-of-sight that breaks the symmetry between the galaxy pair", which "leads to wide-angle effects, including the presence of odd power spectrum multipoles" (arXiv:1810.05051) [src: abstract].
- In the bispectrum, "In a primordial Gaussian universe", local light-cone corrections for squeezed shapes at $z\sim1$ mean that it "can differ from the Newtonian prediction by $\gtrsim 10\%$ when the short modes are $k\lesssim (50\,{\rm Mpc})^{-1}$"; these projection effects, "if ignored in the analysis of observations, could be mistaken for primordial non-Gaussianity" (arXiv:1610.03351) [src: abstract, inline].
- Born approximation: integrate "the potential gradient along the unperturbed ray" (arXiv:1411.0115) [src: Sect. 3.3]; "deviations of the Born-approximated convergence power spectrum, skewness and kurtosis from their fully ray--traced counterparts are consistent with the smallest non-trivial $O(Φ^3)$ post-Born corrections", the "cosmological parameter bias induced by the Born approximated power spectrum is negligible even for an LSST-like survey, once galaxy shape noise is considered", while for "the $κ$ skewness and kurtosis, however, we find significant bias of up to 2.5$σ$" (arXiv:1612.00852) [src: abstract]; both bias figures are biases of the fitted cosmological parameters (arXiv:1612.00852) [src: Sect. IV.B; Figure 6 caption].
- Mean magnification: "in an ensemble averaged sense", the perturbation to the area of a constant-redshift surface is "roughly a part-in-a-million effect", but for non-linear functions such as $\langle D\rangle$ "The fractional bias in such quantities is generally of order $\langle κ^2 \rangle$" (arXiv:1503.08506) [src: abstract].
- Buchert equations, which the review credits to its Ref. [48]: $3\frac{\ddot{a}_{\cal D}}{a_{\cal D}}=-4\pi G_{\mathrm{N}}\langle{\rho}\rangle_{\cal D}+\mathcal{Q}_{\cal D}$ with $\mathcal{Q}_{\cal D}\equiv\frac{2}{3}\left(\langle{\Theta^{2}}\rangle_{\cal D}-\langle{\Theta}\rangle_{\cal D}^{2}\right)-2\langle{\sigma^{2}}\rangle_{\cal D}\ ,$ (arXiv:1112.5335) [src: Sect. 2.2, Eqs. 2.7 and 2.10 (PDF v2)]; on a periodic Newtonian box $\mathcal{Q}_{\cal D}$ "is strictly zero on the periodicity scale" [src: Sect. 2.5].
- Green & Wald prove, "within our framework" and under the weak energy condition, that small-scale inhomogeneities "cannot mimic the effects of dark energy" (arXiv:1011.4920) [src: abstract]; Buchert et al. argue the theorem "fails to be a mathematically general statement" (arXiv:1505.07800) [src: abstract].
- Full numerical relativity from CMB-sampled initial data finds a global backreaction energy density "of order $10^{-8}$ compared to the energy density of matter in our simulations", "unlikely to explain accelerating expansion under our assumptions", results the authors call "preliminary" (arXiv:1807.01711) [src: abstract]; for "cold matter with various magnitude initial inhomogeneities on scales comparable to the Hubble horizon", GR and Newtonian calculations "show excellent agreement, even well into the nonlinear regime" and "only notably differ in regions where the weak gravity assumption breaks down" (arXiv:1711.06681) [src: abstract].
- LTB metric for dust with Λ: ${\rm d}s^{2}={\rm d}t^{2}-\frac{R,_{r}^{2}}{1+2E}{\rm d}r^{2}-R^{2}(t,r)\left({\rm d}\vartheta^{2}+\sin^{2}\vartheta{\rm d}\varphi^{2}\right).$ (arXiv:1102.1449) [src: Sect. 2, Eq. 15]; void models large enough to explain dark energy give a kSZ signal "much larger than the ACT/SPT upper limit" (arXiv:1009.3967) [src: abstract].
- Newtonian N-body read in the $N$-body gauge "includes all first-order relativistic contributions (in the absence of radiation)" (arXiv:1505.04756) [src: abstract]; gevolution solves a weak-field expansion for "all six metric degrees of freedom in Poisson gauge" (arXiv:1604.06065) [src: abstract].

## Checks a referee makes
<!-- key: checks-a-referee-makes -->

- Number-count expression named, with gauge, signature, sign of the direction vector, bias, evolution and magnification bias, observer terms.
- Line-of-sight definition and wide-angle terms for ultra-large scales; window function treated with them.
- Relativistic projection effects modelled before any $f_{\rm NL}$ claim from scale-dependent bias or the squeezed bispectrum.
- Born and reduced-shear approximations justified for the statistic used.
- Backreaction and inhomogeneous-model claims: averaging hypersurface, light-cone map, kSZ and CMB constraints. Details: `references/approximations.md`, Referee checklist.

## Errors that recur
<!-- key: errors-that-recur -->

- Mixing Bonvin & Durrer's ${\mathbf{n}}$ (propagation direction) with Challinor & Lewis's line of sight ${\hat{\mathbf{n}}}$ (arXiv:1105.5280, Sect. II.A; arXiv:1105.5292, Sect. III); `[der]` the two papers define the direction differently and neither states a conversion: check the sign of every Doppler and dipole term before combining them.
- Combining convergences defined differently: Challinor & Lewis's footnote 3 says other authors include "additional terms that we are including separately" (arXiv:1105.5292).
- Applying a constant bias to the Newtonian-gauge density on large scales: "In the simplest case we might expect" a constant bias for the synchronous-gauge number perturbation (arXiv:1105.5292, Sect. III, text after Eq. 30), and "on the largest scales it is still important to use the correct Newtonian gauge density source" (Sect. V.A).
- Keeping only the $\partial{\mathbf{v}}/\partial\chi$ term "when calculating the distribution for all sources", where "all the source velocity terms" "nearly cancel" (arXiv:1105.5292, Sect. V.A).
- Calling the odd-multipole signal a pure test of general relativity while lensing and evolution, "generally considered 'Newtonian'", contribute to it (arXiv:1309.1321, abstract).
- Copying a multipole $\xi_{\ell}^{(n)}$ with or without the $i^{\ell}$ factor (arXiv:1709.09730, footnote 3).
- Claiming a large non-Newtonian lensing bias of the mean flux or of constant-redshift areas (arXiv:1503.08506, abstract); ray tracing finds the source-averaged amplification compatible with unity and the area change of constant-cosmic-time surfaces compatible with zero (arXiv:2012.07802, abstract).
- Reading global backreaction off a periodic Newtonian simulation, where it vanishes by construction (arXiv:1112.5335, Sect. 2.5).
- Stating the giant LTB void as a live alternative to dark energy: kSZ rules out "the adiabatic void model" (arXiv:1009.3967) and, with free bang time, supernovae, the small-angle CMB, the local Hubble rate and kSZ together rule out "simple LTB models" (arXiv:1108.2222) as explanations of dark energy [src: abstracts].

## Related skills
<!-- key: related-skills -->

- `thcosmo-cosmological-perturbations`: FLRW background, distances and horizons, gauge transformations, second-order perturbations and their gauge issues, Bianchi backgrounds, the distance-duality conditions; here their use in observed number counts, lensing and averaging.
- `thcosmo-lss-perturbation-theory`: standard RSD (Kaiser to EFT) in the plane-parallel limit, bias expansion and scale-dependent bias from $f_{\rm NL}$; here the relativistic and wide-angle corrections beyond it.
- `thcosmo-cmb-physics`: CMB lensing, its post-Born corrections and conventions. `thcosmo-nonlinear-structure`: Vlasov–Poisson, Newtonian N-body discreteness and convergence; here relativistic N-body. `thcosmo-modified-gravity` and `thcosmo-dark-energy`: modified-gravity simulations and dark-energy models that backreaction or voids would replace.
- cosmoskill `cosmo-galaxy-clustering` (measured dipoles, odd multipoles, wide-angle data analyses), `cosmo-weak-lensing` (measured shear and magnification), `cosmo-supernovae` (Pantheon+ and timescape data use), `cosmo-distance-ladder-h0` and `cosmo-tensions-anomalies` (local void and $H_0$), `cosmo-cmb-lss-cross-correlations` (kSZ), `cosmo-simulations-mocks` (simulation suites).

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

Sizes, in thousands of tokens: L1 7k; approximations 7k; formalism 20k; models 9k; open 4k; results 10k; deep/averaging-and-backreaction 10k; deep/post-born-lensing 12k; deep/relativistic-number-counts-derivation 19k.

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
`python3 "${CLAUDE_SKILL_DIR}"/../*theoretical-cosmology/scripts/layers.py thcosmo-relativistic-cosmology`
and read what it prints before answering. A note applies when its subject is
the question's; you need not open the section it is attached to. An
override replaces its base section for this researcher: use it, and quote
the base value beside it, both labelled. A suppressed section is left out
and named as suppressed; use it only when the question asks for that
section's own content, and then say that the layer hides it. Say which
statements come from a local layer.

End the answer with one line, `<file>` being `skill` for this file or the
name of the reference file without extension:
`[thcosmoskill L<level> · <base, personal, project, or several joined by +> · thcosmo-relativistic-cosmology/<file>#<key>]`
The key is the comment under the heading of the section used; leave `#<key>`
out if you did not read that heading. At L4, put the paper and the place
read instead: `arXiv:<id>, <abstract or section>`. For an answer from
memory, write `[thcosmoskill — not cited by the skills; memory, not read]`.
<!-- thcosmoskill:block:end -->
