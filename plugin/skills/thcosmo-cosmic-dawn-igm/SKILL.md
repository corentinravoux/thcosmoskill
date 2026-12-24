---
name: thcosmo-cosmic-dawn-igm
description: Use when deriving, checking or reviewing the theory of the intergalactic medium, cosmic dawn or reionisation — photoheating, temperature–density relation, filtering scale, Gunn–Peterson, damping wing, FGPA, Lyα forest bias and EFT, UV background, 21 cm spin temperature, Wouthuysen–Field, Lyα and X-ray heating, global signal, 21 cm power spectrum, 21 cm forest, minihalos, Population III stars, Lyman–Werner feedback, clumping factor, photon budget, excursion-set bubbles, 21cmFAST, SCRIPT.
---

# Cosmic dawn and the intergalactic medium — expert reference

Snapshot 2026-12-23. Every equation and number names its paper and
the place it was read; no equation or number is derived by an agent.
Conventions: overdensity $\Delta$ and contrast $\delta$; the temperature–density slope is $\gamma-1$; $\Gamma_{\rm HI}$ is the photoionisation rate per neutral atom; intensities are energy intensities in the reionisation papers and photon-number
intensities for the Lyα background in the 21 cm papers, energy units for
the Lyman–Werner $J_{21}$; the sign of the forest velocity-gradient variable, the recombination case and the clumping factor change from paper to paper; see `references/formalism.md`, Conventions. <!-- num: not a value --> Re-read the cited paper before
an equation or a number enters a manuscript.

## File map
<!-- key: file-map -->

| Question | Load |
|---|---|
| Conventions; ionisation equilibrium and heating; temperature–density relation; filtering scale; Gunn–Peterson depth and damping wing; FGPA, forest bias and effective field theory; ultraviolet background; spin temperature and Wouthuysen–Field coupling; Lyα and X-ray heating, global signal; relative velocity of baryons and dark matter; minimum halo mass for Population III stars; 21 cm power spectrum; 21 cm forest and minihalos; filling-factor equation and clumping; bubble models and semi-numerical codes | `references/formalism.md` |
| Cards: background synthesis, helium reionisation by quasars, FGPA, forest effective field theory, standard 21 cm signal, excess radio background, Population III stars, Zeus21, photon counting, outside-in, excursion sets and 21cmFAST, SCRIPT, AMBER, late reionisation | `references/models.md` |
| Post-front temperatures, smoothing scale, forest and background effects, heating floors, accuracy of perturbative 21 cm models, 21 cm forest absorbers, effect of Population III stars, clumping values, history of key results | `references/results.md` |
| When each approximation holds and how it fails; convention traps; referee checklist | `references/approximations.md` |
| CMB and Lyα heating disputes, multiple scattering, EDGES, what the 21 cm forest probes, which halos form Population III stars, photon budget, end of reionisation, helium timing, forest modelling, forecasts, stale claims | `references/open-questions.md` |
| How $x_\alpha$, $S_\alpha$ and the colour temperature follow from the resonant line profile (recoil, spin exchange, Fokker–Planck expansion); ranges of the fits; how the Lyα heating rate is obtained and why published rates differ; the two arguments on CMB heating step by step | `deep/lyman-alpha-coupling-and-heating.md` |
| How the bias expansion of a line-of-sight dependent tracer, the velocity-gradient bias, the one-loop 3D flux power and its integral to the 1D power are obtained; the counterterms of the 1D power; priors on the coefficients from simulations | `deep/forest-bias-and-one-loop-eft.md` |
| How an excursion-set ionisation field is built (barrier, filter, flagging, partial cells, sinks, mean free path); where photons are lost and how much; the conserving and calibrated schemes and their effect on history, H I bias and 21 cm power; what radiative transfer tests | `deep/excursion-set-reionisation-and-photon-conservation.md` |
| Bibliography with versions read; subtopics and where they come from | `references/sources.tsv`, `references/subtopics.tsv` |

## What an expert holds in mind
<!-- key: what-an-expert-holds-in-mind -->

- Long after reionisation, unshocked gas follows $T=T_{0}(1+\delta)^{\gamma-1}$ (arXiv:astro-ph/9612232) [src: Sect. 3.1.1, Eq. 14], derived for overdensity ≲ 5 and uniform reionisation [src: abstract]; the slope is $\gamma-1=0.59$ for a recombination coefficient falling as the 0.7 power of temperature, in the photoheating-only limit, and it is not set by a balance of heating against expansion cooling (arXiv:1505.07875) [src: Sect. 3, text after Eq. 11; Sect. 6].
- The temperature left by a hydrogen ionisation front depends mainly on the front speed over most of the parameter space: typically 17,000–22,000 K in the first half of reionisation, possibly 25,000–30,000 K near its end if fronts reach about $10^4$ km/s (arXiv:1807.09282) [src: abstract].
- Pressure smoothing follows the thermal history: the filtering scale "at a given time is equal to the Jeans scale at some earlier time" (arXiv:astro-ph/9706219) [src: Sect. 3, text after Eq. 9].
- The fluctuating Gunn–Peterson approximation gives $\tau\propto\rho_{b}^{2}T^{-0.7}$ in photoionisation equilibrium for temperatures near $10^4$ K (arXiv:astro-ph/9708018) [src: Sect. 2.1, Eq. 2, first proportionality]; against four hydrodynamical simulations at Cosmic Noon it is excellent at lower density and breaks down at higher density because of feedback, with significant deviations caused by hydrodynamical effects even without added feedback (arXiv:2201.10169) [src: abstract].
- The forest has a velocity bias because $F=e^{-\tau}$ is non-linear in a conserved quantity; $b_{\eta}=\left\langle F\mathrm{ln}F\right\rangle$ is exact only without thermal broadening (as printed; the paper's own definition of $b_\eta$, Eq. 2.2, divides by the mean flux) (arXiv:1509.07875) [src: Sect. 2.2, Eq. 2.15 (PDF v2); abstract].
- One-loop effective field theory with free coefficients fits simulated 3D and 1D forest power below one percent up to k = 3 h Mpc⁻¹ at $z=2.8$ (arXiv:2309.10133) [src: abstract]; when the assumption that the non-linear coefficients are cosmology-independent functions of the linear bias is loosened, the $\sigma_8$ limit from the SDSS one-dimensional power degrades by a factor of 3 (arXiv:2405.13208) [src: abstract].
- When the Lyα colour temperature tends to the gas temperature, $1-\frac{T_{\gamma}}{T_{S}}=\frac{x_{c}+x_{\alpha}}{1+x_{c}+x_{\alpha}}\,\left(1-\frac{T_{\gamma}}{T_{K}}\right)$ (arXiv:1909.13740) [src: Sect. 1.2, Eq. 1.13].
- Whether the CMB heats neutral gas through Lyα photons is disputed: a correction of about 10 % to the gas temperature at $z=17$ without X-ray heating (arXiv:1804.02406) [src: abstract], or negligible once a cancelling hyperfine term is kept, for hyperfine levels in a steady state (arXiv:2105.14516) [src: Sect. 2, text after Eq. 4].
- The diffusion approximation overestimates the Lyα recoil heating efficiency 3.8 times in the case computed from the full transfer equation, point continuum sources at $z=10$ in gas at 10 K (arXiv:2607.03400) [src: Sect. 3 (PDF v1)].
- In linear theory the 21 cm power is a polynomial in $\mu^2$ whose $\mu^4$ term isolates the density power (arXiv:astro-ph/0409572) [src: Sect. 4, Eq. 6 and text after Eq. 8]; when ionisation fluctuations are strong, as at the half-ionised epoch, linear theory errs by about 30 % at k ~ 0.1–1 h/Mpc (arXiv:1104.2094) [src: abstract].
- During reionisation the 21 cm field can be expanded in bias operators: a few percent for $k\lesssim0.8\,h$/Mpc and neutral fraction ≳ 0.4 against the THESAN simulations (arXiv:2205.06270) [src: abstract].
- Counts of 21 cm forest absorbers do not separate warm dark matter from heating of the gas, since both reduce them; the one-dimensional power spectrum is proposed to break the degeneracy (arXiv:2307.04130) [src: Results, paragraphs before and on Fig. 3], in a calculation that neglects peculiar velocities [src: Methods, "The 21-cm forest signal"], which raise the small-scale power (arXiv:2412.06879) [src: Appendix B].
- With H₂ self-shielding, raising the Lyman–Werner background from zero to $J_{21}$ doubles the critical halo mass for Population III stars, an increase nearly an order of magnitude smaller than in earlier results without self-shielding (arXiv:2010.04169) [src: Sect. 5, item 3]; whether that mass depends on redshift differs between simulations (arXiv:2008.05663) [src: Sect. 4.3; arXiv:2010.04169, Sect. 4.3].
- ${dQ_{\rm HII}\over dt}={\dot{n}_{\rm ion}\over\bar{n}_{\rm H}}-{Q_{\rm HII}\over\bar{t}_{\rm rec}}$ (arXiv:astro-ph/9809058) [src: Sect. 3.1, Eq. 20] assumes that all escaping photons are absorbed by the diffuse gas and can return values above one; its escape fraction and clumping factor "are not independent" (arXiv:2208.02260) [src: Sect. 5.1, text after Eq. 36].
- Simulated clumping factors peak at 5–20 after an ionisation front and relax to about 3 within 300 Myr (arXiv:2002.02467) [src: abstract]; the mean free path and photoionisation rate measured at $z=5$–6 give about 12 under ionisation equilibrium (arXiv:2406.18186) [src: abstract].
- Excursion-set ionisation maps do not conserve photon number, and their large-scale H I bias can be non-converged by as much as about 20–25 % in conservative implementations with cells of 5–10 $h^{-1}$cMpc, even when the photon non-conservation is only about 3–4 % (arXiv:1807.00836) [src: abstract].

## Checks a referee makes
<!-- key: checks-a-referee-makes -->

- `[der]` Epoch of the temperature–density relation; smoothing scale varied independently of the instantaneous temperature.
- `[der]` Definition of the flux field and sign of η behind every forest bias.
- `[der]` Lyα heating: which approximation, and whether a CMB term is added; wing scattering included or not.
- `[der]` Clumping factor: definition, density threshold, temperature, and its match with the escape fraction.
- `[der]` Semi-numerical code: photon conservation, cell size, treatment of sinks.
- `[der]` Ionised fraction: volume filling factor or mass-weighted. Details: `references/approximations.md`, last section.

## Errors that recur
<!-- key: errors-that-recur -->

- Explaining the slope of the temperature–density relation by adiabatic cooling (arXiv:1505.07875, Sect. 6).
- Using the approximate damping-wing formula far from resonance: in the example of a source at $z=9$ the error is about 20 % at $\Delta\lambda/\lambda=0.02$ and a factor of 2 at 0.06 (arXiv:astro-ph/9708253) [src: Sect. 2, text after Eq. 2].
- Taking a Gunn–Peterson trough as proof of a neutral medium (arXiv:astro-ph/9812306, abstract).
- Quoting the −165 mK floor of the global signal without saying that it includes Lyα heating from an approximate line profile and CMB heating (arXiv:2101.01777, abstract and Sect. 3.2.1).
- Copying the velocity factor of Pritchard & Loeb 2012, Eq. 7 (arXiv:1109.6012), which is printed inverted with respect to the optical depth of arXiv:astro-ph/0608032, Eq. 16.
- Treating the EDGES profile as an established signal: SARAS 3 rejects its best fit at 95.3 % confidence (arXiv:2112.06778) [src: abstract].
- Comparing clumping factors with different definitions (arXiv:2208.02260, Sect. 5.1; arXiv:2606.18382, abstract).
- Using a fitted minimum halo mass for Population III stars outside the fluxes, velocities and redshifts of its simulations (arXiv:2501.17540) [src: Sect. 3.2; Appendix A].

## Related skills
<!-- key: related-skills -->

- `thcosmo-thermal-history`: recombination, residual ionisation, gas temperature and collisional coupling in the dark ages.
- `thcosmo-cmb-physics`: Thomson optical depth, reionisation bump and kinetic Sunyaev–Zel'dovich effect.
- `thcosmo-nonlinear-structure`: excursion-set and halo-model theory; `thcosmo-lss-perturbation-theory`: effective field theory of large-scale structure, bias and redshift-space distortions of galaxies.
- `thcosmo-dark-matter-models`: exotic heating or cooling of the gas, warm and fuzzy dark matter in the forest.
- cosmoskill `cosmo-lyman-alpha` (forest measurements) and `cosmo-reionization-21cm` (reionisation and 21 cm measurements).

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

Sizes, in thousands of tokens: L1 6k; approximations 6k; formalism 24k; models 7k; open 7k; results 6k; deep/excursion-set-reionisation-and-photon-conservation 13k; deep/forest-bias-and-one-loop-eft 15k; deep/lyman-alpha-coupling-and-heating 15k.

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
`python3 "${CLAUDE_SKILL_DIR}"/../*theoretical-cosmology/scripts/layers.py thcosmo-cosmic-dawn-igm`
and read what it prints before answering. A note applies when its subject is
the question's; you need not open the section it is attached to. An
override replaces its base section for this researcher: use it, and quote
the base value beside it, both labelled. A suppressed section is left out
and named as suppressed; use it only when the question asks for that
section's own content, and then say that the layer hides it. Say which
statements come from a local layer.

End the answer with one line, `<file>` being `skill` for this file or the
name of the reference file without extension:
`[thcosmoskill L<level> · <base, personal, project, or several joined by +> · thcosmo-cosmic-dawn-igm/<file>#<key>]`
The key is the comment under the heading of the section used; leave `#<key>`
out if you did not read that heading. At L4, put the paper and the place
read instead: `arXiv:<id>, <abstract or section>`. For an answer from
memory, write `[thcosmoskill — not cited by the skills; memory, not read]`.
<!-- thcosmoskill:block:end -->
