# Approximations, statistical traps and referee checks

Scope: the shortcuts taken when a model is confronted with a tension, their range and how they fail; statistical traps that change a verdict; convention traps; the referee checklist at the end.

Snapshot: 2026-12-23

## A prior on $H_0$ in place of the supernova calibration
<!-- key: a-prior-on-h0-in-place-of-the-supernova -->

- What it assumes: that the local measurement is a statement about the expansion rate today. SH0ES calibrates $M_B$ and reads $H_0$ from supernovae in the Hubble flow with a cosmographic step, $q_0=-0.55$ (Camarena & Marra 2021, arXiv:2101.08641) [src: Sect. 3] <!-- eq: notation -->.
- How it fails: for a hockey-stick dark energy that turns extremely phantom below $z_t=0.010$, fitted to CMB, BAO, supernovae and the $H_0$ prior, the best fit is 0.5σ from the local $H_0$ but 4.9σ from the local $M_B$ (arXiv:2101.08641) [src: Table 3 (PDF v3)]. With the $M_B$ prior the same model "neither solves the $H_0$ crisis nor manifests any statistical advantage with respect to wCDM" [src: Sect. 5]. The prior must be the one "that corresponds to the supernova dataset" used [src: Sect. 6].
- Same conclusion by other routes: the transfer of the SH0ES calibration to Pantheon (Benevento et al. 2020, arXiv:2002.11707) [src: abstract]; "inappropriate use of a distance ladder $H_0$ prior" as the source of many claims in favour of late-time solutions (Efstathiou 2021, arXiv:2103.08723) [src: abstract].
- For smooth models the difference is small: "the conclusions for wCDM are not changed" when the $M_B$ prior is adopted (arXiv:2101.08641) [src: Sect. 6].

## Background-only and compressed treatments
<!-- key: background-only-and-compressed-treatments -->

- Background fits of interacting or dynamical dark energy are "incomplete until the perturbed cosmological model is specified and tested" (Guedezounme et al. 2026, arXiv:2612.02202) [src: abstract]. Models that share a background can differ in growth and in CMB lensing (La Penna et al. 2026, arXiv:2612.17194) [src: abstract; Sect. 6 (PDF v1)].
- Smooth dark energy: the relaxation of the neutrino-mass bound by dynamical dark energy "is not generic"; with clustering dark energy the preferred mass moves back to smaller values, through a degeneracy with neutrino free-streaming (Yang et al. 2026, arXiv:2606.28074) [src: abstract; Sects. 3.2 and 4 (PDF v3)].
- Non-linear scales: prescriptions calibrated in ΛCDM do not capture interacting dark energy on quasi-linear and non-linear scales, in simulations of one coupling (Zhai et al. 2026, arXiv:2606.11368) [src: abstract; Sect. V (PDF v1)].
- $S_8$ as a data point: see `formalism.md`. For decaying dark matter, KiDS-1000 constrains the model only when Planck-informed priors on $A_s$ and $n_s$ are applied (Montandon et al. 2025, arXiv:2505.20193) [src: abstract].
- Moving parameters is not fitting data: self-interacting ultralight dark matter can shift $H_0$ and the clustering amplitude in the wanted directions at fixed θ_*, while "Establishing whether these shifts improve a joint fit requires a likelihood-level observational analysis" (Lee & Lee 2026, arXiv:2610.29582) [src: abstract; Sect. 5 (PDF v1)].
- Phenomenological recombination: four parameters are not a magnetic-field model (`models.md`), and small-scale fluctuations also reduce the effective Thomson rate, an effect partly degenerate with accelerated recombination in Planck data, where it widens the allowed range of $H_0$; ACT and SPT-3G break the degeneracy (Lynch et al. 2026, arXiv:2610.05147) [src: abstract; Sects. IV.A and V.B (PDF v1)].

## Prior volume, profiles and evidence
<!-- key: prior-volume-profiles-and-evidence -->

- The trap: when a fraction such as $f_{\rm EDE}$ goes to zero, the other parameters of the model become irrelevant, and a large prior volume looks like ΛCDM. The apparent constraint is then "not driven by a degradation of the fit to the data, but by the large fraction of prior volume where the model is indistinguishable from ΛCDM" (Poulin et al. 2025, arXiv:2505.08051) [src: discussion of the profile likelihood, before the conclusions (PDF v2)].
- Size of the effect: for EDE with Planck and BOSS a profile gives $f_{\rm EDE}=0.072\pm0.036$ where the Markov chains prefer smaller values (Herold et al. 2021, arXiv:2112.12140) [src: abstract]; for decaying dark matter the frequentist 1σ constraints "strongly differ from their Bayesian counterparts" (arXiv:2505.20193) [src: abstract]; for DES Y3 shear the profile exposes a feedback–$S_8$ degeneracy that external CMB information removes (Ganguly et al. 2026, arXiv:2611.03537) [src: abstract; Sect. VI (PDF v1)].
- The opposite reading: Ivanov et al. (2020) "refute claims that MCMC analyses of EDE that omit SH0ES from the combined dataset yield misleading posteriors" (arXiv:2006.11235) [src: abstract]. The white paper lists prior effects on $H_0$ for EDE, NEDE, the number of relativistic species, Brans–Dicke and decaying dark matter (arXiv:2504.01669) [sec: Sect. 3.1.6 (PDF v3)].
- Bayesian evidence is not a cure: it "depends strongly on the choice of prior density", so "a prior sensitivity analysis is advisable" (arXiv:2504.01669) [sec: Sect. 3.1.7 (PDF v3)]. In one comparison with Planck 2018, DESI DR2 and Pantheon+, a unified early dark energy fluid of the Doran–Robbers class (not the axion-like field) is "very strongly rejected" while w0wa is only "mildly disfavored", "even though 2D parameter posteriors for both models display a multi-σ deviation from ΛCDM" (Zapata et al. 2026, arXiv:2609.05410) [src: abstract; Sects. II.1 and IV.2 (PDF v2)].
- Unphysical boundaries: all ΛCDM profiles in Σm_ν are cut by the bound Σm_ν ≥ 0, so the parabola has its minimum in the unphysical sector; Feldman–Cousins intervals are the answer adopted there (Chebat et al. 2025, arXiv:2507.12401) [src: abstract].

## Combining datasets that disagree
<!-- key: combining-datasets-that-disagree -->

- "Caution should be exercised when combining datasets in tension"; in a grid of eight models, evidence for new physics is in general "diluted when probes are combined" (Ong & Handley 2025, arXiv:2511.04661) [src: abstract].
- The local prior creates the preference: for free-streaming plus fluid-like dark radiation the Bayesian evidence is "decisive" with SH0ES and in the "weakly disfavoured" regime without it (Mescia & Gil-Marín 2026, arXiv:2605.24089) [src: abstract; Sect. 7 (PDF v2)]; in the World Cup no model is favoured without local information (Schöneberg et al. 2026, arXiv:2607.13282) [src: main text, conclusions (PDF v1)].
- DESI against the CMB: a shift of model parameters when DESI is added can be "a manifestation of the discrepancy currently present between DESI and CMB experiments" in ΛCDM (Khalife et al. 2025, arXiv:2507.23355) [src: abstract]. For modified recombination, mocks generated with dynamical dark energy reproduce the apparent preference, "whereas DDE cannot similarly reproduce the signatures of modified recombination" (Reeves et al. 2026, arXiv:2611.32857) [src: abstract; Sect. 3.4 (PDF v1)].
- Two responses interact: with EDE in the w0wa model, a quintessence-like component "can be 1σ consistent" with Planck, ACT, SPT, DESI, Pantheon and SH0ES (Wang & Piao 2025, arXiv:2511.16606) [src: abstract]; early solutions trade the preference for dynamical dark energy against a larger tension in $\Omega_m$ with supernovae (Schöneberg et al. 2026, arXiv:2608.07654) [src: conclusions (PDF v1)]. In one combination (small-scale CMB data and SH0ES) self-interacting neutrinos with DRMD gain more χ² than the sum of the two; in the three others the improvement is smaller and the AIC does not significantly prefer the combination (Uggerhøj et al. 2026, arXiv:2611.13756) [src: abstract; Sect. 4.3 (PDF v1)].

## When tension and comparison metrics disagree
<!-- key: when-tension-and-comparison-metrics-disagree -->

- **Evidence ratio against suspiciousness.** SH0ES against Planck 2018 in ΛCDM has log S = −4.44 ± 0.12 but log R = +1.74 ± 0.29, "indicating concordance"; the authors ascribe the difference to the prior dependence of R (Ong & Handley 2025, arXiv:2511.04661) [src: Sect. 5.5 (PDF v3)]. DES Y1 against Planck gives R ∼ 20 with the default CosmoMC priors and ∼ 0.1 with narrow ones, for a tension probability of roughly 2% (Handley & Lemos 2019, arXiv:1902.04029) [src: Sect. V.G; Table II (PDF v5)]. For BOSS against Planck even log S and p are "not quite prior-independent", because the narrow priors cut into the bulk of the BOSS posterior [src: same place].
- **The evidence ratio is biased towards agreement.** Raveri & Hu find that for most pairs of data sets the bias is as large as the observed value, so that the Jeffreys scale cannot be used on it alone (arXiv:1806.04649) [src: Sect. IV.B; caption of Fig. 4 (PDF v1)]. In simulated DES data against Planck, R = 1 corresponds roughly to 3σ of the other metrics, for the priors chosen there (Lemos et al. 2020, arXiv:2012.09554) [src: Sect. 5 (PDF v2)].
- **Parameter shifts, suspiciousness and Q_DMAP agree near the Gaussian case.** In the same simulations the two parameter-shift estimators agree to within 0.3σ up to 5σ, and suspiciousness and Q_DMAP coincide "in the Gaussian limit with uninformative priors". At high significance Q_DMAP overestimates, because it assumes Gaussian tails; it needs Gaussian data and Gaussian parameters, and the authors advise it only as a cross-check (arXiv:2012.09554) [src: Sects. 4.5 and 5 (PDF v2)]. For DES Y1 3×2pt against Planck 2015 they find 2.2σ by parameter shifts and 2.4 ± 0.2σ by suspiciousness, while the Bayes ratio reports no significant tension [src: Sect. 6 (PDF v2)].
- **Far from agreement the numbers part.** Pantheon+ with SH0ES against Planck 2018 in ΛCDM, on $\Omega_m$ and $H_0$: 6.4σ by the difference of means, 4.2σ by Q_DMAP, 2.3σ or 4.6σ by the shift in update form according to which data set is updated, and an infinite value by the exact shift (Leizerovich et al. 2023, arXiv:2312.08542) [src: Table 6; Sect. 4.1 (PDF v2)]. The authors state that the difference of means and Q_DMAP "quantify the tension in different ways and their results cannot be compared" [src: Sect. 4.1.3 (PDF v2)].
- **Degrees of freedom.** For Gaussian likelihoods and posteriors Q_DMAP is distributed as χ² with $N_{\rm eff}^{A}+N_{\rm eff}^{B}-N_{\rm eff}^{A+B}$ degrees of freedom (arXiv:2012.09554) [src: text around Eq. 20 (PDF v2)] <!-- eq: notation -->. `[der]` The square root of the World Cup reads it as one degree of freedom, which suits a single local value but not a comparison of several shared parameters.
- **Evidence against Δχ² for a model.** For w0wa with DESI DR2 and Planck with lensing, Δχ² = −12.5 (3.1σ) becomes ln B = −0.57 ± 0.26, which modestly favours ΛCDM, with the prior ranges DESI uses; with DES-Dovekie supernovae it is −0.30 ± 0.19, with the earlier DES-SN5YR calibration +3.32 ± 0.27 (Ong et al. 2026, arXiv:2603.05472) [src: abstract; Sects. 3.2 and 4.2 (PDF v2)]. The authors explain the gap by the Jeffreys–Lindley paradox, and note that the evidence for the null "can be made arbitrarily large for fixed data by increasing the prior volume of the alternative model" [src: Sect. 4.2 (PDF v2)].

## What "reduces the tension" can mean
<!-- key: what-reduces-the-tension-can-mean -->

- A larger error, not a larger mean: three surviving models of Khalife et al. (2023) pass "only thanks to a larger error bar on $H_0$" (arXiv:2312.09814) [src: Sect. 2 (PDF v3)]; the exception they name is in `results.md`.
- A different metric: for cold NEDE the World Cup prints Δ_DMAP = 3.06σ and a parameter shift in $M_B$ of 2.7σ (arXiv:2607.13282) [src: Table I (PDF v1)].
- A different CMB likelihood: removal of ACT DR6 lowers the residual tension of most models of the World Cup groups R, M and E to about 3–3.5σ (`results.md`); for a varying electron mass, with curvature and $A_{\rm lens}$ also free, NPIPE and HiLLiPoP turn the positive central shift found with the PR3 and ACT spectra into a negative one, $-0.0036^{+0.0095}_{-0.0099}$ and $-0.0095^{+0.0078}_{-0.0079}$ (Wang et al. 2025, arXiv:2508.19081) [src: conclusions (PDF v2)]; for NPIPE the abstract prints −0.0063 as the central value, against Table 6 and the text [src: abstract; Table 6 (PDF v2)].
- A different primordial spectrum: ACT bounds on $\Delta N_{\rm eff}$ are "surprisingly sensitive to the assumptions made about the initial power spectrum" (Garny et al. 2026, arXiv:2604.26541) [src: abstract; Sect. III.C (PDF v1)].
- A shift of the discrepancy: raising $H_0$ by early energy also raises $S_8$ (Gao et al. 2026, arXiv:2611.11835) [src: abstract; Sect. 7 (PDF v1)] and the baryon density that BBN must match (Poulin et al. 2026, arXiv:2607.20635) [src: abstract; Sect. V (PDF v1)].

## Optical depth and lensing amplitude as hidden parameters
<!-- key: optical-depth-and-lensing-amplitude-as-hidden -->

- Almost every CMB fit adopts the Planck low-ℓ value of τ, so that a systematic there would be a "single-point failure" (Sailer et al. 2025, arXiv:2504.16932) [src: abstract].
- Consistency of CMB and DESI in ΛCDM is restored either by a prior centred at τ = 0.09 or by a larger or free $A_{\rm lens}$; priors at 0.06 and 0.12 do not restore it (Bonici et al. 2026, arXiv:2612.18978) [src: abstract; Sect. 5 (PDF v1)]. Dropping low-ℓ polarisation is not a model but "a way to reanalyze the ΛCDM model with a reduced data set" (Schöneberg et al. 2026, arXiv:2607.13283) [src: Sect. II.L (PDF v1)].
- The link between τ and each anomaly is indirect: τ has "weak intrinsic correlations with the parameters responsible for the tensions", and the large direct ones "arise from complicated networks through multiple parameters" (Allali et al. 2025, arXiv:2509.09678) [src: abstract].
- $A_{\rm lens}$ depends on the likelihood: $1.180\pm0.065$ for Planck 2018 TT, TE, EE with low-ℓ data, as quoted by the white paper [sec: arXiv:2504.01669, Sect. 2.3.1 (PDF v3)]; $1.039\pm0.052$ for HiLLiPoP on PR4 maps (Tristram et al. 2023, arXiv:2309.10034) [src: abstract].

## Convention traps
<!-- key: convention-traps -->

- **Sign of ΔAIC.** The Olympics print the model minus ΛCDM (arXiv:2107.10291) [src: Eq. 5]; the World Cup letter prints −ΔAIC [src: arXiv:2607.13282, Table I]; the white paper defines the difference as baseline minus test, so that positive favours the test model [sec: arXiv:2504.01669, Sect. 3.1.7 (PDF v3)].
- **Direction of a Bayes factor.** $\ln B_{\Lambda{\rm CDM,EDE}}$ in arXiv:2609.05410 (a unified fluid, not axion-like EDE) [src: abstract; Sect. II.1] is positive when ΛCDM is preferred; ln BF in arXiv:2607.13282 is positive when the model is [src: Table I (PDF v1)].
- **Local value.** SH0ES of a given year, H0DN, or the calibration $M_B$: the same model is 2.2σ from SH0ES and 2.9σ from H0DN (Dhyani et al. 2026, arXiv:2605.26050) [src: abstract; Sect. IV (PDF v1)].
- **Effective neutrino mass.** Three definitions are in use (`formalism.md`); $-0.018^{+0.085}_{-0.089}$ eV is obtained with two lensing parameters free (Cozzumbo et al. 2025, arXiv:2511.01967) [src: abstract] and must not be compared with a fit without them.
- **Printed slips.** The Table I caption of arXiv:2607.13282 speaks of "13 contenders" where the text has fourteen; the Table 1 caption of arXiv:2312.09814 calls two different columns the third, and its conclusions name a "silver medal" [src: Sect. 6 (PDF v3)] for the varying electron mass, to which the Olympics gave gold. The numbers used here were read in the tables.

## What a referee checks in a tension paper
<!-- key: what-a-referee-checks-in-a-tension-paper -->

1. Which tension: dataset A, local value B, parameter ($H_0$ or $M_B$) and metric all named.
2. $M_B$ prior, not $H_0$ prior, for any late or local model (arXiv:2101.08641).
3. Early-time model: values of $\Omega_m$, $\omega_m$ and $S_8$ shown along with $H_0$ (arXiv:2407.18292; arXiv:2010.04158); $n_s$, the baryon density and the age of the Universe too.
4. Late-time model: BAO and uncalibrated supernovae included; which assumption of the shape wall is given up (arXiv:2607.21244).
5. The fit without the local prior is reported, with Δχ², number of parameters and the penalty used.
6. Prior-volume check: a profile likelihood or a grid for any parameter that can hide the model.
7. ACT DR6 and SPT-3G D1 included, or a reason given; result by CMB likelihood.
8. Preference for evolving dark energy: which supernova sample, which τ, which early-time model.
9. Neutrino mass: allowed below zero or cut at zero; dark-energy perturbations on or off.
10. Perturbations and stability of the model, not only the background; for screened or varying-constant models, local bounds.
11. Theoretical cost stated: timing, tuning, new fields, fifth forces.
12. Forecasts labelled, with the assumed experiment.

## Not verified
<!-- key: not-verified -->

- No code was run and no fit was repeated.
- The effect of non-linear modelling choices inside the World Cup likelihoods is quoted from its own tests only.
