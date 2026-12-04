---
name: thcosmo-cmb-physics
description: Use when deriving, checking or reviewing CMB anisotropy and spectrum theory — acoustic oscillations, sound horizon, baryon loading, Thomson scattering, tight coupling, Silk damping, Stokes Q/U, E/B and G/C modes, TE phase, cosmic birefringence, reionisation bump and optical depth tau, patchy screening, ISW, Rees-Sciama, moving lens, tSZ, kSZ, relativistic SZ, lensing potential, lensed spectra, lensing B modes, post-Born, Kompaneets, y and mu distortions, thermalisation.
---

# CMB physics — expert reference

Snapshot 2026-12-03. Every equation and number names its paper and
the place it was read; no equation or number is derived by an agent.
Conventions: conformal time η with $\dot{\tau}\equiv n_{e}\sigma_{T}a$ the differential optical depth in Hu & Dodelson (arXiv:astro-ph/0110414) [src: Sect. 3.6, inline, text after Eq. 19], but τ is conformal time in Zaldarriaga & Seljak (arXiv:astro-ph/9609170); a tilde marks lensed fields in Lewis & Challinor (arXiv:astro-ph/0601594) and unlensed fields in Bianchini & Maniyar (arXiv:2501.13913); the U sign and the polarisation angle follow the CMB, not the IAU, convention in Komatsu (arXiv:2202.13919); Chluba's μ has the opposite sign to the thermodynamic one (arXiv:2502.05188) (`references/formalism.md`, "Conventions"; hub atlas `conventions.md`). Re-read the cited paper before
an equation or a number enters a manuscript.

## File map
<!-- key: file-map -->

| Question | Load |
|---|---|
| Conventions of the main sources; acoustic oscillator, baryon loading, peak positions; Thomson scattering, tight coupling, viscosity and diffusion damping; Stokes parameters, E/B and G/C, parity, birefringence; optical depth and reionisation imprint, patchy screening; ISW, Rees–Sciama, moving lens; tSZ, relativistic SZ, kSZ, polarised SZ; lensing potential, lensed spectra, quadratic estimators; Kompaneets equation, y and μ, visibility, heating by acoustic dissipation, distortion anisotropies | `references/formalism.md` |
| Cards for the tanh reionisation history, Chern–Simons cosmic birefringence, the ΛCDM distortion signal, and decaying relics and energy release, each with status | `references/models.md` |
| E/B and parity theorems, computed standard-model values (damping scale, polarised fraction, lensing B modes, thermalisation, ΛCDM distortions), FIRAS bounds, history of key results | `references/results.md` |
| Tight coupling, oscillator idealisations, instantaneous recombination, Born and lowest-order lensing, flat sky, Kompaneets and non-relativistic SZ, zeroth-order distortion energetics; convention traps; referee checklist | `references/approximations.md` |
| The τ and CMB–BAO debate, birefringence, ΛCDM distortions and their anisotropies, secondaries not yet measured; misconceptions | `references/open-questions.md` |
| Bibliography with versions read; subtopics and where they come from | `references/sources.tsv`, `references/subtopics.tsv` |

## What an expert holds in mind
<!-- key: what-an-expert-holds-in-mind -->

- Baryon-loaded oscillator, which Hu & Dodelson credit to Hu & Sugiyama 1995: $c_{s}^{2}{d\over d\eta}(c_{s}^{-2}\dot{\Theta})+c_{s}^{2}k^{2}\Theta=-{k^{2}\over 3}\Psi-c_{s}^{2}{d\over d\eta}(c_{s}^{-2}\dot{\Phi})\,,$ with $c_{s}=1/\sqrt{3(1+R)}$ (arXiv:astro-ph/0110414) [src: Sect. 3.4, Eq. 16]; baryons "enhance only the compressional phase, i.e. every other peak" [src: Sect. 3.4].
- Peaks sit at $\ell_{n}\approx n\ell_{\rm a},\qquad\ell_{\rm a}\equiv\pi D_{*}/s_{*}\,.$ (arXiv:astro-ph/0110414) [src: Sect. 3.1, Eq. 11]; the authors' estimate $\ell_1\approx 200$ is for "a flat matter dominated universe" [src: Sect. 3.1].
- Damping: "of order" $e^{-k^{2}\eta/\dot{\tau}}$, with $k_{\rm d}s_{*}\approx 10$ from numerical integration (arXiv:astro-ph/0110414) [src: Sect. 3.6, inline, text after Eq. 20]; heat conduction $A_{\rm h}=R^{2}/(1+R)$, viscosity $A_{\rm v}=16/15$ [src: Sect. 3.6, inline].
- "Only a quadrupole temperature anisotropy in the radiation generates a net linear polarization from Thomson scattering" (arXiv:astro-ph/0110414) [src: Sect. 3.7]; polarisation peaks are out of phase with temperature peaks [src: Sect. 3.7].
- E and B: $a_{E,lm}=-(a_{2,lm}+a_{-2,lm})/2$ $a_{B,lm}=i(a_{2,lm}-a_{-2,lm})/2.$ (arXiv:astro-ph/9609170) [src: Sect. II, Eq. 6]; "in linear theory, scalar perturbations can produce only G-type polarization and not C-type polarization" (arXiv:astro-ph/9611125) [src: Sect. II.3].
- Birefringence: $C_{\ell}^{EB,{\mathrm{o}}}=\frac{1}{2}\sin(4\beta)(C_{\ell}^{EE}-C_{\ell}^{BB})+C_{\ell}^{EB}\cos(4\beta)\,.$ (arXiv:2202.13919) [src: Eq. 23]; the Planck hint "exceeds 3σ" but "is not yet sufficient to claim a convincing detection" [src: section "Results from the Planck polarisation data"].
- Optical depth: $\tau=n_{\mathrm{H}}c\sigma_{\mathrm{T}}\int_{0}^{z_{\mathrm{max}}}\mathrm{d}zx_{\mathrm{e}}(z)\frac{(1+z)^{2}}{H(z)},$ (arXiv:2508.21069) [src: Sect. 1, Eq. 1]; the small-scale (ℓ > 30) route to τ is "sensitive to the choice of cosmological model" [src: abstract].
- Lensing potential in the Born approximation: $\psi({\hat{\mathbf{n}}})\equiv-2\int_{0}^{\chi_{*}}{\text{d}}\chi\,\frac{f_{K}(\chi_{*}-\chi)}{f_{K}(\chi_{*})f_{K}(\chi)}\Psi(\chi{\hat{\mathbf{n}}};\eta_{0}-\chi),$ (arXiv:astro-ph/0601594) [src: Sect. 3, Eq. 3.3]; post-Born corrections to the convergence spectrum are "approximately 0.2%", as credited by arXiv:2501.13913 [src: Sect. 2.1].
- Lensing of scalar E modes gives a "nearly white" $C_{l}^{B}\sim 2\times 10^{-6}\mu\rm{K}^{2}$, about 5 μK-arcmin (arXiv:astro-ph/0601594) [src: Sect. 5.4, inline].
- tSZ: $\frac{\Delta T_{\rm tSZ}}{T_{\rm CMB}}=f(x)y\,,$ with $y=\int\frac{k_{B}T_{e}}{m_{e}c^{2}}n_{e}\sigma_{T}\,\mathop{}\!\mathrm{d}l\,,$ (arXiv:2501.13913) [src: Sect. 3.1.1, Eqs. 15–16]; the kSZ effect "preserves the blackbody shape" [src: Sect. 3.1.2].
- μ from energetics: $\mu_{0}\approx\frac{3}{\kappa}\left[\frac{\Delta\rho_{\gamma}}{\rho_{\gamma}}-\frac{4}{3}\frac{\Delta N_{\gamma}}{N_{\gamma}}\right]\approx 1.401\left[\frac{\Delta\rho_{\gamma}}{\rho_{\gamma}}-\frac{4}{3}\frac{\Delta N_{\gamma}}{N_{\gamma}}\right],\frac{\Delta T}{T_{i}}\approx 0.6389\,\frac{\Delta\rho_{\gamma}}{\rho_{\gamma}}-0.5185\,\frac{\Delta N_{\gamma}}{N_{\gamma}}\approx 0.4561\mu_{0}+\frac{1}{3}\frac{\Delta N_{\gamma}}{N_{\gamma}}$ (arXiv:2502.05188) [src: Sect. 4.2, Eq. 18]; energy injected above $z_{\rm dc}\approx 1.98\times 10^{6}$ is "heavily suppressed" in μ today [src: Sect. 4.4, text after Eq. 25].
- ΛCDM distortions: $\mu\approx 2.0\times 10^{-8}$ and $y\approx 3.6\times 10^{-9}$ from acoustic dissipation and adiabatic cooling, "uncertain to within ≃10% in ΛCDM" (arXiv:2502.05188) [src: Sect. 6.2, inline, last paragraph shown]; FIRAS limits, as quoted there, are $|y|\lesssim 1.5\times 10^{-5}$ and $|\mu|\lesssim 9.0\times 10^{-5}$ (95 % c.l.) [sec: Sect. 4.5].
- Distortion anisotropies need a gauge-covariant treatment: the stationary anisotropy "has the spectrum of a frequency-shifted background Bose-Einstein distribution rather than a temperature-shifted blackbody" (arXiv:2611.38173) [src: abstract].

## Checks a referee makes
<!-- key: checks-a-referee-makes -->

- Metric, potential names and time variable written; τ defined (optical depth or conformal time).
- Stokes-U and polarisation-angle convention (IAU or CMB) and E/B normalisation stated; birefringence sign tied to the written coupling.
- Lensed versus unlensed labelled; lensing approximation stated (lowest order or correlation function, Born or post-Born, flat or curved sky).
- Relativistic SZ included where electron temperatures require it; which y is meant.
- Distortions: zeroth-order energetics or full thermalisation; visibility function; for anisotropies, gauge and source frame.
- Reionisation: history parameterisation and the route to τ. Details: `references/approximations.md`, last section.

## Errors that recur
<!-- key: errors-that-recur -->

- Copying a lensed-spectrum formula between Lewis & Challinor (tilde = lensed) and Bianchini & Maniyar (tilde = unlensed) without swapping the tildes (arXiv:astro-ph/0601594, Sect. 3; arXiv:2501.13913, Eq. 3).
- Reading τ in Zaldarriaga & Seljak (arXiv:astro-ph/9609170) or Seljak & Zaldarriaga as the optical depth; it is conformal time.
- Flipping the sign of U, of the polarisation angle or of β between IAU and CMB conventions, or between the $-\frac{\alpha}{4f}$ and $\frac{1}{4}g_a$ forms of the coupling (arXiv:2202.13919) [src: section "Rotation of the plane of linear polarisation", Eq. 7 and text after Eq. 13].
- Mixing E/B spectra with G/C spectra of Kamionkowski, Kosowsky & Stebbins (arXiv:astro-ph/9611125) without the factor in $a_{(\ell m)}^{\rm G}=a_{\ell m}^{\rm E}/\sqrt{2}$ (arXiv:1510.06042) [src: Sect. 4.1, inline].
- Using the cluster y of Bianchini & Maniyar (Eq. 16, $T_e$) where the cosmological y of Chluba (Eq. 17, $T_e-T_z$) is meant; confusing $f(x)$, $g(x)$ and $Y(x)$.
- Using the non-relativistic tSZ spectrum for hot clusters (above 5 keV in arXiv:2502.05188, Sect. 3.2; above 10 keV in arXiv:2501.13913, Sect. 3.1.1).
- Taking Bianchini & Maniyar's printed Eqs. 12, 14 and 25 at face value (integration limits, $T_{\rm ML}$, the ΔT symbol) (arXiv:2501.13913) [src: Sects. 2.2, 2.3, 3.3]; see `references/formalism.md`, "Not verified".
- Treating the CMB τ as model independent, or the Planck low-ℓ τ as settled: see the debate in `references/open-questions.md` (arXiv:2504.16932, arXiv:2508.21069, arXiv:2607.26373).

## Related skills
<!-- key: related-skills -->

- `thcosmo-cosmological-perturbations`: Einstein–Boltzmann hierarchy, gauges, adiabatic and isocurvature initial conditions, line-of-sight integration as an algorithm and code accuracy; here only the CMB-specific physics.
- `thcosmo-thermal-history`: recombination physics (hydrogen and helium, two-photon and Lyα escape) and recombination codes, which set the visibility function and $\dot\tau$ used here.
- `thcosmo-primordial-correlators`: primordial non-Gaussianity, including μT and μE as its probes; `thcosmo-cosmological-gravitational-waves`: primordial tensors and their B modes; `thcosmo-pbh-defects`: cosmic strings behind curl lensing and vector modes.
- `thcosmo-lss-perturbation-theory`: the EFT used for kSZ bispectra; `thcosmo-relativistic-cosmology` (planned): the general lensing formalism; `thcosmo-cosmic-dawn-igm` (planned): reionisation modelling.
- cosmoskill `cosmo-cmb` (measured spectra, likelihoods, τ, $A_L$), `cosmo-cmb-lss-cross-correlations` (ISW, kSZ, tSZ and lensing cross-correlation measurements), `cosmo-reionization-21cm` (τ and reionisation data), `cosmo-early-universe-exotica` (distortion limits), `cosmo-inflation-primordial` (birefringence and B-mode measurements).

<!-- thcosmoskill:block:start — generated by tools/sync_blocks.py, do not edit by hand -->
## Levels and layers
<!-- key: levels-and-layers -->

Answer at the lowest level that answers the question, then stop.

| Level | Read | Holds |
|---|---|---|
| L1 | this file only | the headline equations and values, the state of the domain, the checks a referee makes, the errors that recur |
| L2 | one file of `references/` | what this file does not hold: the formalism and its conventions, the model landscape, other results and their history, the validity of each approximation, open questions |
| L3 | one dossier of `deep/` | none in this skill yet: say so and answer at L2 |
| L4 | the cited paper itself | what L1 to L3 quote; required before an equation or a number goes into a manuscript, a proposal or a referee report, and when two statements of the skills disagree |

Sizes, in thousands of tokens: L1 5k; approximations 5k; formalism 15k; models 3k; open 3k; results 3k.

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
  cannot be read, say that L4 was required and not done; never give its
  content from memory.
- Papers newer than the sweep date above, papers that cite a given paper,
  and papers not on arXiv are outward tasks. Only when the question asks for
  them, follow `references/adapters.md` of the hub `theoretical-cosmology`.
  Never name a tool that is not among your tools.
- Quote a number or an equation only with its paper and the place it was
  read (an equation with its equation number), or, for a code fact, its
  `[doc]` page and read date, as the skill gives them; the skill holds no
  number and no equation of its own making. State the conventions the
  equation assumes (metric signature, units, Fourier and normalisation
  conventions) when the skill gives them. A formula may be applied, or a
  derivation carried out, for the asker; label the result as derived.

Local layers: if a directory `.thcosmoskill/` exists in the working directory,
in one of its parents, or in the home directory, or if `THCOSMOSKILL_HOME` is
set, run
`python3 "${CLAUDE_SKILL_DIR}"/../*theoretical-cosmology/scripts/layers.py thcosmo-cmb-physics`
and read what it prints before answering. A note applies when its subject is
the question's; you need not open the section it is attached to. An
override replaces its base section for this researcher: use it, and quote
the base value beside it, both labelled. A suppressed section is left out
and named as suppressed; use it only when the question asks for that
section's own content, and then say that the layer hides it. Say which
statements come from a local layer.

End the answer with one line, `<file>` being `skill` for this file or the
name of the reference file without extension:
`[thcosmoskill L<level> · <base, personal, project, or several joined by +> · thcosmo-cmb-physics/<file>#<key>]`
The key is the comment under the heading of the section used; leave `#<key>`
out if you did not read that heading. At L4, put the paper and the place
read instead: `arXiv:<id>, <abstract or section>`.
<!-- thcosmoskill:block:end -->
