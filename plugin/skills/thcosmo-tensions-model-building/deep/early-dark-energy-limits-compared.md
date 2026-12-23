# Early dark energy limits compared — thcosmo-tensions-model-building dossier

Scope: why published limits on axion-like early dark energy (EDE) differ by a factor of several, which data and which method stand behind each, and which comparisons made inside one paper isolate one effect at a time.
Snapshot: 2026-12-23.
From: `references/subtopics.tsv`, row `early-energy` (CosmoVerse arXiv:2504.01669, Sects. 4.1.1, 4.1.2, 4.3.2; H0 World Cup arXiv:2607.13283, Sects. II.A–II.D).
Audit question: (3) Why do published limits on axion-like early dark energy differ by a factor of several: Planck multipole cut, CMB likelihood, DESI and supernovae, full-shape data, prior volume against profile likelihood, exponent n; which comparison isolates each effect? <!-- num: not a value -->

The potential, the perturbation equations and the variants are in `thcosmo-dark-energy`, `references/formalism.md#early-dark-energy` and `references/models.md#axion-like-early-dark-energy`. The status of the model is in `results.md#responses-to-the-hubble-tension-preferences-and`, the uniform comparison of models in `results.md#uniform-comparisons-of-responses-to-the-hubble`, and the debate on priors in `approximations.md#prior-volume-profiles-and-evidence`. This file compares the limits.

## Conventions
<!-- key: conventions -->

- **Fraction.** $f_{\rm EDE}$ is the EDE share of the total energy density at the critical redshift $z_c$, at which the field becomes dynamical (arXiv:2507.23355) [src: Sect. II, inline, Eq. 2 and the text before it]. $\theta_i$ is the initial field value in units of the decay constant $f$, and $n$ is the exponent of the potential. <!-- num: not a value -->
- **One-sided and two-sided.** An upper limit below is at 95% CL and a two-sided error at 68% CL, unless the row says otherwise. Hill et al. 2020 use equal-tail intervals in the main text and credible intervals in their Appendix E; Ivanov et al. 2020 use credible intervals in the main text, and note that the two "can notably differ if the distribution is skewed" (arXiv:2006.11235) [src: Sect. IV, paragraph before Sect. IV.A].
- **Residual tension.** Four metrics are in use, each defined differently. "Gaussian": difference of means over the summed errors. $Q_{\rm DMAP}$: square root of the rise in the best-fit $\chi^2$ when SH0ES is added. $Q_{\rm MPCL}$ (arXiv:2507.23355) [src: Sect. II] and $\Delta_{\rm shift}$ (arXiv:2607.13283) [src: Sect. III.A.3]: Bayesian measures that do not assume Gaussian posteriors. Each number below carries its metric. <!-- num: not a value -->
- **Data labels.** Plik and CamSpec: two likelihoods of Planck 2018. NPIPE: the CamSpec method applied to the later PR4 maps (arXiv:2311.00524) [src: main text, paragraph after Fig. 1 (PDF v1)]. "Cut Planck": temperature at multipoles below 1000, TE and EE below 600 (arXiv:2507.23355) [src: Sect. III]. P-ACT: cut Planck with ACT DR6 (arXiv:2503.14454) [src: Sect. 2.5, Table 1]. CMB-SPA: SPT-3G D1, ACT DR6 and cut Planck, with lensing (arXiv:2507.23355) [src: Table I]. L: CMB lensing; B: BAO; S: supernovae.
- **Neutrinos.** One massive state of 0.06 eV is the usual choice (arXiv:2208.05930) [src: Sect. II.B]; the fits with the ACT emulator take three degenerate states with the same sum (arXiv:2505.08051) [src: Sect. II, footnote on the emulator]; the World Cup frees the sum (arXiv:2607.13283) [src: Sect. IV.B].

## The derivation
<!-- key: the-derivation -->

What makes a limit strong or weak, as the papers explain it. The sizes are in the next section.

#### Step 1 — the volume near ΛCDM

- When $f_{\rm EDE}$ tends to zero, "a change in the other EDE parameters has no measurable impact on the EDE predictions", so every value of $z_c$ and $\theta_i$ gives a similar likelihood and the posterior is larger there (Smith et al. 2020, arXiv:2009.10740) [src: Sect. III]. They add that this "arises in any parameterization of the EDE model" [src: Sect. III]. <!-- num: not a value -->
- Two further prior effects are named by the ACT collaboration. If $z_c$ is allowed to be high enough, large fractions are permitted because the field is irrelevant by recombination, a point they take from La Posta et al. And a lower bound at zero lets the fit raise $H_0$ or leave it unchanged, "not decrease it" (Calabrese et al. 2025, arXiv:2503.14454) [src: Sect. 5.1]. <!-- num: not a value -->
- Uniform priors on the phenomenological parameters are strongly non-uniform priors on the mass and the decay constant, and the converse holds too (Hill et al. 2020, arXiv:2003.07355) [src: Sect. VII, Figs. 13 and 14]. <!-- num: not a value -->
- Poulin et al. 2025, who use a profile, do not dismiss the Bayesian penalty: they call it "a perfectly valid concern (the region of parameter space that can address the tension is small)", to be understood as "an important caveat to the Bayesian constraints" (arXiv:2505.08051) [src: Sect. VI]. <!-- num: not a value -->

#### Step 2 — what the CMB damping tail does

- ACT data prefer more power at small angular scales than the ΛCDM best fit to NPIPE, a trend that Poulin et al. relate to ACT's larger spectral index; EDE fits show the same enhancement (arXiv:2505.08051) [src: Sect. IV]. The World Cup authors "surmise" that this is why ACT data are more beneficial for EDE-type models than for extra radiation; they say "A dedicated analysis is needed" (arXiv:2607.13283) [src: Sect. IV.E]. <!-- num: not a value -->
- Planck temperature at high multipoles pulls the other way. Efstathiou et al. 2023 report that "one would need to discard the NPIPE temperature spectrum" above multipole 1000 to allow a fraction as large as ACT DR4 favoured (arXiv:2311.00524) [src: main text, inline, discussion of ACT DR4 (PDF v1)].
- `[der]` The cut-Planck combinations discard just that part of the temperature spectrum, so a weaker limit from P-ACT than from full Planck mixes two changes: ACT comes in, and the Planck tail goes out. <!-- num: not a value -->

#### Step 3 — what DESI does

- BAO data do not depend on the EDE parameters: they measure $\Omega_m$ and $H_0r_s$. The EDE cosmology that fits SH0ES predicts a larger $H_0r_s$ and a slightly smaller $\Omega_m$ than the ΛCDM fit to the CMB, "in good agreement with DESI" (arXiv:2505.08051) [src: Sect. V, discussion of Fig. 4]. The horizon shrinks, but the extra dark matter needed to keep the CMB fit requires "a larger increase in $H_0$ than a decrease in $r_s$" [src: same place]. <!-- num: not a value -->
- Khalife et al. 2025 read the resulting shift as "another manifestation of the discrepancy that currently exists between CMB and DESI BAO data in ΛCDM", which "could potentially be explained in several ways" (arXiv:2507.23355) [src: Sect. IV.B]. The preference is therefore not specific to EDE; the other readings are in `deep/cmb-bao-mismatch-and-its-readings.md`. <!-- num: not a value -->
- Supernovae pull back: they prefer a larger $\Omega_m$, and the fraction correlates with $h$, so the product $\Omega_mh^2$ becomes too large for the CMB (Simon et al. 2022, arXiv:2208.05930) [src: Sect. IV.D]. <!-- num: not a value -->

#### Step 4 — what the shape of the galaxy spectrum does

- Ivanov et al. 2020: BAO and growth alone let the dark-matter density rise together with $H_0$; "unlike the EFT-based likelihood, the standard BAO+RSD likelihood does not allow one to break the degeneracy between" $f_{\rm EDE}$ and $\omega_{\rm cdm}$ (arXiv:2006.11235) [src: Appendix D]. <!-- num: not a value -->
- Smith et al. 2020 give another reading: the EFT analysis of BOSS prefers a smaller primordial amplitude than Planck, already in ΛCDM; the positive correlation of the fraction with the amplitude then "tends to decrease the allowed values" of the fraction. They call the mismatch a "potential inconsistency" (arXiv:2009.10740) [src: Sect. I]. <!-- num: not a value -->
- Part of the strength of the 2020 limits came from an inconsistency. The BOSS window functions had not been normalised consistently with the power-spectrum measurements, "which led to a mismatch" in the amplitude [src: Sect. V]; with the correction, "BOSS data do not exclude the EDE resolution to the Hubble tension" (arXiv:2208.05930) [src: Sect. IV.A; Appendix A]. <!-- num: not a value -->

## Variants and what they cost
<!-- key: variants-and-what-they-cost -->

One effect per part. Every comparison is between two fits of the same paper; the last column says what else changed. Fractions first, then $H_0$ in km/s/Mpc.

### Part A — CMB data
<!-- key: part-a-cmb-data -->

| Change | From | To | What else changed | Source and place |
|---|---|---|---|---|
| Plik to NPIPE, Bayesian | < 0.083; h = 0.6842 (+0.0052, −0.011) | < 0.061; h = 0.6811 (+0.0047, −0.0082) | Nothing: low multipoles, conservative Planck 2018 lensing, BOSS DR12 BAO/fσ8, 6dFGS and SDSS DR7 BAO, Pantheon+ are common; n = 3 | arXiv:2311.00524 [src: Table I, inline (PDF v1)] |
| Plik to NPIPE, residual tension with SH0ES $M_b$ | 2.6σ ($Q_{\rm DMAP}$) | 3.7σ ($Q_{\rm DMAP}$) | As above | arXiv:2311.00524 [src: Table III (PDF v1)] |
| NPIPE to P-ACT DR6 | < 0.065; 67.96 (+0.51, −0.93) | < 0.092; 68.68 (+0.62, −1.2) | ACT comes in and Planck is cut and taken from PR3; lensing and Pantheon+ common, no BAO; n = 3 | arXiv:2505.08051 [src: Sect. III, inline] |
| Same, residual tension | 3.5σ ($Q_{\rm DMAP}$) | 2.6σ ($Q_{\rm DMAP}$) | As above; ΛCDM: 6.5σ and 6.2σ | arXiv:2505.08051 [src: Sect. III] |
| Planck to SPT+ACT, lensing included | < 0.077 | < 0.068 | Planck replaced by SPT-3G D1 with ACT DR6; the companions of the Planck-only fit are not spelled out there | arXiv:2507.23355 [src: Sect. IV.A] |
| SPT-3G D1 added to P-ACT | < 0.12 (quoted from the ACT paper) | < 0.091 | No CMB lensing; Sroll2 prior on the optical depth in both | arXiv:2507.23355 [src: Sect. IV.A] |
| ACT DR4 added to full Planck, lensing and full shape | < 0.083; 2.1σ ($Q_{\rm DMAP}$) | < 0.110; 1.5σ ($Q_{\rm DMAP}$) | Full Planck 2018 temperature kept; Pantheon 2018, BAO, corrected BOSS window; n = 3 | arXiv:2208.05930 [src: Sects. IV.A and IV.C; Tables III and V] |
| ACT DR6 removed from the World Cup baseline | < 0.090; ln BF 10.51 | < 0.084; ln BF 10.20 | ACT lensing also removed, truncated Planck range kept, SPT kept; free neutrino mass; confidence level not stated in the caption | arXiv:2607.13283 [src: Tables VI, VIII and XI] |
| Longer Planck range (CamSpec) in the World Cup | 2.6σ ($\Delta_{\rm shift}$ on $H_0$) | 2.6σ | Planck used to 1800 in TT, 1050 in TE, 600 in EE; ACT and SPT cut to match | arXiv:2607.13283 [src: Table X; Sect. V.A] |
| Same, with plik | 2.6σ | 2.3σ | As above, plik in place of CamSpec | arXiv:2607.13283 [src: Table X; Sect. V.A] |

- *DR4 against DR6.* With exponent 3 and no other data, the hint of ACT DR4 "is no longer present in the more-sensitive DR6 dataset", which "also benefits from improved map-making and systematic modeling" (arXiv:2503.14454) [src: Appendix E]. Poulin et al. call the shift "not surprising", because Planck and SPT data were already in significant tension with the DR4 best fit (arXiv:2505.08051) [src: Sect. IV].
- *Temperature against polarisation.* In Planck 2018, TE and EE alone favour a non-zero fraction at 2σ; TT alone does not, with a weak limit near 0.15 at 95% CL; the combination is stronger than either. The polarisation preference depends on the modelling of the TE polarisation efficiency, a result the review takes from its Ref. [195] (Poulin et al. 2023, arXiv:2302.09032) [src: Sect. V.E].
- *Mild tension inside the CMB.* Full Planck gives < 0.091, and the combination of full Planck with ACT DR4 and SPT-3G gives the weaker < 0.128, because Planck and Planck-cut-at-650 with ACT and SPT "appear to be in mild tension" (arXiv:2302.09032) [src: Sect. VI.C].

### Part B — prior volume against profile
<!-- key: part-b-prior-volume-against-profile -->

| Data | Bayesian | Profile likelihood | Source and place |
|---|---|---|---|
| Plik, BOSS/6dF/MGS BAO, fσ8, Pantheon+, lensing | < 0.083; h = 0.6842 (+0.0052, −0.011) | 0.064 ± 0.036 (< 0.135 at 95%); h = 0.6944 ± 0.0119 | arXiv:2311.00524 [src: Table II, inline (PDF v1)] |
| NPIPE, same companions | < 0.061; h = 0.6811 (+0.0047, −0.0082) | 0.035 ± 0.025 (< 0.094 at 95%); h = 0.6837 ± 0.0075 | arXiv:2311.00524 [src: Table II, inline (PDF v1)] |
| P-ACT DR6, lensing, DESI DR2, Pantheon+ | < 0.109; 69.71 (+0.64, −1.3) | 0.090 (+0.030, −0.033); 71.96 (+1.08, −0.99) | arXiv:2505.08051 [src: Sect. V and Sect. VI, inline] |
| NPIPE, DESI DR2, Pantheon+, Planck lensing | 69.32 (+0.63, −1.12) | 69.98 (+0.83, −0.97) | arXiv:2612.12670 [src: Table 2 and Sect. 4] |

- *Three verdicts on size.* Efstathiou et al. call the volume effects "minor" for NPIPE, where the profile limit is weaker but still an upper limit; for Plik the profile prefers a non-zero fraction at about 2σ (arXiv:2311.00524) [src: main text, discussion of Fig. 3 (PDF v1)]. Poulin et al. find a non-zero fraction at about 2.5σ for P-ACT with DESI, where the posterior gives only an upper limit (arXiv:2505.08051) [src: Sect. VI].
- *Full shape, first round.* Herold et al. 2021 profile Planck 2018 with the BOSS full shape and get 0.072 ± 0.036 (68% CL), against the < 0.072 (95% CL) of the Bayesian fit of Ivanov et al. (arXiv:2112.12140) [src: Sect. 4; Sect. 5]. The data are "slightly different": Herold et al. leave out the reconstructed BAO, which they checked "does not lead to a large change" of the conclusions, and keep the old window functions to compare with the published limits [src: Sect. 3.1].
- *Fixing two parameters is not neutral either.* With $z_c$ and $\theta_i$ held at their best fit to the Planck power spectra, the same data give 0.0523 (+0.026, −0.036), < 0.107 at 95% CL, instead of < 0.053 (arXiv:2009.10740) [src: Sect. III]. Herold et al. find 0.057 (+0.027, −0.034) or 0.017 (+0.004, −0.016) according to the pair chosen, and conclude that the one-parameter analysis "might have been biased" (arXiv:2112.12140) [src: Sect. 3.2].
- *The defence of the Bayesian limit.* With Planck, BOSS and an $S_8$ prior, Ivanov et al. impose a lower bound of 0.04 on the fraction; the posterior still peaks at the bound, with < 0.084 at 95% CL. Their mean-likelihood profile decreases monotonically, and they put the volume effect "at a level of less than 1σ" (arXiv:2006.11235) [src: Appendix B; Appendix C]. The mean likelihood they use is a smoothed profile, "not the actual best-fits" [src: Appendix B].
- *Priors on the particle parameters.* With Planck 2018 alone, uniform priors on the decay constant and on the logarithm of the mass give < 0.041, against < 0.087 with uniform priors on the fraction and on log $z_c$ (arXiv:2003.07355) [src: Sect. VII; Table X; Table II].

### Part C — BAO and supernovae
<!-- key: part-c-bao-and-supernovae -->

| Change | From | To | What else changed | Source and place |
|---|---|---|---|---|
| DESI DR2 added to P-ACT-LS | < 0.092; 68.68 (+0.62, −1.2); 2.6σ ($Q_{\rm DMAP}$) | < 0.109; 69.71 (+0.64, −1.3); 2.0σ ($Q_{\rm DMAP}$) | Nothing; n = 3 | arXiv:2505.08051 [src: Table I] |
| DESI DR2 added to SPT-3G D1 | < 0.12; 67.96 (+0.58, −1.7); 2.3σ ($Q_{\rm MPCL}$) | 0.081 (+0.037, −0.052), < 0.16; 70.9 (+1.3, −1.9); 1.5σ | Nothing; n = 3 | arXiv:2507.23355 [src: Table II] |
| DESI DR2 added to SPT+ACT | < 0.068; 67.25 (+0.47, −1.1); 2.9σ ($Q_{\rm MPCL}$) | 0.076 (+0.028, −0.027), < 0.12; 71.0 ± 1.2; 1.8σ | Nothing | arXiv:2507.23355 [src: Table II] |
| DESI DR2 added to CMB-SPA | < 0.070; 68.03 (+0.53, −1.1); 3.6σ ($Q_{\rm MPCL}$), 3.0σ ($Q_{\rm DMAP}$) | 0.055 (+0.024, −0.047), < 0.11; 69.81 (+0.95, −1.2); 2.6σ, 2.4σ | Nothing | arXiv:2507.23355 [src: Table II] |
| BOSS-era BAO to DESI first year, with P-ACT and lensing | < 0.10; 69.2 (+0.7, −1.3) | < 0.12; 69.9 (+0.8, −1.5) | Nothing; n = 3 | arXiv:2503.14454 [src: Sect. 5.1; Table 8] |
| Pantheon to Pantheon+, uncalibrated | < 0.083 | < 0.079 | Nothing; full Planck 2018, lensing, BAO, corrected full shape | arXiv:2208.05930 [src: Sect. IV.D; Table VI] |
| Pantheon+ added to CMB-SPA + DESI | 2.6σ ($Q_{\rm MPCL}$) | 2.9σ ($Q_{\rm MPCL}$) | Nothing | arXiv:2507.23355 [src: Sect. IV.B] |
| Pantheon+ removed from the World Cup baseline | 69.76 ± 0.87 | 69.95 ± 0.92 | Nothing; free neutrino mass | arXiv:2607.13283 [src: Tables XII and XV] |
| Pantheon+ to DES-Dovekie, World Cup | 2.6σ ($\Delta_{\rm shift}$ on $H_0$) | 2.4σ | Nothing | arXiv:2607.13283 [src: Table X] |

- Adding uncalibrated supernovae to P-ACT-LB leaves the ACT results "essentially unchanged" (arXiv:2503.14454) [src: Sect. 5.1]. <!-- num: not a value -->
- `[der]` Across these rows the BAO set moves the result more than the supernova sample does. <!-- num: not a value -->
- Freeing the late equation of state does not help: in the World Cup the residual tension of EDE rises from 2.51σ to 3.24σ ($\Delta_{\rm DMAP}$) (arXiv:2607.13283) [src: Table II].

### Part D — full shape, lensing amplitude and JWST
<!-- key: part-d-full-shape-lensing-amplitude-and-jwst -->

| Change | From | To | What else changed | Source and place |
|---|---|---|---|---|
| BOSS BAO+RSD to BOSS EFT full shape + BAO | < 0.096; 68.71 (+0.69, −1.2) | < 0.072; 68.54 (+0.52, −0.95) | Nothing; Planck 2018 with lensing; old window normalisation; n = 3 | arXiv:2006.11235 [src: Sect. IV.B; Appendix D] |
| Same change, corrected window | < 0.088 | < 0.083 | Nothing; Planck 2018, lensing, BAO, Pantheon; n = 3 | arXiv:2208.05930 [src: Sect. IV.A; Table III] |
| Window normalisation corrected | < 0.054 | < 0.083 | Nothing | arXiv:2208.05930 [src: abstract; Sect. V.B] |
| Full shape added to Planck+BAO+Pantheon | < 0.14; 69.45 (+0.72, −1.8); 2.4σ (Gaussian) | < 0.08; 68.57 (+0.48, −1.0); 3.4σ (Gaussian) | Nothing; Planck 2018 with lensing; window from before the correction; n = 3 | arXiv:2006.12420 [src: Table 2] |
| Same, with SH0ES | 0.104 (+0.034, −0.029); 71.3 ± 1.2; 1.5σ | 0.066 (+0.033, −0.036); 69.2 (+1.1, −1.2); 2.6σ | As above | arXiv:2006.12420 [src: Table 2] |
| $S_8$ prior from DES-Y1, KV-450 and HSC added | < 0.072; 68.54 (+0.52, −0.95) | < 0.053; 68.73 (+0.42, −0.69) | Nothing; prior 0.770 ± 0.017 | arXiv:2006.11235 [src: Sects. IV.B and IV.C; Table II] |
| DES-Y1 3x2pt added, SH0ES included | 0.098 ± 0.032 (3.1σ) | 0.077 (+0.032, −0.034) (2.3σ) | Nothing; see the Hill et al. rows below | arXiv:2003.07355 [src: Sects. VI.B and VI.C; Tables IV and VI] |
| $S_8$ prior in the World Cup | 2.6σ ($\Delta_{\rm shift}$ on $H_0$) | 2.9σ | Nothing | arXiv:2607.13283 [src: Table X] |
| JWST luminosity functions added to the CMB | < 0.069; 68.15 (+0.61, −1.02); 2.8σ ($Q_{\rm DMAP}$) | 0.078 ± 0.033; 69.95 (+1.11, −1.34); 1.5σ | Six astrophysical nuisance parameters come in | arXiv:2606.19090 [src: Tables 3 and 5] |
| JWST added to CMB+DESI | 0.048 (+0.013, −0.048); 69.66 (+0.78, −1.17); 2.1σ ($Q_{\rm DMAP}$) | 0.108 (+0.033, −0.025); 71.58 ± 1.05; 0.6σ | As above | arXiv:2606.19090 [src: Tables 3 and 5] |

- In the JWST fit most of the improvement over ΛCDM is in the JWST term itself: −13.49 out of −18.26 in $\chi^2$, against −3.72 from the CMB and −1.05 from DESI (arXiv:2606.19090) [src: Table 2]. Upper-limit points are left out of that likelihood [src: Sect. 2.2].

### Part E — exponent and neutrinos
<!-- key: part-e-exponent-and-neutrinos -->

| Change | From | To | What else changed | Source and place |
|---|---|---|---|---|
| n = 3 to n = 2, ACT DR6 | < 0.088; 67.5 (+0.9, −1.7) | < 0.091; 67.5 (+0.9, −1.5) | Boltzmann code: class emulator for 3, camb for 2, checked against each other at 3 | arXiv:2503.14454 [src: Appendix E, Table 8] |
| n = 3 to n = 2, P-ACT | < 0.12; 69.3 (+0.9, −1.5) | < 0.11; 69.3 (+1.0, −1.5) | As above | arXiv:2503.14454 [src: Appendix E, Table 8] |
| n = 3 to n = 2, P-ACT-LB | < 0.12; 69.9 (+0.8, −1.5) | < 0.11; 70.1 (+0.9, −1.5) | As above | arXiv:2503.14454 [src: Appendix E, Table 8] |
| n = 2, 3, infinity, with SH0ES | n = 2: 0.028 (+0.011, −0.016); 70.3 ± 1.2 | n = 3: 0.050 (+0.024, −0.019); 70.6 ± 1.3. Infinity: 0.054 (+0.031, −0.027); 69.9 ± 1.1 | Fluid approximation; Planck high-ℓ and low-ℓ TT, TE, EE and lensing, BAO, Pantheon, SH0ES 73.52 ± 1.62 | arXiv:1811.04083 [src: Table II (PDF v2)] |
| Neutrino mass prior: positive to at least 58 meV, World Cup | 2.6σ ($\Delta_{\rm shift}$ on $H_0$) | 2.5σ | Nothing | arXiv:2607.13283 [src: Table X; Sect. V.D] |

- With SH0ES included, a free exponent comes out at 3.37 (+0.41, −0.99); fixing it inside that interval "has very little impact" on the performance (arXiv:2302.09032) [src: Sect. V.C].
- One against three massive neutrinos moves $H_0$ by less than 0.1 km/s/Mpc in the ACT fits (arXiv:2503.14454) [src: Sect. 5.1].

### Part F — local prior
<!-- key: part-f-local-prior -->

| Data | Without | With | Prior | Source and place |
|---|---|---|---|---|
| NPIPE-LS | < 0.065; 67.96 (+0.51, −0.93) | 0.113 ± 0.022; 71.65 ± 0.81 | SH0ES $M_b$ | arXiv:2505.08051 [src: Table I] |
| P-ACT-LS | < 0.092; 68.68 (+0.62, −1.2) | 0.127 (+0.024, −0.020); 72.11 ± 0.79 | SH0ES $M_b$ | arXiv:2505.08051 [src: Table I] |
| P-ACT-LBS | < 0.109; 69.71 (+0.64, −1.3) | 0.126 ± 0.021; 72.34 ± 0.72 | SH0ES $M_b$ | arXiv:2505.08051 [src: Table I] |
| Planck 2018, lensing, BAO, Pantheon, corrected full shape | < 0.083; h = 0.687 (+0.006, −0.011) | 0.103 (+0.027, −0.023); h = 0.713 ± 0.009 | SH0ES $H_0$ = 73.04 ± 1.04 | arXiv:2208.05930 [src: Table III, inline] |
| Same with Pantheon+ | < 0.079 | 0.123 (+0.030, −0.018) | SH0ES Cepheid calibration of Pantheon+ | arXiv:2208.05930 [src: Table VI] |
| NPIPE, Planck lensing, DESI DR2, Pantheon+ | 0.0420 (+0.0122, −0.0419); 69.32 (+0.63, −1.12) | 0.1232 (+0.0201, −0.0203); 72.06 (+0.67, −0.68) | H0DN 73.50 ± 0.81 | arXiv:2612.12670 [src: Tables 2 and 3; Sect. 3.3] |

- The cost when SH0ES is added: the high-multipole $\chi^2$ rises by 6.3 for NPIPE; for Plik it goes from 2343.3 to 2346.1 (arXiv:2311.00524) [src: main text, discussion of Table I; Table III (PDF v1)].
- At a fixed $H_0$ of 73 km/s/Mpc, EDE is a better fit than the ΛCDM optimum by 3.0 in $\chi^2$ with P-ACT-LBS, worse by 2.5 without DESI, and worse by 14.3 with NPIPE and SDSS BAO, the last taken from Efstathiou et al. (arXiv:2505.08051) [src: Sect. VI].
- An independent pipeline with P-ACT, lensing, DESI DR2 and Pantheon+ puts the EDE optimum at 71.00 km/s/Mpc, with a score better than ΛCDM by 8.67, or by 6.83 at 70.92 km/s/Mpc once non-linear lensing power (HMcode) is used; the optimisers are local, "so a best fit means the best point found" (Cooray & Melchiorri 2026, arXiv:2611.38373) [src: Sect. III.C; Sect. II.C].

## Numbers
<!-- key: numbers -->

Axion-like EDE, one row per published fit. "FS": BOSS full shape. "MCMC": Bayesian posterior. $H_0$ in km/s/Mpc; "h" where the paper prints h.

### Without a local prior
<!-- key: without-a-local-prior -->

| Paper | n | Planck | ACT, SPT | BAO, supernovae, full shape | Method | $f_{\rm EDE}$ | $H_0$ | Residual tension | Source and place |
|---|---|---|---|---|---|---|---|---|---|
| Hill et al. 2020 | 3 | 2018 TT, TE, EE | none | none | MCMC | < 0.087 (95%); 0.033 (+0.027, −0.026) two-tailed | 68.29 (+1.02, −1.00) | not taken here | arXiv:2003.07355 [src: Sect. VI.A; Table II] |
| Hill et al. 2020 | 3 | 2018, lensing | none | 6dF, DR7, DR12 BAO and RSD; Pantheon; DES-Y1 3x2pt, KiDS and HSC $S_8$ priors | MCMC, SH0ES removed by reweighting | < 0.060 (95%) | 68.92 (+0.57, −0.59) | 3.3σ to 74.03 ± 1.42 (Gaussian) | arXiv:2003.07355 [src: Sect. VI.E; Table IX] |
| Ivanov et al. 2020 | 3 | 2018, low ℓ, lensing | none | BOSS DR12 FS+BAO, CLASS-PT, old window | MCMC | < 0.072 (95%) | 68.54 (+0.52, −0.95) | 3.6σ to 74.03 ± 1.42 | arXiv:2006.11235 [src: Table I] |
| D'Amico et al. 2020 | 3 | 2018, low E, lensing | none | BAO, Pantheon, BOSS FS, old window | MCMC | < 0.08 (95%) | 68.57 (+0.48, −1.0) | 3.4σ | arXiv:2006.12420 [src: Table 2] |
| Smith et al. 2020 | 3 | CMB and lensing | none | EFT-BOSS+BAO, Pantheon, PyBird, old window | MCMC, three EDE parameters | < 0.053 (95%) | not printed in the text | not printed | arXiv:2009.10740 [src: Sect. III] |
| Herold et al. 2021 | 3 | 2018, low ℓ, lensing | none | BOSS DR12 FS, no reconstructed BAO, old window | Profile, Feldman–Cousins | 0.072 ± 0.036 (68%); 0.072 (+0.071, −0.060) (95%) | no interval given | not given | arXiv:2112.12140 [src: Sect. 4] |
| Simon et al. 2022 | 3 | 2018, lensing | none | BAO, Pantheon, FS with corrected window | MCMC | < 0.083 (95%) | h = 0.687 (+0.006, −0.011) | 2.1σ ($Q_{\rm DMAP}$); ΛCDM 4.8σ | arXiv:2208.05930 [src: Table III, inline; Sect. IV.A] |
| Simon et al. 2022 | 3 | 2018, TT below 650, all TE, EE | ACT DR4 | BAO, Pantheon | MCMC | 0.128 (+0.064, −0.039) | h = 0.723 (+0.021, −0.017) | not taken here | arXiv:2208.05930 [src: Table IV, inline] |
| Simon et al. 2022 | 3 | 2018 full, lensing | ACT DR4 | BAO, Pantheon, FS corrected | MCMC | < 0.110 (95%) | h = 0.691 (+0.006, −0.013) | 1.5σ ($Q_{\rm DMAP}$); ΛCDM 4.7σ | arXiv:2208.05930 [src: Table V, inline; Sect. IV.C] |
| Poulin et al. 2023 (review) | 3 | none | ACT DR4 | none | MCMC | 0.152 (+0.055, −0.092) | h = 0.742 (+0.036, −0.049) | not given | arXiv:2302.09032 [src: Sect. VI.A, inline] |
| Efstathiou et al. 2023 | 3 | NPIPE CamSpec TTTEEE, 2018 lensing | none | BOSS, 6dFGS, DR7 BAO/fσ8, Pantheon+ | MCMC | < 0.061 (95%) | h = 0.6811 (+0.0047, −0.0082) | 3.7σ ($Q_{\rm DMAP}$) | arXiv:2311.00524 [src: Tables I and III, inline (PDF v1)] |
| Calabrese et al. 2025 | 3 | none (Sroll2 low-ℓ E) | ACT DR6 | none | MCMC | < 0.088 (95%) | 67.5 (+0.9, −1.7) | not given | arXiv:2503.14454 [src: Eqs. 14 and 15] |
| Calabrese et al. 2025 | 3 | 2018 cut 1000/600 | ACT DR6, lensing | DESI first year | MCMC | < 0.12 (95%) | 69.9 (+0.8, −1.5) | not given; 1.7σ preference over ΛCDM | arXiv:2503.14454 [src: Eq. 16; Table 2] |
| Poulin et al. 2025 | 3 | PR3 cut 1000/600 | ACT DR6, lensing | DESI DR2, Pantheon+ | MCMC | < 0.109 (95%) | 69.71 (+0.64, −1.3) | 2.0σ ($Q_{\rm DMAP}$) | arXiv:2505.08051 [src: Table I] |
| Poulin et al. 2025 | 3 | same | same | same | Profile, Neyman | 0.090 (+0.030, −0.033) (68%) | 71.96 (+1.08, −0.99) | same data | arXiv:2505.08051 [src: Sect. VI] |
| Khalife et al. 2025 | 3 | 2018 cut 1000/600 | SPT-3G D1, ACT DR6, lensing | none | MCMC | < 0.070 (95%) | 68.03 (+0.53, −1.1) | 3.6σ ($Q_{\rm MPCL}$) | arXiv:2507.23355 [src: Table II] |
| Khalife et al. 2025 | 3 | same | same | DESI DR2 | MCMC | 0.055 (+0.024, −0.047) (68%); < 0.11 (95%) | 69.81 (+0.95, −1.2) | 2.6σ ($Q_{\rm MPCL}$) | arXiv:2507.23355 [src: Table II] |
| Toda & Seto 2025 | 2 | cut 1000/600, Sroll2 | ACT DR6, ACT lensing | DESI DR2, Pantheon+ | MCMC, $z_c$ itself sampled between 1000 and 50000, fraction at most 0.15 | < 0.0140 (68%) | 69.17 (+0.38, −0.90) | 3.62σ (Gaussian); ΛCDM 5.35σ | arXiv:2508.09025 [src: Table II; Sect. II.B; Table I] |
| Du et al. 2026 | 3 | 2018 cut 1000/600 | ACT DR6, SPT-3G, lensing | DESI DR2 | MCMC | 0.048 (+0.013, −0.048) | 69.66 (+0.78, −1.17) | 2.1σ ($Q_{\rm DMAP}$) | arXiv:2606.19090 [src: Tables 3 and 5] |
| Du et al. 2026 | 3 | same | same | DESI DR2, Pantheon+ | MCMC | < 0.104 (2σ) | 69.53 (+0.74, −1.23) | 1.8σ ($Q_{\rm DMAP}$) | arXiv:2606.19090 [src: Tables 3 and 5] |
| Schöneberg et al. 2026 (World Cup) | 3 | NPIPE CamSpec cut: 1000 in TT and TE, 600 in EE | ACT DR6, SPT-3G D1, lensing | DESI DR2, Pantheon+; neutrino mass free | MCMC, fraction at most 0.3 | < 0.090 (level not stated in the caption) | 69.76 ± 0.87 | 2.51σ ($\Delta_{\rm DMAP}$); 2.6σ ($\Delta_{\rm shift}$, $H_0$); 3.0σ ($\Delta_{\rm shift}$, $M_B$) | arXiv:2607.13283 [src: Tables II, III, IV, XI and XII; Sect. IV.A] |
| Zhou & Zheng 2026 | 3 | NPIPE CamSpec, 2018 lensing | none | DESI DR2, Pantheon+ | MCMC | 0.0420 (+0.0122, −0.0419) | 69.32 (+0.63, −1.12) | 2.59σ ($\Delta_{\rm DMAP}$), 2.95σ ($\Delta_{\rm shift}$) to H0DN | arXiv:2612.12670 [src: Tables 2 and 4] |

### With a local prior
<!-- key: with-a-local-prior -->

| Paper | n | Data | Prior | $f_{\rm EDE}$ | $H_0$ | $\Delta\chi^2$ to ΛCDM | Source and place |
|---|---|---|---|---|---|---|---|
| Poulin et al. 2018 | 3 | Planck high-ℓ, low-ℓ, lensing; BAO; Pantheon | SH0ES 73.52 ± 1.62 | 0.050 (+0.024, −0.019) | 70.6 ± 1.3 | −9 to −14 over the values of n | arXiv:1811.04083 [src: Table II; main text (PDF v2)] |
| Hill et al. 2020 | 3 | Planck 2018, lensing; 6dF, DR7, DR12 BAO, RSD; Pantheon | SH0ES 74.03 ± 1.42 | 0.098 ± 0.032 | 70.98 ± 1.05 | −14.1, of which −13.5 from SH0ES | arXiv:2003.07355 [src: Sect. VI.B; Tables IV and V] |
| Hill et al. 2020 | 3 | same, with DES-Y1 3x2pt | same | 0.077 (+0.032, −0.034); < 0.127 (95%) | 70.75 (+1.05, −1.09) | not taken here | arXiv:2003.07355 [src: Table VI] |
| Simon et al. 2022 | 3 | Planck 2018, lensing, BAO, Pantheon, corrected FS | SH0ES 73.04 ± 1.04 | 0.103 (+0.027, −0.023) | h = 0.713 ± 0.009 | −22.7 | arXiv:2208.05930 [src: Table III, inline] |
| Efstathiou et al. 2023 | 3 | NPIPE, 2018 lensing, BAO/fσ8, Pantheon+ | SH0ES $M_b$ | 0.107 ± 0.023 | h = 0.7124 ± 0.0077 | −28.0 | arXiv:2311.00524 [src: Tables I and III, inline (PDF v1)] |
| Efstathiou et al. 2023 | 3 | Plik, same companions | SH0ES $M_b$ | 0.128 (+0.023, −0.021) | h = 0.7186 ± 0.0078 | −35.3 | arXiv:2311.00524 [src: Tables I and III, inline (PDF v1)] |
| Poulin et al. 2025 | 3 | P-ACT DR6, lensing, DESI DR2, Pantheon+ | SH0ES $M_b$ | 0.126 ± 0.021 | 72.34 ± 0.72 | −35.4 | arXiv:2505.08051 [src: Table I] |
| Du et al. 2026 | 3 | CMB, DESI DR2, JWST luminosity functions | SH0ES 73.04 ± 1.04 | 0.128 (+0.020, −0.018) | 72.29 ± 0.72 | not taken here | arXiv:2606.19090 [src: Table 1; Sect. 2.3] |
| Zhou & Zheng 2026 | 3 | NPIPE, 2018 lensing, DESI DR2, Pantheon+ | H0DN 73.50 ± 0.81 | 0.1232 (+0.0201, −0.0203) | 72.06 (+0.67, −0.68) | −36.27 | arXiv:2612.12670 [src: Table 3; Sect. 4] |

### Variants, kept apart
<!-- key: variants-kept-apart -->

These are other models. Compare them only inside the paper of the row.

| Variant | Data | Fraction | $H_0$ | Residual tension | Source and place |
|---|---|---|---|---|---|
| α-attractor EDE, n = 2 | CMB, DESI DR2 (Du et al. 2026) | 0.050 (+0.023, −0.040) | 69.85 (+0.87, −1.28) | 1.8σ ($Q_{\rm DMAP}$) | arXiv:2606.19090 [src: Tables 3 and 5] |
| Rock 'n' Roll, n = 2 in a potential with power 2n | same | < 0.075 (2σ) | 69.25 (+0.54, −0.98) | 2.6σ ($Q_{\rm DMAP}$) | arXiv:2606.19090 [src: Tables 3 and 5; Eq. 7] |
| AdS-EDE, well depth fixed, two extra parameters | same | 0.059 (+0.008, −0.014) | 70.30 (+0.43, −0.59) | 2.5σ ($Q_{\rm DMAP}$) | arXiv:2606.19090 [src: Tables 3 and 5; Sect. 2.4] |
| Axion-like EDE, for reference | same | 0.048 (+0.013, −0.048) | 69.66 (+0.78, −1.17) | 2.1σ ($Q_{\rm DMAP}$) | arXiv:2606.19090 [src: Tables 3 and 5] |
| α-attractor with the φ⁶ minimum | NPIPE, Planck lensing, DESI DR2, Pantheon+ (Zhou & Zheng 2026) | 0.0449 (+0.0144, −0.0448) | 69.43 (+0.70, −1.22) | 2.34σ ($\Delta_{\rm DMAP}$) to H0DN; axion-like 2.59σ | arXiv:2612.12670 [src: Tables 2 and 4] |
| Cold NEDE | World Cup baseline | not taken here | not taken here | 3.06σ ($\Delta_{\rm DMAP}$), 2.2σ ($\Delta_{\rm shift}$, $H_0$) | arXiv:2607.13283 [src: Tables II and III] |
| Early modified gravity | World Cup baseline | not taken here | 69.61 (+0.86, −0.83) | 2.72σ ($\Delta_{\rm DMAP}$), 2.4σ ($\Delta_{\rm shift}$, $H_0$) | arXiv:2607.13283 [src: Tables II, III and XII] |
| Rock 'n' Roll | World Cup baseline | not taken here | not taken here | 3.05σ ($\Delta_{\rm DMAP}$), 3.0σ ($\Delta_{\rm shift}$, $H_0$) | arXiv:2607.13283 [src: Tables II and III] |
| Thermo-coupled EDE | P-ACT, lensing, DESI DR2, Pantheon+ | not taken here | 69.2 at the best fit | At 71 km/s/Mpc its effective $\chi^2$ is 16.2 above the ΛCDM minimum; that of axion-like EDE is 8.7 below | arXiv:2611.38373 [src: abstract] |

## What goes wrong
<!-- key: what-goes-wrong -->

- Reading a factor of two between two papers as the effect of one choice. NPIPE with SDSS BAO against P-ACT with DESI DR2 changes the Planck likelihood, the multipole cut, ACT, the lensing data and the BAO set at once; Poulin et al. say that this contrast "warrants further study to clarify the origin of the difference" (arXiv:2505.08051) [src: Sect. V]. <!-- num: not a value -->
- Comparing a 68% limit with 95% limits. The fraction of Toda & Seto is printed at 68% CL, with exponent 2, chains that sample $z_c$ itself, and a capped fraction (arXiv:2508.09025) [src: Table II; Sect. II.B]. <!-- num: not a value -->
- Taking the limit of the same paper from the arXiv listing. The listing abstract gives < 0.016, while version 2 prints < 0.014 in its own abstract and < 0.0140 in Table II (arXiv:2508.09025) [src: listing abstract; abstract and Table II (PDF v2)].
- Quoting the 2020 full-shape limits as they stand. Those of Ivanov et al., D'Amico et al. and Smith et al. predate the window correction (arXiv:2208.05930) [src: Sect. I; Sect. V.B]. Herold et al. knew of the new windows and kept the old ones on purpose (arXiv:2112.12140) [src: Sect. 3.1]. <!-- num: not a value -->
- Citing Zapata et al. 2026 against this model. Their EDE is a unified fluid of the Doran–Robbers type, not an axion-like field that dilutes before recombination (arXiv:2609.05410); see `approximations.md#prior-volume-profiles-and-evidence`. <!-- num: not a value -->
- Fitting data sets that disagree. Hill et al. warn, for SH0ES against the rest, that "In a proper Bayesian sense, it is likely that the data sets are in tension and should not be combined in the first place" (arXiv:2003.07355) [src: Sect. VI.C]. <!-- num: not a value -->
- Quoting a profile interval as a detection. For ACT DR6 the likelihood-ratio preference stays below 2σ in every combination (arXiv:2503.14454) [src: Sect. 5.1; Table 2]. Poulin et al.'s non-zero fraction comes from a one-parameter interval, and their gain in $\chi^2$ is 7.0 for three extra parameters (arXiv:2505.08051) [src: Sects. II, V and VI].
- Two values of $H_0$ for one profile: the abstract of Poulin et al. 2025 prints 71.0 ± 1.1 km/s/Mpc, the body 71.96 (+1.08, −0.99) (arXiv:2505.08051) [src: abstract; Sect. VI].
- D'Amico et al. print 3.4σ in Table 2 for the fit with full shape and without SH0ES, and 4.0σ in the conclusions of the same section (arXiv:2006.12420) [src: Table 2; "Conclusions for the EDE Analysis" (PDF v3)].
- In the table of Efstathiou et al. that sets posteriors beside profiles, the caption attributes "confidence intervals" to the Bayesian side and "credible intervals" to the frequentist one, the reverse of the usual words `[der]` (arXiv:2311.00524) [src: caption of Table II (PDF v1)]. <!-- num: not a value -->
- The World Cup text sets the neutrino prior at 58 meV; the caption of its figure prints a bound of 60 eV (arXiv:2607.13283) [src: Sect. V.D; caption of Fig. 18].

## Reading list
<!-- key: reading-list -->

- Origin: Poulin et al. 2018, arXiv:1811.04083, with three exponents in one table.
- First critique: Hill et al. 2020, arXiv:2003.07355, for the role of SH0ES, weak lensing and priors.
- Full shape: Ivanov et al. 2020, arXiv:2006.11235 (Appendices B–D); D'Amico et al. 2020, arXiv:2006.12420; the reply of Smith et al. 2020, arXiv:2009.10740; the correction, Simon et al. 2022, arXiv:2208.05930.
- Method: Herold et al. 2021, arXiv:2112.12140; Efstathiou et al. 2023, arXiv:2311.00524, the cleanest single change of CMB likelihood in this list `[der]`. <!-- num: not a value -->
- Review before ACT DR6: Poulin et al. 2023, arXiv:2302.09032, Sects. V and VI.
- New CMB and BAO data: Calabrese et al. 2025, arXiv:2503.14454, Sect. 5.1 and Appendix E; Poulin et al. 2025, arXiv:2505.08051; Khalife et al. 2025, arXiv:2507.23355.
- Uniform tests of robustness: Schöneberg et al. 2026, arXiv:2607.13283, Sects. IV.E and V.
- Newest: Du et al. 2026, arXiv:2606.19090, with JWST; Zhou & Zheng 2026, arXiv:2612.12670, a competitor with the same behaviour near the minimum, run in the same pipeline; Cooray & Melchiorri 2026, arXiv:2611.38373, an independent check.

## Not verified
<!-- key: not-verified -->

- No paper was found in this search (2026-12-23) that changes only the Planck multipole cut at fixed other data for axion-like EDE. The closest are the "extended" runs of the World Cup, which also cut ACT and SPT (arXiv:2607.13283) [src: Sect. V.A]. <!-- num: not a value -->
- No critique of the JWST result (arXiv:2606.19090) was found in this search (2026-12-23), and no fit of axion-like EDE to the full shape of DESI was looked for beyond it. <!-- num: not a value -->
- Not opened: Hill et al. 2022 on ACT DR4 and Qu et al. 2024 on lensing and DESI, known here through arXiv:2503.14454 [src: Sect. 5.1 and Appendix E]; Refs. [195] and [209] of the review. <!-- num: not a value -->
- Toda 2026 (arXiv:2610.39579) finds that primordial abundances restrict the larger baryon densities that go with larger EDE fractions [src: abstract]; only the abstract was read.
- Values of the World Cup in this file come from the PDF text of version 1; its posterior figures were not read. <!-- num: not a value -->
