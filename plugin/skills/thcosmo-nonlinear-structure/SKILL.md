---
name: thcosmo-nonlinear-structure
description: Use when deriving, checking or reviewing non-linear structure theory — spherical or ellipsoidal collapse, delta_c, Delta_vir, excursion sets, Press-Schechter, Sheth-Tormen, mass-function universality, peak-background split, halo bias, NFW, Einasto, concentration, splashback, halo model, one-halo and two-halo terms, HMcode, halofit, Vlasov-Poisson, N-body softening and convergence, artificial fragmentation, Schrödinger-Poisson, fuzzy dark matter solitons, core-halo relation, baryonic feedback on P(k), baryonification.
---

# Non-linear structure — expert reference

Snapshot 2026-12-08. Every equation and number names its paper and
the place it was read; no equation or number is derived by an agent.
Conventions: Asgari et al. use $\hat{\theta}_{\rm u}(\mathbb{k})=\int{\theta_{\rm u}(\mathbb{x})}e^{-{\rm i}\mathbf{\mathbb{k}}\cdot\mathbf{\mathbb{x}}}\,\mathrm{d}^{3}{\mathbb{x}}\ ,$ (arXiv:2303.08752) [src: Sect. 2.1, Eq. 2], $\Delta^{2}_{\rm uv}(k)=4\uppi\left(\frac{k}{2\uppi}\right)^{3}P_{\rm uv}(k)\ ,$ [src: Eq. 9], $\nu(M)=\delta_{\mathrm{c}}/\sigma(M)\ ,$ [src: Sect. 3.1, Eq. 39] and $\delta_{\mathrm{c}}(z)\simeq 1.686/D(z)$ [src: Sect. 3.1, inline, text after Eq. 39], with $\bar\rho$ the comoving mean matter density; Sheth, Mo & Tormen put the redshift in $\delta_{\rm sc}(z)$ (arXiv:astro-ph/9907024, Sect. 2.1); Vlasov–Poisson is written in cosmic time with $G$ explicit, $c=1$ being set only "in this section" (arXiv:2112.05165, Sect. 2.1, footnote 2; Sect. 2.3); see `references/formalism.md`, Conventions. Re-read the cited paper before
an equation or a number enters a manuscript.

## File map
<!-- key: file-map -->

| Question | Load |
|---|---|
| Conventions; spherical-collapse equation, $\delta_{\rm c}$ and $\Delta_{\rm v}$; ellipsoidal collapse and moving barrier; excursion-set and Sheth–Tormen mass functions; peak-background-split and ellipsoidal bias, non-separable halo bias; NFW and Einasto profiles, concentration, halo boundaries; halo-model one- and two-halo terms and their consistency conditions; Vlasov–Poisson and N-body discreteness; Schrödinger–Poisson and its fluid form; halo-model and baryon-fraction treatments of feedback | `references/formalism.md` |
| Cards: constant- and moving-barrier mass functions, calibrated non-universal mass functions, NFW, Einasto and outer profiles, concentration models, standard halo model, HMcode, halofit, beyond-linear-bias halo models (CHEFT), FDM soliton and core–halo relation, HMcode baryon model, baryonification, baryon-fraction fits | `references/models.md` |
| Values of collapse thresholds; mass-function universality tests; peak-background-split accuracy and assembly bias; profile and concentration results; halo-model and fitting-function accuracy; N-body box, mass and softening convergence; wave dark-matter scales; size of baryonic suppression in simulations; history of key results | `references/results.md` |
| Validity of spherical and ellipsoidal collapse, Markovian walks, peak-background split, linear halo bias, all-mass-in-haloes, N-body discretisation, Newtonian gravity, Madelung fluid, core–halo power law, baryonic corrections; convention traps; referee checklist | `references/approximations.md` |
| Strength of baryonic feedback and $S_8$; mass-function universality; transition region of the halo model; whether N-body converges to Vlasov–Poisson; origin of NFW; FDM core–halo relation and mass bounds; stale claims | `references/open-questions.md` |
| Bibliography with versions read; subtopics and where they come from | `references/sources.tsv`, `references/subtopics.tsv` |
| How the excursion-set first-crossing distribution is derived, how moving barriers, correlated steps and excursion-set peaks change it; how peak-background-split bias follows from a mass function and how accurate it is | `deep/excursion-sets-and-peak-background-split.md` |
| How the halo model is built and normalised with a finite mass range; the large-scale one-halo term, compensated profiles, exclusion, beyond-linear bias; what HMcode and its successors do to the transition region | `deep/halo-model-construction-and-consistency.md` |

## What an expert holds in mind
<!-- key: what-an-expert-holds-in-mind -->

- Spherical collapse: $\ddot{\delta}+2H\dot{\delta}-\frac{4}{3}\frac{\dot{\delta}^{2}}{1+\delta}=\frac{3}{2}\Omega_{\mathrm{m}}(a)H^{2}\delta(1+\delta)\ ,$ for a perturbation assumed to stay uniform (arXiv:2303.08752) [src: Sect. 6.2, Eq. 58]; $\delta_{\mathrm{c}}\simeq 1.686$ in Einstein–de Sitter and $\simeq 1.676$ for $\Omega_{\mathrm{m}}=0.3$ ΛCDM, "lower by $\sim 0.5\%$ (Nakamura & Suto, 1997, e.g.,)"; $\Delta_{\mathrm{v}}\simeq 178$ in Einstein–de Sitter and "$\simeq 330$ or $\simeq 310$" for $\Omega_{\mathrm{m}}=0.3$ depending on dark energy in the virial theorem [src: Sect. 6.2, inline].
- That small $\delta_{\rm c}$ shift "results in a $\sim 4$ per cent increase in the abundance of rare ($\nu=4$ ...) haloes" "if the mass function of Sheth & Tormen (1999) applies" (arXiv:2303.08752) [src: Sect. 3.2, inline, last paragraph]; the elision stands for "; $M\simeq{2}\times 10^{15}\,h^{-1}\mathrm{M_{\odot}}$; $z=0$".
- Ellipsoidal collapse gives a mass-dependent barrier $\delta_{\rm ec}(\sigma,z)=\delta_{\rm sc}(z)\,\left(1+\beta\left[{\sigma^{2}\over\sigma^{2}_{*}(z)}\right]^{\gamma}\right),$ with $\beta=0.47$, $\gamma=0.615$ (arXiv:astro-ph/9907024) [src: Sect. 2.2, Eq. 4 and text after Eq. 3]; the barrier that yields the GIF mass function, their Eq. 7, with $b=0.5$ and $c=0.6$, "has the same functional form as the barrier shape associated with the ellipsoidal collapse model (equation 4). Except for the factor of a, the two barriers are virtually identical", and the authors "treat the parameter a in equation (6) above as being related to the link-length" [src: Sect. 4.1, text after Eq. 7; paragraph beginning "Consider what happens"].
- Sheth–Tormen: $\nu\,f(\nu)=2A\,\left(1+{1\over\nu^{\prime}{{}^{2q}}}\right)\ \left({\nu^{\prime}{{}^{2}}\over 2\pi}\right)^{1/2}\,\exp\left(-{\nu^{\prime}{{}^{2}}\over 2}\right),$ with $a=0.707$, $q=0.3$, $A\approx 0.322$ (arXiv:astro-ph/9907024) [src: Sect. 4.1, Eq. 6]; HMcode-2020 states "We adopt the mass function of Sheth & Tormen (1999)" and writes it in the form $F(\nu)\,\mathrm{d}\nu$, whose $A$ "is constrained by the condition that $F(\nu)\mathrm{d}\nu$ must integrate to unity": "Standard values are $p=0.3$, $q=0.707$, which gives $A\simeq 0.216$" (arXiv:2009.01858) [src: Sect. 4.4, inline, text before and after Eq. 18].
- The mass function "cannot be represented by a universal fitting function" at the 5 % level (arXiv:0803.2706) [src: abstract]; "when expressed in term of the rescaled variable nu", the mass function for virial haloes is "nearly universal as a function of redshift and cosmology" (arXiv:1507.05627) [src: abstract].
- Peak-background-split bias, an argument the review credits to "(Cole & Kaiser, 1989; Mo & White, 1996; Sheth et al., 2001)", $b(\nu)=1-\frac{1}{\delta_{\mathrm{c}}}\left[1+\frac{\mathrm{d}\ln f(\nu)}{\mathrm{d}\ln\nu}\right]\ .$ (arXiv:2303.08752) [src: Sect. 3.3, Eq. 42 and text before]; for haloes "significantly more massive than the characteristic mass M*" it "is 3-5% smaller than b_xi, which is 5% smaller than b_x" (arXiv:0906.1314) [src: abstract].
- Halo model for matter: $P^{\mathrm{1h}}_{\mathrm{mm}}(k)=\frac{1}{\bar{\rho}^{2}}\int_{0}^{\infty}M^{2}\hat{U}^{2}_{\mathrm{m}}(M,k)n(M)\,\mathrm{d}M\ .$ (arXiv:2303.08752) [src: Sect. 2.3, Eq. 34], plus a two-halo term with $\int_{0}^{\infty}Mb(M)n(M)\,\mathrm{d}M=\bar{\rho}\ .$ required for the correct large-scale limit [src: Eqs. 33, 35]; "As shown by Mead & Verde (2021)" (arXiv:2011.08858), the missing beyond-linear halo bias is "mainly responsible for the poor performance of the standard halo model in the transition region" (arXiv:2303.08752) [src: Sect. 3.4, first paragraph].
- HMcode-2020: "RMS error of 2.5 per cent" for $k < 10\,h\mathrm{Mpc}^{-1}$ and $z<2$, "never exceeds 16 per cent" (arXiv:2009.01858) [src: abstract, inline]; it and halofit "cannot be used to predict any spectra other than that of matter" (arXiv:2303.08752) [src: Sects. 3.7.1–3.7.2, inline].
- Vlasov–Poisson as solved by N-body codes: $\frac{\partial f_{\rm m}}{\partial t}+\frac{{p}_{i}}{ma^{2}}\,\frac{\partial f_{\rm m}}{\partial{x}^{i}}-m\,\frac{\partial\phi}{\partial x^{i}}\,\frac{\partial f_{\rm m}}{\partial p_{i}}=0$ with $\nabla^{2}\phi=4\pi Ga^{2}(\rho-\overline{\rho})$ (arXiv:2112.05165) [src: Sect. 2.3, Eqs. 16a–16b]; "there is no formal proof of the convergence" of N-body to this system [src: Sect. 8.6, second paragraph].
- Softening: Power et al. "empirically showed that convergence to within $\sim 10\%$ can be achieved on scales larger than a region enclosing a number of particles whose two-body relaxation time was larger than the Hubble time", and proposed $\epsilon_{\rm opt}/r_{200}=4(N_{200})^{-1/2}$; Zhang et al. (2019a) "advocated for a factor of 2 smaller softening", "based on the convergence of density and circular velocity profiles of $\sim 10^{12}h^{-1}{\rm M_{\odot}}$ halos in cosmological boxes" (arXiv:2112.05165) [src: Sect. 8.2, inline, paragraph beginning "Power et al. (2003)"]. In WDM, spurious fragments form below a mass scaling as $m_p^{1/3}k_{peak}^{-2}$ (arXiv:astro-ph/0702575) [src: abstract, inline].
- Wave dark matter: $i\,\partial_{t}\psi=-{\nabla^{2}\over 2m}\psi+m\Phi\psi\,.$ with $\nabla^{2}\Phi=4\pi G\rho\quad,\quad\rho=m|\psi|^{2}\,.$ (arXiv:2101.11735) [src: Sect. 4, Eqs. 12–13]; "while the wave nature of dark matter leads to a suppression of small scale power in the linear regime (Section 4.1), it leads to the opposite effect in the nonlinear regime, by virtue of interference" [src: Sect. 4.4, last paragraph].
- FDM cores: $M_{c}\propto a^{-1/2}M_{h}^{1/3}.$ (arXiv:1407.7762) [src: Eq. 4], "well-tested only over a limited range of halo mass: $\sim 10^{9}-10^{11}{\,\rm M_{\odot}}$" (arXiv:2101.11735) [src: Sect. 4.5, footnote 22]; with "a sizeable dispersion ... that increases with halo mass" (arXiv:2110.11882) [src: abstract], the elision standing for "in the core-halo mass relation".
- Baryons: in OWLS with AGN, power falls "from 1% at k~0.3 h/Mpc to 10% at k~1 h/Mpc and to 30% at k~10 h/Mpc" at z=0 (arXiv:1104.1174) [src: abstract]; an empirical model predicts "the effect of galaxy formation on the matter power spectrum at z=0 to within 1% for k<1 h/Mpc, given only the mean baryon fraction in galaxy groups" (arXiv:1906.00968) [src: abstract].
- Siegel et al.'s joint eROSITA and kSZ baryonification model gives "$10 \pm 2\%$ at $k=1~h~\mathrm{Mpc}^{-1}$", a suppression "stronger than predicted by the fiducial models of recent hydrodynamical simulation suites, including FLAMINGO and BAHAMAS", while "The HSC-XXL gas mass fractions, which the fiducial simulations were calibrated to reproduce, prefer more moderate power suppression": "$5 \pm 4\%$ at $k=1~h~\mathrm{Mpc}^{-1}$" (arXiv:2512.02954) [src: abstract, inline]; other kSZ analyses: `references/open-questions.md`.

## Checks a referee makes
<!-- key: checks-a-referee-makes -->

- One halo definition across mass function, bias and concentration; the cosmology dependence of $\delta_{\rm c}$ and $\Delta_{\rm v}$ handled.
- Halo-model consistency conditions (mass and bias normalisation) and the large-scale one-halo term treated; two-halo bias (linear, beyond-linear, exclusion) stated.
- Fitting functions quoted with their validated $k$, $z$ and cosmology range.
- N-body: box, particle mass, softening against the inter-particle separation, start redshift and particle load; convergence shown; WDM or FDM artefacts addressed.
- Baryonic model named, with calibration set and range; strong-feedback scenarios in the prior. Details: `references/approximations.md`, last section.

## Errors that recur
<!-- key: errors-that-recur -->

- Copying Sheth–Tormen's $A$ between the $\nu f(\nu)$ form ($A\approx 0.322$, arXiv:astro-ph/9907024, Sect. 4.1) and the $F(\nu)\,\mathrm{d}\nu$ form ($A\simeq 0.216$, arXiv:2009.01858, Sect. 4.4), or swapping the letters $p$, $q$, $a$ between papers (arXiv:2303.08752, Eq. 41).
- Using $\delta_{\rm c}=1.686$ for every cosmology, or $\Delta=200$ with a mass function calibrated on virial or $200\rho_c$ haloes (arXiv:2303.08752, Sects. 3.2 and 6.2).
- Applying the peak-background split to massive haloes at percent precision (arXiv:0906.1314).
- Putting the non-linear matter spectrum into the two-halo term, which "can be extremely wrong at small scales" (arXiv:2303.08752, Sect. 3.4).
- Using HMcode or halofit for galaxy, gas or cross spectra (arXiv:2303.08752, Sect. 3.7).
- Treating very small softening as always better: artificial fragmentation in WDM and errors in two-fluid runs (arXiv:2112.05165, Sects. 8.2 and 8.6; arXiv:astro-ph/0702575).
- Inferring an FDM particle mass from a single power-law core–halo relation without its dispersion (arXiv:2110.11882; arXiv:2603.07175).
- Saying baryons raise small-scale power through cooling at weak-lensing scales; cooling dominates "only for k ≳ 70 h Mpc⁻¹" (arXiv:1104.1174, abstract).
- Copying the Euler equation of Hui et al. 2017 (arXiv:1610.08297), which per arXiv:2101.11735, footnote 11, lacks a factor $\rho^{-1}$ before the stress divergence.

## Related skills
<!-- key: related-skills -->

- `thcosmo-lss-perturbation-theory`: standard and Lagrangian perturbation theory, EFTofLSS, the perturbative bias expansion and shell crossing as a perturbative limit; here the halo model, collapse and halo bias from the peak-background split.
- `thcosmo-dark-matter-models`: wave, warm and self-interacting dark-matter candidates and their linear transfer functions (including the FDM half-power scale of Hu et al. 2000); here their non-linear dynamics (Schrödinger–Poisson, solitons, fragmentation in simulations).
- `thcosmo-modified-gravity`: screening and modified-gravity N-body; here only spherical collapse with screening as an input to the halo model. `thcosmo-relativistic-cosmology`: relativistic N-body and gauge issues beyond the Newtonian limit. `thcosmo-dark-energy`: dark-energy models whose collapse is computed here.
- `thcosmo-cosmic-dawn-igm`: the relative velocity of baryons and dark matter and its suppression of the first haloes (`formalism.md`).
- cosmoskill `cosmo-simulations-mocks` (simulation suites, emulators, code comparisons), `cosmo-galaxy-halo-connection` (HOD, SHAM, measured halo bias and concentration), `cosmo-clusters` (mass function in data, splashback), `cosmo-weak-lensing` and `cosmo-cmb-lss-cross-correlations` (measured baryonic suppression, kSZ), `cosmo-neutrinos-dark-matter` (FDM and WDM limits), `cosmo-tensions-anomalies` (size of the $S_8$ tension).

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

Sizes, in thousands of tokens: L1 7k; approximations 6k; formalism 15k; models 9k; open 4k; results 6k; deep/excursion-sets-and-peak-background-split 12k; deep/halo-model-construction-and-consistency 11k.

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
`python3 "${CLAUDE_SKILL_DIR}"/../*theoretical-cosmology/scripts/layers.py thcosmo-nonlinear-structure`
and read what it prints before answering. A note applies when its subject is
the question's; you need not open the section it is attached to. An
override replaces its base section for this researcher: use it, and quote
the base value beside it, both labelled. A suppressed section is left out
and named as suppressed; use it only when the question asks for that
section's own content, and then say that the layer hides it. Say which
statements come from a local layer.

End the answer with one line, `<file>` being `skill` for this file or the
name of the reference file without extension:
`[thcosmoskill L<level> · <base, personal, project, or several joined by +> · thcosmo-nonlinear-structure/<file>#<key>]`
The key is the comment under the heading of the section used; leave `#<key>`
out if you did not read that heading. At L4, put the paper and the place
read instead: `arXiv:<id>, <abstract or section>`. For an answer from
memory, write `[thcosmoskill — not cited by the skills; memory, not read]`.
<!-- thcosmoskill:block:end -->
