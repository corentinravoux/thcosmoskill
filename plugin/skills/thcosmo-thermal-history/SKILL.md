---
name: thcosmo-thermal-history
description: Use when deriving, checking or reviewing the early-universe thermal history — equilibrium thermodynamics, entropy, g_star and g_star_s, T_nu/T, Boltzmann equation and freeze-out method, kinetic decoupling, n/p freeze-out and weak-rate corrections, BBN network and codes (PRIMAT, PArthENoPE, PRyMordial, LINX), Y_P theory, D/H code discrepancy, Peebles three-level atom, Lyman-alpha escape, two-photon decay, helium recombination, HyRec, CosmoRec, RECFAST, varying m_e, dark ages.
---

# Thermal history — expert reference

Snapshot 2026-12-03. Every equation and number names its paper and
the place it was read; no equation or number is derived by an agent.
Conventions: no $\hbar$, $c$ or $k_B$ written in Pitrou et al. (arXiv:1801.08023) and Saikawa & Shirai (arXiv:1803.01038), all three kept by Husdal (arXiv:1609.04979); $z$ is a comoving temperature $a(T)T$ in the BBN papers and a redshift in the recombination papers; $x_e=n_e/n_{\rm H}$ (arXiv:1011.3758) [src: Sect. II.1, inline]; see `references/formalism.md`, Conventions. <!-- num: not a value --> Re-read the cited paper before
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

- Total entropy is conserved in equilibrium whenever, for every species, "either the chemical potential is negligible $\mu_{i}\ll T$ or the number of particles is conserved" (arXiv:1801.08023) [src: Sect. II.1.5, text after Eq. 19]; it gives $z_{0}^{\rm stand}=S^{1/3}(T\gg m_{e})=\left(\frac{11}{4}\right)^{1/3}\simeq 1.40102\,.$ [src: Sect. II.2, Eq. 31], while Saikawa & Shirai use $z_{\rm fin}=1.39779$ in their finite-temperature QED treatment (arXiv:1803.01038) [src: Sect. 3.1, inline].
- $g_{\star s}(T)\equiv\frac{45}{2\pi^{2}}\frac{s(T)}{T^{3}}$ (arXiv:1609.04979) [src: Eq. 27a]; with Standard-Model interactions $g_{*\rho}$ and $g_{*s}$ "do not reach the commonly used value" 106.75 even far above the electroweak crossover (arXiv:1803.01038) [src: Sect. 3.4, paragraph beginning "Intriguingly"].
- The standard relic equation $\frac{dn_{\chi}}{dt}+3Hn_{\chi}=\langle\sigma v\rangle\left(n_{\chi,{\rm eq}}^{2}-n_{\chi}^{2}\right)\,,$ rests on kinetic equilibrium during chemical freeze-out (arXiv:1706.07433) [src: Sect. II.1, Eq. 12; ansatz Eq. 11]; when kinetic decoupling is early the standard result "can differ by up to an order of magnitude" for the Scalar Singlet [src: Sect. V].
- Weak rates obey Born detailed balance $\overline{\Gamma}_{p\to n}={\rm e}^{-\Delta/T}\overline{\Gamma}_{n\to p}\,.$ when $T_\nu=T$, and every correction must keep it (arXiv:1801.08023) [src: Sect. III.2, Eqs. 85–86]; the normalisation is taken from the neutron lifetime, $K=1/(\tau_{n}\lambda_{0}m_{e}^{5})$ [src: Sect. III.3, Eq. 90].
- PRIMAT, with all weak-rate corrections and incomplete decoupling, claims $Y_{\rm P}=0.24709\pm 0.00017$ "when including the uncertainty on the neutron lifetime" (arXiv:1801.08023) [src: abstract].
- "Freeze-out temperature" has three values in one paper: 0.8 MeV by rate equality, about 0.77 MeV by the Eq. 95 criterion, about 0.28 MeV at the onset of pure beta decay (arXiv:1801.08023) [src: Sect. I.3; Sect. III.4].
- With the same LUNA D(p,γ)³He rate, PRIMAT gives D/H $=(2.439\pm 0.037)\times 10^{-5}$ and PArthENoPE analyses $(2.52\pm 0.07)\times 10^{-5}$; Pitrou et al. trace the difference to the D(d,n) and D(d,p) fits (arXiv:2104.11148) [src: main text, first and second paragraphs, inline].
- Peebles equation: $\dot{x}_{e}=-C\left(n_{\rm H}x_{e}^{2}\alpha_{\rm B}-4x_{1s}\beta_{\rm B}\textrm{e}^{-E_{21}/T_{\rm r}}\right),$ with $C$ the probability to reach 1s before photoionisation (arXiv:1011.3758) [src: Sect. II.1, Eqs. 10–11]; escape via Lyα redshifting (Sobolev, Eq. 5) and 2s two-photon decay, $\Lambda_{2s,1s}\approx 8.22$ s⁻¹ [src: Sect. II.1, inline, text after Eq. 5].
- At $z\gtrsim 1000$ recombination is limited by the $n=2$ bottleneck; at $z\lesssim 700$ it is "highly sensitive to the exact value of the effective recombination coefficient" and needs a multilevel atom (arXiv:1011.3758) [src: Sect. II.2].
- 2s–1s Raman scattering delays recombination by "DN_e/N_e~0.9% at z~920" (arXiv:1010.3631) [src: abstract]; HyRec-2 runs in under a millisecond with "no noticeable bias" up to ℓ = 5000 for a cosmic-variance-limited experiment (arXiv:2007.14114) [src: abstract].
- He I recombination is "a highly non-equilibrium process", with four decay channels including H I photoionisation by 584 Å photons and the 591 Å intercombination line (arXiv:1011.3758) [src: Sects. VI.2–VI.3].
- In the dark ages $T_{\rm g}\approx T_{\rm r}$ "up to $z\approx 300$", then $T_{\rm g}\approx 0.02(1+z)^{2}$ K below $z\lesssim 100$; the same review gives $z\approx 500$ in another section (arXiv:1211.3319) [src: Sect. 4; Sect. 6.5, inline].
- A perturbative $m_e(z)$ can resolve the $H_0$ tension with Planck and ACT, but such modifications "cannot fully resolve the Hubble tension" once DESI DR2 BAO is added (arXiv:2606.06495) [src: abstract].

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
- Moving a collision term between a Boltzmann equation with $E$ on the left (arXiv:1706.07433, Eq. 1) and one without (arXiv:1801.08023, Eq. 8).
- Correcting forward and reverse weak rates by different relative amounts, which breaks detailed balance (arXiv:1801.08023, Eq. 86).
- Treating the step in $g_\star$ at a QCD critical temperature of Husdal's "simple model" (arXiv:1609.04979, Sect. 8) as the Standard-Model result; Saikawa & Shirai treat a continuous crossover (arXiv:1803.01038, abstract).
- Copying Galli & Palla's $T_{\rm r}\propto(1+z)^{-1}$, $T_{\rm g}\propto(1+z)^{-2}$ (arXiv:1211.3319) [src: Sect. 6.5, inline] as printed, against $T_{\rm g}\approx 0.02(1+z)^{2}$ K in their Sect. 4 [src: Sect. 4, inline, text after Eq. 19].
- Mixing photoionisation at $T_{\rm M}$ (arXiv:astro-ph/9909275, Sect. 3) and at $T_{\rm r}$ (arXiv:1011.3758, Eq. 2) between codes without saying which.
- Calling the D/H–CMB comparison settled without naming the code and dd rates (arXiv:2104.11148; arXiv:2011.11537).

## Related skills
<!-- key: related-skills -->

- `thcosmo-neutrinos-light-relics`: neutrino decoupling, $N_{\rm eff}^{\rm SM}$ and its QED corrections, $\Delta N_{\rm eff}$ and lepton asymmetries; here only the entropy bookkeeping that sets $T_\nu/T$.
- `thcosmo-dark-matter-models`: freeze-out, freeze-in and non-standard histories as dark-matter production mechanisms; here the Boltzmann equation as a method and its kinetic-equilibrium assumption.
- `thcosmo-cosmological-perturbations`: FLRW background, Friedmann equations and the Einstein–Boltzmann hierarchy; `thcosmo-dark-energy`: early dark energy.
- `thcosmo-cmb-physics` (not built): spectral distortions and thermalisation, Thomson visibility in the anisotropies; `thcosmo-cosmic-dawn-igm` (not built): 21 cm spin temperature and the IGM after the dark ages; `thcosmo-tensions-model-building` (not built): modified recombination as a response to the $H_0$ tension.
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
| L4 | the cited paper itself | what L1 to L3 quote; required before an equation or a number goes into a manuscript, a proposal or a referee report, and when two statements of the skills disagree |

Sizes, in thousands of tokens: L1 4k; approximations 4k; formalism 13k; models 4k; open 3k; results 3k.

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
read instead: `arXiv:<id>, <abstract or section>`.
<!-- thcosmoskill:block:end -->
