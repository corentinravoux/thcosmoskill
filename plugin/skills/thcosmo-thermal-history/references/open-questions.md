# Open questions on the thermal history

Scope: live debates, unresolved calculations, what the next data or calculation will decide, and stale claims in thermodynamics, BBN theory, recombination and the dark ages.

Snapshot: 2026-12-03

## Deuterium: the same rate, two predictions
<!-- key: deuterium-the-same-rate-two-predictions -->

- **Claim.** With the LUNA D(p,γ)³He rate, PArthENoPE-based analyses give D/H $=(2.52\pm 0.07)\times 10^{-5}$ (their Ref. 1) and, with a re-evaluated LUNA-based rate, $(2.54\pm 0.07)\times 10^{-5}$ (their Ref. 3, Pisanti et al.), while PRIMAT gives $(2.439\pm 0.037)\times 10^{-5}$; "the first two series of works [4, 3] argue that BBN is in agreement with CMB, whereas Ref. [5]", the authors' own analysis, "concludes that there is a tension, which can equivalently be considered as a $1.8\sigma$ tension on $\Omega_{{\rm b}}h^{2}$" (Pitrou et al. 2021, arXiv:2104.11148) [src: main text, fifth paragraph, inline].
- **Source of the difference, as Pitrou et al. state it, citing Pisanti et al. (their Ref. 3).** "Because discrepancies exist between calculations that use the same rate for D(p,γ)³He, it follows that the source of these discrepancies is the D(d,n)3He and D(d,p)3H rates": PRIMAT uses "theoretical, ab initio energy dependences, re-normalized to a selection of experimental data", and "the updated PArthENoPE code instead uses a polynomial expansion of the S-factor and excludes fewer datasets in fitting its coefficients"; "Both choices and methods are reasonable and well motivated" (arXiv:2104.11148) [src: main text, seventh paragraph].
- **The other side.** Pisanti et al. 2021 present "a new critical study" of D(d,p)³H and D(d,n)³He, with emphasis on "the statistical method of analysis of experimental data", and find that after LUNA deuterium "points to a value of the baryon density in excellent agreement with the Planck result", while adding helium "leads to two possible scenarios with different predictions for Omegab h2 and Neff" (arXiv:2011.11537) [src: abstract].
- **What decides it.** Pitrou et al.: "the disagreement between the adopted nuclear rates can only be reduced with new and accurate nuclear data, for which the effect of these fitting choices will be effectively irrelevant" (arXiv:2104.11148) [src: main text, seventh paragraph]. Burns's 2026 sensitivity atlas, built with two rate compilations, examines "the deuterium tension" as an illustrative application (arXiv:2603.22414) [src: abstract]. Measurements of the rates and of D/H are in cosmoskill `cosmo-bbn`.

## Lithium: nuclear physics inside the standard model
<!-- key: lithium-nuclear-physics-inside-the-standard -->

- **State.** The primordial $^7$Li abundance predicted by standard BBN "exceeds the value inferred from old metal-poor stars by a factor of approximately three to four" (Taioli et al. 2026, arXiv:2601.12438) [src: abstract].
- **Recent calculations within the Standard Model.** With first-principles weak rates, electron capture, proton capture and β⁺ decay "provide only percent-level corrections to the dominant 7Be(n,p)7Li channel and cannot resolve the cosmological lithium problem"; the authors call for "a first-principles reassessment of the full BBN nuclear network before invoking physics beyond the Standard Model" (arXiv:2601.12438) [src: abstract]. Non-Maxwellian reaction products "are unable to significantly change the standard picture of BBN in general, and provide a pathway toward a solution of the cosmological lithium problem in particular" (Voronchev 2025, arXiv:2511.15158) [src: abstract].
- `[der]` Neither paper finds a nuclear-physics resolution; the observational side (stellar depletion, Spite plateau) is in cosmoskill `cosmo-bbn`.

## Precision of the freeze-out method
<!-- key: precision-of-the-freeze-out-method -->

- **Claim.** The standard momentum-averaged treatment fails where kinetic decoupling is early: for the Scalar Singlet the standard relic abundance "can differ by up to an order of magnitude from the correct treatment" (Binder et al. 2017, arXiv:1706.07433) [src: Sect. V], and in the resonant Higgs-portal regime, "the standard treatment significantly underestimates the relic abundance below the resonance" (Arcadi et al. 2026, arXiv:2611.28230) [src: abstract].
- **Consequence stated.** For Higgs-portal models, "the full momentum-dependent results systematically strengthen the direct detection constraints" (arXiv:2611.28230) [src: abstract].
- **Open.** `[der]` Which models need the full phase-space equation is model by model; the model cards are in `thcosmo-dark-matter-models`.

## Can modified recombination solve the Hubble tension?
<!-- key: can-modified-recombination-solve-the-hubble -->

- **For.** Sekiguchi & Takahashi 2020: the $H_0$ tension "can be resolved by making recombination earlier, keeping the fit to cosmic microwave background (CMB) data almost intact", time-varying $m_e$ in $Ω_kΛ$CDM giving $H_0=72.3_{-2.8} ^{+2.7}$ km/s/Mpc from CMB, BAO and SNe Ia (arXiv:2007.03381) [src: abstract, inline]. Hart & Chluba 2019: "a single-parameter extension allowing for a slightly increased value of $m_{\rm e}$ ($\simeq 3.5σ$ above $m_{\rm e,0}$) could play a role in the Hubble tension" (arXiv:1912.03986) [src: abstract, inline]. One mechanism for $H_0$ and the neutrino mass: with varying $m_e$ and curvature, Planck-based CMB data, DESI DR2, DES-Dovekie supernovae and the H0DN prior give $\sum m_\nu=0.25^{+0.10}_{-0.13}$ eV (Cheng et al. 2026, arXiv:2612.25042) [src: abstract], but the evidence favours that model over flat ΛCDM with free neutrino mass only with the prior, Δ ln Z = 6.99 against −5.41 without it [src: Sect. 4; Tables 6 and 7 (PDF v1)]; adding SH0ES moves the effective neutrino mass above the normal-ordering bound when $m_e$ varies, while it "remains negative" in early dark energy (Giarè et al. 2026, arXiv:2612.25025) [src: abstract; Sect. IV (PDF v1)].
- **Against, with DESI DR2.** Lee & Zhou 2026: "using Planck and ACT data including lensing", a perturbative $m_e(z)$ "fully resolves" the tension, but with DESI DR2 BAO "perturbative modifications to $m_e(z)$ cannot fully resolve the Hubble tension", because raising $H_0$ this way "generically lowers $Ω_m$" (arXiv:2606.06495) [src: abstract]. Lynch, Knox & Chluba 2024 find 95 % upper limits on $H_0$ of 80.1 (CMB) and 70.7 (CMB+BAO) km/s/Mpc with free-form ionisation histories, "assuming no other changes are made to the standard cosmological model" (arXiv:2404.05715) [src: abstract]. Reeves et al. 2026 hold that the preference for modified recombination with DESI "reflects the discrepancy between the CMB and BAO, rather than independent evidence for departures from standard recombination physics": it "largely disappears" once dark energy may evolve (arXiv:2611.32857) [src: abstract; Sect. 4 (PDF v1)].
- **Variants.** A mirror-sector scaling symmetry with correlated α and $m_e$ changes "admits fits at $H_0\simeq$72–75" km/s/Mpc "after refitting the cosmological parameters", but "a complete model that realizes it is still missing" (Cooray & Melchiorri 2026, arXiv:2611.38373) [src: abstract, inline]; a "non-Hubble redshift" correction to Lyα escape prefers "slightly higher values of $H_0$" (Krasnov & Nedelko 2026, arXiv:2610.21992) [src: abstract, inline].
- **Next data.** Rayleigh scattering of the CMB "must be modelled in the analyses of future CMB data" and, for PICO, improves the constraints on some parameters "by $\simeq31\%$ for some modified scenarios in the recombination history" (**forecast**, Adak et al. 2026, arXiv:2611.17209) [src: abstract, inline]; Lynch et al. expect SPT-3G to reduce the reconstruction uncertainties "by about a factor of two" (**forecast**, arXiv:2404.05715) [src: abstract, inline]. The status of these models against the tension is held by `thcosmo-tensions-model-building`.

## Unresolved points in the recombination physics read here
<!-- key: unresolved-points-in-the-recombination-physics -->

- Which temperature enters the photoionisation coefficient of the Peebles equation: $T_{\rm M}$ in RECFAST's paper (arXiv:astro-ph/9909275, Sect. 3), $T_{\rm r}$ in HyRec's Eq. 2 (arXiv:1011.3758). `[der]` No paper read in this run states which is right; a reader needs the later RECFAST and CosmoRec papers. <!-- num: not a value -->
- Galli & Palla note that following the kinetics of HeH⁺ formation "including the effects of non-LTE analysis of the level populations" is a calculation that "has not been done yet" (as of their 2013 review) (arXiv:1211.3319) [src: Sect. 4.1, phase II]; no later calculation was searched for in this run.

## Dark ages
<!-- key: dark-ages -->

- **Early ionisation burst.** Weiner et al. 2026 find "a preference of approximately $\sim 2-2.5σ$" for a redshift-localised contribution to τ, with the preferred era "somewhat discrepant depending on the higher-$\ell$ reprocessing used" (arXiv:2610.12552) [src: abstract, inline]; no reply found in this run. "If such a source is present at $40\lesssim z\lesssim150$, LiteBIRD should be able to detect it" (**forecast**) [src: abstract, inline].
- **Measurement prospects.** For dark-ages 21 cm power spectra, foreground avoidance techniques end up "typically losing an order of magnitude of sensitivity", so "some level of foreground subtraction will be necessary to enable dark ages 21 cm cosmology with experiments of the scale believed to be achievable in the near term" (Pober & Smith 2025, arXiv:2507.22993) [src: abstract]. The 21 cm theory is in `thcosmo-cosmic-dawn-igm`.

## Standard-Model thermodynamics
<!-- key: standard-model-thermodynamics -->

- No 2025–2026 revision of the Standard-Model $g_\star(T)$ of Saikawa & Shirai (arXiv:1803.01038) was found in this run's date-sorted search. <!-- num: not a value -->
- Pitrou et al. note that "improvements in the measurements of $g_{A}$ by a factor 3 would make this direct estimation of $\tau_{n}$ competitive" (arXiv:1801.08023) [src: Sect. III.C, footnote 11]; the neutron-lifetime measurements themselves are in cosmoskill `cosmo-bbn`.

## Stale claims and misconceptions
<!-- key: stale-claims-and-misconceptions -->

- "$N_{\rm eff}=3.046$ in the Standard Model" (as written in Cyburt et al. 2015, arXiv:1505.01076, Sect. II.A, footnote 1): the recommended benchmark is now $N_{\rm eff}^{\rm SM} = 3.0440 \pm 0.0002$ (Bennett et al. 2020, arXiv:2012.02726) [src: abstract].
- "$g_\star=106.75$ above the electroweak scale": the interacting Standard-Model values "remain smaller than the commonly used value 106.75 even at temperature much higher than the critical temperature of the electroweak crossover" (Saikawa & Shirai, arXiv:1803.01038) [src: abstract].
- "The three-level atom is enough for the CMB": HyRec calls it "not sufficiently accurate for high-precision cosmology" (arXiv:1011.3758) [src: Sect. II.A, last paragraph]; RECFAST matches the multi-level calculation through a factor $F=1.14$ (arXiv:astro-ph/9909275) [src: Sect. 3, paragraph on $\alpha_{\rm H}$], to which Wong et al. add a helium parameter beside "the existing hydrogen fudge factor" (arXiv:0711.1357) [src: abstract].
- "Weak freeze-out happens at one temperature": the same reference gives several criteria with different values (arXiv:1801.08023, Sect. I.C and Sect. III.D). <!-- num: not a value -->
- "Thermal relic abundance is a solved, percent-level calculation": not when kinetic decoupling is early (arXiv:1706.07433; arXiv:2611.28230) [src: abstracts]. <!-- num: not a value -->
