---
name: thcosmo-thermal-history
description: Use when deriving, checking or reviewing the early-universe thermal history — equilibrium thermodynamics, entropy, g_star and g_star_s, T_nu/T, Boltzmann equation and freeze-out method, kinetic decoupling, n/p freeze-out and weak-rate corrections, BBN network and codes (PRIMAT, PArthENoPE, PRyMordial, LINX), Y_P theory, D/H code discrepancy, Peebles three-level atom, Lyman-alpha escape, two-photon decay, helium recombination, HyRec, CosmoRec, RECFAST, varying m_e, dark ages.
---

# Thermal history — expert reference

Snapshot 2026-12-03. Every equation and number names its paper and
the place it was read; no equation or number is derived by an agent.
Conventions: natural units with $k_B$, $\hbar$ and $c$ set to one in Pitrou et al. (arXiv:1801.08023) [src: Sect. I.D, Eq. 7] and no $\hbar$ or $c$ written in Saikawa & Shirai (arXiv:1803.01038), all three kept by Husdal (arXiv:1609.04979) [src: Sect. 2]; $z$ is a comoving temperature $a(T)T$ in the BBN papers and a redshift in the recombination papers; $x_e=n_e/n_{\rm H}$ (arXiv:1011.3758) [src: Sect. II.A, inline]; see `references/formalism.md`, Conventions. <!-- num: not a value --> Re-read the cited paper before
an equation or a number enters a manuscript.

## File map
<!-- key: file-map -->

| Question | Load |
|---|---|
| Conventions; Boltzmann, number, energy and entropy equations; $g_\star$ definitions and the temperature–scale-factor relation; time–temperature relation and reheating bound; integrated Boltzmann equation and freeze-out; weak rates and $n/p$ freeze-out; nuclear network, detailed balance, BBN codes; Peebles equation, Lyα escape, two-photon decays; helium recombination; gas temperature and chemistry in the dark ages | `references/formalism.md` |
| Cards for standard BBN and recombination, non-standard expansion and MeV reheating, decaying relics (pointer), varying $m_e$ or α, free-form ionisation histories, modified Lyα escape, energy injection, early ionisation bursts | `references/models.md` |
| Standard-Model $g_\star$ and $Y_{\rm P}$ predictions, size of weak-rate corrections, freeze-out beyond kinetic equilibrium, recombination corrections and code accuracy, history of key results | `references/results.md` |
| Ideal-gas $g_\star$, entropy conservation, kinetic equilibrium, Born rates, Maxwell–Boltzmann nuclei, rate statistics, Saha, three-level atom and fudge factors, Sobolev and on-the-spot; convention traps; referee checklist | `references/approximations.md` |
| D/H code discrepancy, lithium, freeze-out precision, modified recombination and $H_0$, unresolved recombination points, dark-ages bursts, stale claims | `references/open-questions.md` |
| Bibliography with versions read; subtopics and where they come from | `references/sources.tsv`, `references/subtopics.tsv` |

## What an expert holds in mind
<!-- key: what-an-expert-holds-in-mind -->

- In local thermodynamical equilibrium the total entropy is conserved "whenever for all species either the chemical potential is negligible $\mu_{i}\ll T$ or the number of particles is conserved" (arXiv:1801.08023) [src: Sect. II.A.5, text after Eq. 19]; plasma entropy conservation, ignoring incomplete neutrino decoupling and QED plasma effects, gives $z_{0}^{\rm stand}=S^{1/3}(T\gg m_{e})=\left(\frac{11}{4}\right)^{1/3}\simeq 1.40102\,.$ [src: Sect. II.B, Eq. 31 and text before]. Saikawa & Shirai print the same $z_{0}=(11/4)^{1/3}\simeq 1.40102$ "obtained in the instantaneous decoupling approximation", against $z_{\rm fin}=1.39779$ from the numerical neutrino-decoupling calculation with oscillations of their Ref. 73 (arXiv:1803.01038) [src: Sect. 3.1, inline, text after Eq. 3.4].
- $g_{\star s}(T)\equiv\frac{45}{2\pi^{2}}\frac{s(T)}{T^{3}}$ (arXiv:1609.04979) [src: Eq. 27a]; with Standard-Model interactions $g_{*\rho}$ and $g_{*s}$ "do not reach the commonly used value" 106.75 "even at temperature much higher than the critical temperature of the electroweak crossover" (arXiv:1803.01038) [src: Sect. 3.4, paragraph beginning "Intriguingly"].
- The standard relic equation $\frac{dn_{\chi}}{dt}+3Hn_{\chi}=\langle\sigma v\rangle\left(n_{\chi,{\rm eq}}^{2}-n_{\chi}^{2}\right)\,,$ rests on "the usual assumption" of kinetic equilibrium during chemical freeze-out and on Maxwell–Boltzmann statistics (arXiv:1706.07433) [src: Sect. II.A, Eq. 12; ansatz Eq. 11 and text after]; for the Scalar Singlet, the relic abundance of the standard approach "can differ by up to an order of magnitude from the correct treatment" [src: Sect. V].
- If neutrinos share the plasma temperature, the Born rates obey $\overline{\Gamma}_{p\to n}={\rm e}^{-\Delta/T}\overline{\Gamma}_{n\to p}\,.$ and corrections must have equal relative size on forward and reverse rates to keep it (arXiv:1801.08023) [src: Sect. III.B, Eqs. 85–86]; PRyMordial states the same Born detailed balance (arXiv:2307.07061) [src: Sect. 2.2, text after Eq. 2.13]. Pitrou et al. take the normalisation from the neutron lifetime, $K=1/(\tau_{n}\lambda_{0}m_{e}^{5})$ (arXiv:1801.08023) [src: Sect. III.C, Eq. 90], as PRyMordial can (arXiv:2307.07061) [src: Sect. 2.2, Eq. 2.14 and text after].
- With the weak-rate corrections "all included and calculated in a self consistent way" and incomplete neutrino decoupling, Pitrou et al. "claim to reach a $10^{-4}$ accuracy on the helium-4 predicted mass fraction of $0.24709\pm 0.00017$ (when including the uncertainty on the neutron lifetime)" (arXiv:1801.08023) [src: abstract].
- "Freeze-out temperature" has several values in one paper (arXiv:1801.08023): 0.8 MeV by equality of rates [src: Sect. I.C, item 2], $8\times 10^{9}$ K where expansion overcomes both Born rates [src: Sect. III.D, first paragraph], 0.77 MeV by the Eq. 95 criterion [src: Sect. III.D, text after Eq. 95], and 0.28 MeV when the neutron abundance is subject only to beta decay [src: Sect. I.C, item 2; Sect. III.D, text after Eq. 96].
- With the same LUNA D(p,γ)³He rate, PRIMAT gives D/H $=(2.439\pm 0.037)\times 10^{-5}$ and a PArthENoPE analysis $(2.52\pm 0.07)\times 10^{-5}$; Pitrou et al., citing Pisanti et al., attribute the difference to the D(d,n)³He and D(d,p)³H rates (arXiv:2104.11148) [src: main text, fifth paragraph (values) and seventh paragraph (dd rates), inline].
- Peebles equation: $\dot{x}_{e}=-C\left(n_{\rm H}x_{e}^{2}\alpha_{\rm B}-4x_{1s}\beta_{\rm B}\textrm{e}^{-E_{21}/T_{\rm r}}\right),$ with $C$ the probability that an atom in the $n=2$ shell reaches the ground state before being photoionised, "as noted by Peebles" (arXiv:1011.3758) [src: Sect. II.A, Eqs. 10–11]; escape via Lyα redshifting (Sobolev, Eq. 5) and 2s two-photon decay, $\Lambda_{2s,1s}\approx 8.22$ s⁻¹ [src: Sect. II.A, inline, text after Eq. 5].
- At $z\gtrsim 1000$ recombination is limited by the $n=2$ bottleneck; at $z\lesssim 700$ it is "highly sensitive to the exact value of the effective recombination coefficient" and needs a multilevel atom (arXiv:1011.3758) [src: Sect. II.B].
- "In agreement with earlier computations", Chluba & Thomas find that 2s–1s Raman scattering delays recombination by "DN_e/N_e~0.9% at z~920" (arXiv:1010.3631) [src: abstract]; HyRec-2 runs "in under one millisecond on a standard laptop" with "no noticeable bias in any cosmological parameters" up to ℓ = 5000 even for an ideal cosmic-variance-limited experiment (arXiv:2007.14114) [src: abstract].
- He I recombination is "a highly non-equilibrium process", with four decay channels including H I photoionisation by 584 Å photons and the 591 Å intercombination line (arXiv:1011.3758) [src: Sects. VI.B–VI.C].
- After recombination the ionisation fraction "is sufficient to maintain $T_{\rm g}\approx T_{\rm r}$ up to $z\approx 300$ via Compton heating of the gas", and at $z\lesssim 100$ the gas "cools almost adiabatically, with $T_{\rm g}\approx 0.02(1+z)^{2}$ K" (arXiv:1211.3319) [src: Sect. 4, inline, text after Eq. 19]; the same review says that below $z\approx 500$ matter and radiation are "no longer efficiently coupled by Compton scattering" [src: Sect. 6.5, inline], a different statement, not a slip.
- Using Planck and ACT data including lensing, a perturbative $m_e(z)$ "fully resolves the Hubble tension", but once DESI DR2 BAO data are added such modifications "cannot fully resolve the Hubble tension" (arXiv:2606.06495) [src: abstract].

## Checks a referee makes
<!-- key: checks-a-referee-makes -->

- Source and treatment of $g_\star(T)$ and $g_{\star s}(T)$; $dg_s/dT$ kept in freeze-out.
- Kinetic equilibrium during freeze-out checked, or the phase-space equation solved.
- BBN code, version, rate compilation (dd reactions and D(p,γ)), $\tau_n$, weak-rate corrections and normalisation scheme; the $N_{\rm eff}^{\rm SM}$ baseline of arXiv:2012.02726 [src: abstract].
- Recombination code and its corrections; a modified-recombination model compared against a baseline computed the same way.
- Dark-ages gas temperature with Compton coupling, and the decoupling redshift with its source. Details: `references/approximations.md`, last section.

## Errors that recur
<!-- key: errors-that-recur -->

- Using $g_\star=106.75$ above the electroweak scale (arXiv:1803.01038, abstract).
- Quoting $N_{\rm eff}=3.046$ (arXiv:1505.01076, footnote 1) instead of $3.0440 \pm 0.0002$ (arXiv:2012.02726, abstract).
- Reading $z$ in a BBN paper as a redshift: it is $a(T)T$ (arXiv:1801.08023, Eq. 27); reading η as the baryon-to-photon ratio next to Eq. 125 of the same paper, where it is the Sommerfeld parameter.
- Correcting forward and reverse weak rates by different relative amounts, which breaks detailed balance (arXiv:1801.08023, Eq. 86).
- Treating the step in $g_\star$ at a QCD critical temperature of Husdal's "simple model" (arXiv:1609.04979, Sect. 8) as the Standard-Model result; Saikawa & Shirai describe "the continuous nature of the QCD crossover" (arXiv:1803.01038, abstract).
- Copying Galli & Palla's $T_{\rm r}\propto(1+z)^{-1}$, $T_{\rm g}\propto(1+z)^{-2}$ (arXiv:1211.3319) [src: Sect. 6.5, inline] as printed, against $T_{\rm g}\approx 0.02(1+z)^{2}$ K in their Sect. 4 [src: Sect. 4, inline, text after Eq. 19].
- Mixing photoionisation at $T_{\rm M}$ (arXiv:astro-ph/9909275, Sect. 3) and at $T_{\rm r}$ (arXiv:1011.3758, Eq. 2) between codes without saying which.
- Calling the D/H–CMB comparison settled without naming the code and dd rates (arXiv:2104.11148; arXiv:2011.11537).

## Related skills
<!-- key: related-skills -->

- `thcosmo-neutrinos-light-relics`: neutrino decoupling, $N_{\rm eff}^{\rm SM}$ and its QED corrections, $\Delta N_{\rm eff}$ and lepton asymmetries; here only the entropy bookkeeping that sets $T_\nu/T$.
- `thcosmo-dark-matter-models`: freeze-out, freeze-in and non-standard histories as dark-matter production mechanisms; here the Boltzmann equation as a method and its kinetic-equilibrium assumption.
- `thcosmo-cosmological-perturbations`: FLRW background, Friedmann equations and the Einstein–Boltzmann hierarchy; `thcosmo-dark-energy`: early dark energy.
- `thcosmo-cmb-physics`: spectral distortions and thermalisation, Thomson visibility in the anisotropies; `thcosmo-cosmic-dawn-igm`: 21 cm spin temperature and the IGM after the dark ages; `thcosmo-tensions-model-building`: modified recombination as a response to the $H_0$ tension.
- cosmoskill `cosmo-bbn` (measured abundances, nuclear-rate and neutron-lifetime measurements), `cosmo-cmb` (CMB values), `cosmo-early-universe-exotica` (varying α or $m_e$, energy injection, distortions as measured), `cosmo-neutrinos-dark-matter` (measured $N_{\rm eff}$), `cosmo-reionization-21cm` (21 cm measurements).

<!-- thcosmoskill:block:start — generated by tools/sync_blocks.py, do not edit by hand -->
## Levels and layers
<!-- key: levels-and-layers -->

Answer at the lowest level that answers the question, then stop.

| Level | Read | Holds |
|---|---|---|
| L1 | this file only | the headline equations and values, the state of the domain, the checks a referee makes, the errors that recur |
| L2 | one file of `references/` | what this file does not hold: the formalism and its conventions, the model landscape, other results and their history, the validity of each approximation, open questions |
| L3 | one dossier of `deep/` | none in this skill yet: say so and answer at L2 |
| L4 | the cited paper itself | what L1 to L3 quote; required before an equation or a number is written as checked into a manuscript, a proposal or a referee report, and when two statements of the skills disagree |

Sizes, in thousands of tokens: L1 6k; approximations 5k; formalism 15k; models 4k; open 4k; results 4k.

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
`python3 "${CLAUDE_SKILL_DIR}"/../*theoretical-cosmology/scripts/layers.py thcosmo-thermal-history`
and read what it prints before answering. A note applies when its subject is
the question's; you need not open the section it is attached to. An
override replaces its base section for this researcher: use it, and quote
the base value beside it, both labelled. A suppressed section is left out
and named as suppressed; use it only when the question asks for that
section's own content, and then say that the layer hides it. Say which
statements come from a local layer.

End the answer with one line, `<file>` being `skill` for this file or the
name of the reference file without extension:
`[thcosmoskill L<level> · <base, personal, project, or several joined by +> · thcosmo-thermal-history/<file>#<key>]`
The key is the comment under the heading of the section used; leave `#<key>`
out if you did not read that heading. At L4, put the paper and the place
read instead: `arXiv:<id>, <abstract or section>`. For an answer from
memory, write `[thcosmoskill — not cited by the skills; memory, not read]`.
<!-- thcosmoskill:block:end -->
