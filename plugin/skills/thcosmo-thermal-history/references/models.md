# Models of the thermal history

Scope: the standard thermal history and the classes of departures from it that act through the thermodynamics, BBN, recombination or the dark ages: non-standard expansion before BBN, varying constants at recombination, energy injection, modified Lyman-α escape, early ionisation bursts.

Snapshot: 2026-12-03

Snapshot of model statuses: 2026-12-03. Dark-matter production models are in `thcosmo-dark-matter-models`, extra radiation and $N_{\rm eff}$ in `thcosmo-neutrinos-light-relics`, early dark energy in `thcosmo-dark-energy`; measured abundances and CMB values are in cosmoskill (`cosmo-bbn`, `cosmo-cmb`, `cosmo-early-universe-exotica`).

## Standard thermal history
<!-- key: standard-thermal-history -->

### Standard BBN and standard recombination
<!-- key: standard-bbn-and-standard-recombination -->
- **Defining equations:** Einstein gravity on an FLRW background with Standard-Model particle content and $N_{\nu}=3$, radiation-dominated during nucleosynthesis (Cyburt et al. 2015, arXiv:1505.01076) [src: Sect. II.A, first paragraph]; the weak rates, network equations and recombination equations of `formalism.md`.
- **Parameters:** "Now that the number of neutrino families and the baryonic densities have been fixed by laboratory measurements or CMB observations, the model has no free parameter and its predictions are rigid" (Pitrou et al. 2018, arXiv:1801.08023) [src: abstract]; the weak rates "depend on the experimentally measured neutron lifetime" [src: abstract], and the nuclear rates come from evaluations, for many reactions from theory (TALYS) "in the absence of sufficient experimental data" [src: Sect. IV.C, second paragraph].
- **Predictions:** the authors "claim to reach a $10^{-4}$ accuracy on the helium-4 predicted mass fraction of $0.24709\pm 0.00017$ (when including the uncertainty on the neutron lifetime)" (arXiv:1801.08023) [src: abstract]; the Standard-Model benchmark $N_{\rm eff}^{\rm SM} = 3.0440 \pm 0.0002$ (Bennett et al. 2020, arXiv:2012.02726) [src: abstract], whose calculation is in `thcosmo-neutrinos-light-relics`.
- **Consistency:** with the LUNA D(p,γ)³He rate, PRIMAT gives D/H $=(2.439\pm 0.037)\times 10^{-5}$ while PArthENoPE-based analyses give $(2.52\pm 0.07)\times 10^{-5}$ (their Ref. 1) and, with a re-evaluated LUNA-based rate, $(2.54\pm 0.07)\times 10^{-5}$ (their Ref. 3, Pisanti et al.); Pitrou et al. 2021, citing Pisanti et al., attribute the difference to the D(d,n)³He and D(d,p)³H rates (arXiv:2104.11148) [src: main text, fifth paragraph (values) and seventh paragraph (dd rates)]; reply: Pisanti et al. 2021 find that after LUNA "the value of Deuterium is quite precisely fixed, and points to a value of the baryon density in excellent agreement with the Planck result" (arXiv:2011.11537) [src: abstract, inline]. Details in `open-questions.md`.
- **Observational status:** Pitrou et al. 2021 write that "the first two series of works [4, 3] argue that BBN is in agreement with CMB, whereas Ref. [5]", their own analysis, "concludes that there is a tension, which can equivalently be considered as a $1.8\sigma$ tension on $\Omega_{{\rm b}}h^{2}$ between the BBN and CMB-inferred values" (arXiv:2104.11148) [src: main text, fifth paragraph; Ref. 5 called "our analysis" in the second paragraph]; lithium-7: the abundance predicted by standard BBN "exceeds the value inferred from old metal-poor stars by a factor of approximately three to four" (Taioli et al. 2026, arXiv:2601.12438) [src: abstract]. Measured abundances are in cosmoskill `cosmo-bbn`.
- **Status date:** 2026-12-03

## Departures before and during BBN
<!-- key: departures-before-and-during-bbn -->

### Non-standard expansion before BBN and MeV-scale reheating
<!-- key: non-standard-expansion-before-bbn-and-mev-scale -->
- **Defining equations:** "deviations from radiation domination in the early Universe", whose "possible causes and consequences" Allahverdi et al. 2020 review, "taking place either before or after BBN" (arXiv:2006.16182) [src: abstract]; one case is an MeV-scale reheating temperature "induced by long-lived massive particles with masses around the weak scale, decaying only through gravitational interaction" (arXiv:1908.10189) [src: abstract].
- **Parameters:** the reheating temperature $T_{\rm RH}$ and the decay branching of the massive particles (radiative or hadronic) (Hasegawa et al. 2019, arXiv:1908.10189) [src: abstract].
- **Predictions:** neutrino thermalisation after an MeV-scale reheating, which the authors compute with neutrino self-interactions and oscillations taken into account "for the first time" (arXiv:1908.10189) [src: abstract].
- **Consistency:** "from a theoretical point of view, there is a strong motivation" for an MeV-scale reheating temperature "induced by long-lived massive particles with masses around the weak scale, decaying only through gravitational interaction" (arXiv:1908.10189) [src: abstract]; no objection found in this run.
- **Observational status:** from light-element abundances, "conservatively" $T_{\rm RH} \gtrsim 1.8$ MeV for 100 % radiative decay and $T_{\rm RH} \gtrsim$ 4–5 MeV for 100 % hadronic decays, for particle masses from 10 GeV to 100 TeV (arXiv:1908.10189) [src: abstract].
- **Status date:** 2026-12-03

### Heavy relics decaying during or after BBN (pointer)
<!-- key: heavy-relics-decaying-during-or-after-bbn -->
- **Defining equations:** a long-lived relic φ decaying into Standard-Model pairs during or after nucleosynthesis; Bianco et al. 2026 cover "a comprehensive set of two-body decay channels" (arXiv:2605.26824) [src: abstract].
- **Parameters:** the paper gives "exclusion contours on lifetime, mass, and abundance of the relic for each decay channel considered" (arXiv:2605.26824) [src: abstract].
- **Predictions:** not read in this run beyond the abstract's statement that the paper treats "the leading effects" of the decays (arXiv:2605.26824) [src: abstract]; the cascade physics is outside this skill.
- **Consistency:** none found.
- **Observational status:** see the paper and cosmoskill `cosmo-bbn`; this card is a pointer.
- **Status date:** 2026-12-03

## Departures at recombination
<!-- key: departures-at-recombination -->

### Varying electron mass or fine-structure constant at recombination
<!-- key: varying-electron-mass-or-fine-structure -->
- **Defining equations:** the two constants "directly affect the ionization history at redshift $z\simeq 1100$" (Hart & Chluba 2019, arXiv:1912.03986) [src: abstract, inline]; Hart & Chluba 2017 study their variations "around last scattering using the recombination codes CosmoRec and Recfast++" and also use "a phenomenological power-law description", $α_{\rm EM}(z)=α_{\rm EM}(z_0)\,[(1+z)/1100]^p$ with $α_{\rm EM}(z_0)\equivα_{\rm EM,0}$ at $z_0=1100$ (arXiv:1705.03925) [src: abstract, inline].
- **Parameters:** $m_{\rm e}/m_{\rm e,0}$, $α_{\rm EM}/α_{\rm EM,0}$, or a redshift-dependent $m_e(z)$ (Lee & Zhou 2026, arXiv:2606.06495) [src: abstract].
- **Predictions:** "the simpler Recfast++ treatment (based on a three-level atom approach) can be used to accurately represent the full computation of CosmoRec" for these variations (arXiv:1705.03925) [src: abstract, inline]; Sekiguchi & Takahashi 2020 show that the $H_0$ tension "can be resolved by making recombination earlier", with time-varying $m_e$ in $Ω_kΛ$CDM giving $H_0=72.3_{-2.8} ^{+2.7}$ km/s/Mpc from CMB, BAO and SNe Ia "even without incorporating any direct local $H_0$ measurements" (arXiv:2007.03381) [src: abstract, inline].
- **Consistency:** Lee & Zhou 2026 find that with Planck and ACT data including lensing a perturbative $m_e(z)$ "fully resolves the Hubble tension", but once DESI DR2 BAO is added "perturbative modifications to $m_e(z)$ cannot fully resolve the Hubble tension", because "raising $H_0$ by modifying recombination generically lowers $Ω_m$, being inconsistent with late-time cosmological observations" (arXiv:2606.06495) [src: abstract, inline]. Cooray & Melchiorri 2026 find that a scaling symmetry realised with a mirror dark sector and correlated changes of α and $m_e$ "admits fits at $H_0\simeq$72–75" km/s/Mpc "after refitting the cosmological parameters", using Planck, ACT DR6, CMB lensing, DESI DR2 BAO and Pantheon+ with and without SH0ES, and conclude that "the data thus do not exclude the scaling symmetry, but a complete model that realizes it is still missing" (arXiv:2611.38373) [src: abstract, inline].
- **Observational status:** Planck 2015, constant variations: $α_{\rm EM}/α_{\rm EM,0}=0.9993\pm 0.0025$ (CMB only) and $m_{\rm e}/m_{\rm e,0}= 1.0039 \pm 0.0074$ (including BAO) (arXiv:1705.03925) [src: abstract, inline]; Planck 2018 with BAO, $m_{\rm e}=(1.0078\pm0.0067) m_{\rm e,0}$ and $H_0=69.1\pm 1.2$, and with supernovae added $m_{\rm e}=(1.0190\pm0.0055) m_{\rm e,0}$ with $H_0=71.24\pm0.96$ (Hart & Chluba 2019, arXiv:1912.03986) [src: abstract, inline]. A Rayleigh-scattering signal is forecast to improve some of these parameters "by $\simeq31\%$" for PICO in some modified scenarios (**forecast**, Adak et al. 2026, arXiv:2611.17209) [src: abstract, inline]. The model's role in the $H_0$ tension is held by `thcosmo-tensions-model-building` (not built).
- **Status date:** 2026-12-03

### Free-form ionisation histories
<!-- key: free-form-ionisation-histories -->
- **Defining equations:** "a new framework for reconstructing the ionization history during the epoch of recombination" (Lynch, Knox & Chluba 2024, arXiv:2404.05715) [src: abstract].
- **Parameters:** not given in the abstract read.
- **Predictions:** "a wide range of ionization histories that are consistent with current CMB data", and "cosmological parameter constraints are significantly weakened once freedom in recombination is introduced" (arXiv:2404.05715) [src: abstract].
- **Consistency:** BAO "partially break the degeneracy" between cosmological parameters and the recombination model (arXiv:2404.05715) [src: abstract].
- **Observational status:** 95 % upper limits on $H_0$ of 80.1 (70.7) km/s/Mpc for CMB (CMB+BAO), "assuming no other changes are made to the standard cosmological model"; Cepheid-calibrated supernovae drive "a preference for non-standard recombination histories with visibility functions that peak early and exhibit appreciable skewness" (arXiv:2404.05715) [src: abstract].
- **Status date:** 2026-12-03

### Modified Lyman-α escape
<!-- key: modified-lyman-alpha-escape -->
- **Defining equations:** a correction to the Lyα escape rate of the Peebles equation (Eq. 5 of arXiv:1011.3758, in `formalism.md`) from "interactions of Lyman-alpha line photons with moving neutral hydrogen atoms" (Krasnov & Nedelko 2026, arXiv:2610.21992) [src: abstract].
- **Parameters:** not given in the abstract read; the fit concerns "the existence of a non-Hubble redshift effect" [src: abstract].
- **Predictions:** the CMB fit "favors the existence of a non-Hubble redshift effect and prefers slightly higher values of $H_0$ and smaller values of $Ω_m$ and $S_8$" and a smaller $n_s$ (arXiv:2610.21992) [src: abstract].
- **Consistency:** none found in this run.
- `[der]` The standard escape rate that this correction acts on rests on the Sobolev approximation at large optical depth (`approximations.md`).
- **Observational status:** single paper, no independent analysis found.
- **Status date:** 2026-12-03

## Departures in the dark ages
<!-- key: departures-in-the-dark-ages -->

### Energy injection from dark-matter annihilation
<!-- key: energy-injection-from-dark-matter-annihilation -->
- **Defining equations:** an injection of ionising energy at a rate $e_{dm}$, treated "on the spot", which the authors "argue" is "a good approximation to the complicated interaction of the annihilation products with the photon-electron plasma" (Padmanabhan & Finkbeiner 2005, arXiv:astro-ph/0503486) [src: abstract].
- **Parameters:** $f_\mathrm{eff} \langle σv \rangle/m_χ$, with $f_\mathrm{eff}$ tabulated for photons and $e^+e^-$ pairs injected at keV–TeV energies (Slatyer 2015, arXiv:1506.03811) [src: abstract].
- **Predictions:** "Generic models of DM do not change the redshift of recombination, but change the residual ionization after recombination", which broadens last scattering, suppressing temperature and enhancing polarisation fluctuations (arXiv:astro-ph/0503486) [src: abstract].
- **Consistency:** the validity of the $f_\mathrm{eff}$ approach is demonstrated "using principal component analysis" (arXiv:1506.03811) [src: abstract].
- **Observational status:** applying the Planck constraints with these $f_\mathrm{eff}$, "the new limits generically exclude models proposed to explain the observed high-energy rise in the cosmic ray positron fraction" (arXiv:1506.03811) [src: abstract]; current values are in cosmoskill `cosmo-early-universe-exotica`.
- **Status date:** 2026-12-03

### Early ionisation burst in the dark ages
<!-- key: early-ionisation-burst-in-the-dark-ages -->
- **Defining equations:** "a redshift-localized source of reionization $Δτ_{burst}$": small-scale overdensities "can collapse much earlier, at redshifts $z \sim 100$", stars and black holes formed there can reionise the universe early, and "if this epoch is temporary, the free electrons will recombine" (Weiner et al. 2026, arXiv:2610.12552) [src: abstract, inline].
- **Parameters:** $Δτ_{burst}$ and its redshift.
- **Predictions:** adds to τ and "more weakly to low-$\ell$ polarization signals of ionization compared to later sources" (arXiv:2610.12552) [src: abstract].
- **Consistency:** the preferred era "is somewhat discrepant depending on the higher-$\ell$ reprocessing used", "with HiLLiPoP favoring $z\sim 45$, CamSpec $z\sim 100$ and plik $z\sim 165$" (arXiv:2610.12552) [src: abstract, inline].
- **Observational status:** "a preference of approximately $\sim 2-2.5σ$ for a new contribution", $Δτ_{burst} \sim 0.012$ ($0.001 < Δτ_{burst} < 0.022$ at 95 %) with total $τ\sim 0.073$, consistent across PR3 and PR4 reprocessings; "if such a source is present at $40\lesssim z\lesssim150$, LiteBIRD should be able to detect it" (**forecast**) (arXiv:2610.12552) [src: abstract, inline].
- **Status date:** 2026-12-03
