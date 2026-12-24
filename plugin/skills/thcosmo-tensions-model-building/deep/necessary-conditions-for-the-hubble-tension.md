# Necessary conditions for the Hubble tension — thcosmo-tensions-model-building dossier

Scope: how each necessary condition on a solution of the Hubble tension is derived in its own paper (the $r_{\rm d}(h)$ lines, the calibration argument, the shape wall, the response functions, the $M_B$ prior), on which inputs it rests, and which assumption each claimed way out gives up.
Snapshot: 2026-12-23.
From: `references/subtopics.tsv`, row `general-arguments` (CosmoVerse arXiv:2504.01669, Sects. 1.2, 2.1.19, 4.2.1; Knox & Millea arXiv:1908.03663, Sects. III, V).
Audit questions: (1) How are the necessary conditions derived step by step: why a smaller sound horizon alone fails, why late physics at fixed acoustic angle gains so little, what the response-function argument assumes, and which assumption does each claimed way out give up? (2) How does the calibration ($M_B$) argument work in practice, and what changes when the supernova sample, the distance-duality relation or the cosmographic step is changed? <!-- num: not a value -->

The definitions ($\theta_\star$, $\theta_\perp^{\rm BAO}$, the shape integral $I$, the two priors) are in `formalism.md#acoustic-scales`, `formalism.md#distance-ladders-and-the-calibration-tension` and `formalism.md#degeneracy-directions`; the conclusions, one line each, are in `results.md#no-go-arguments-and-necessary-conditions`. This file gives the steps and the inputs.

## Conventions
<!-- key: conventions -->

- **Two meanings of a "line at higher matter density".** Knox & Millea compute the sound horizon with standard recombination, so it changes with $\omega_{\rm m}$; Jedamzik et al. treat it as a free parameter, so that "the $\Omega_{\rm m}h^{2}$ dependence only appears in" the two distances. The same increase of the matter density therefore moves the CMB point in different directions in the two papers' figures (arXiv:2010.04158) [src: main text, footnote 1]. <!-- num: not a value -->
- **Local value.** Each argument was run with the local measurement of its date: 73.5 ± 1.4 km/s/Mpc (arXiv:2010.04158) [src: main text, first paragraph]; 73.2 ± 1.3 km/s/Mpc (arXiv:2101.08641) [src: Eq. 7 (PDF v3)]; $M_b=-19.253\pm 0.027$ (arXiv:2407.18292) [src: Sect. II.A, inline (PDF v1)]; the H0DN value 73.50 ± 0.81 km/s/Mpc against a CMB value 67.24 ± 0.35 km/s/Mpc (arXiv:2607.21244) [src: Sect. II, inline, before Eq. 9].
- **$H_0$ is not always the slope today.** Efstathiou separates the true $H_0$ from $H_0^S$, the value that a SH0ES-type analysis of the same expansion history would return from supernovae at 0.023 < z < 0.15 (arXiv:2103.08723) [src: Sect. 2, Eqs. 10a and 10b with the text after them]. A model can raise the first and leave the second unchanged.
- **Shape and normalisation walls.** Sabogal et al. call "normalization wall" the familiar argument from calibrated BAO, and "shape wall" their limit from uncalibrated supernovae and BAO (arXiv:2607.21244) [src: Sect. V, last paragraph].

## The derivation
<!-- key: the-derivation -->

### Part A — why a smaller sound horizon alone fails
<!-- key: part-a-why-a-smaller-sound-horizon-alone-fails -->

#### Step 1 — one line per measurement

- *Inputs* (Jedamzik et al. 2020). After recombination the expansion is that of flat ΛCDM; $r_{\star}$, $\Omega_{\rm m}h^{2}$ and $h$ are independent parameters; $r_{\rm d}=1.0184r_{\star}$, a relation that "holds for the Planck best fit ΛCDM model and is largely unchanged in the alternative models"; the dependence of $D(z_\star)$ on the exact $z_\star$ is "very weak" and dropped (arXiv:2010.04158) [src: Appendix A, text between Eqs. A2 and A4 (PDF v2)].
- Neglecting radiation in the distance integral, with $\omega_{\rm m}=\Omega_{\rm m}h^{2}$, $\theta_{\star}={r_{\star}\over 2998\,{\rm Mpc}}\left(\int_{0}^{z_{\star}}\frac{{\rm d}z}{\omega_{m}^{1/2}\sqrt{(1+z)^{3}+h^{2}/\omega_{m}-1}}\right)^{-1},$ (arXiv:2010.04158) [src: Eq. A4 (PDF v2)]. The same equation holds for BAO with $(r_{\star},\theta_{\star},z_{\star})\to(r_{\rm d},\theta_{\perp}^{\rm BAO},z_{\rm obs})$ [src: Appendix A, inline, text after Eq. A4 (PDF v2)]. For a given $\Omega_{\rm m}h^{2}$ and a measured angle, each is a line in the $r_{\rm d}$–$H_0$ plane.

#### Step 2 — the slopes differ

- $\frac{\partial r_{\star}}{\partial h}=-\frac{h}{\omega_{m}}\theta_{\star}\int_{0}^{z_{\star}}\frac{2998\,{\rm Mpc}\,{\rm d}z}{\omega_{m}^{1/2}\bigl({(1+z)^{3}+h^{2}/\omega_{m}-1}\bigr)^{3/2}}$ (arXiv:2010.04158) [src: Eq. A5 (PDF v2)]. The derivative "is very different for CMB and BAO due to the vast difference in redshifts at which the standard ruler is observed" [src: Appendix A, text after Eq. A5 (PDF v2)]. The slopes for transverse, parallel and averaged BAO also differ, but these differences are "small compared to that caused by the big difference between the BAO and CMB redshifts" [src: same place].

#### Step 3 — moving along a line, or between lines

- *At the Planck matter density.* Reducing $r_{\rm d}$ along the CMB line at $\Omega_{\rm m}h^{2}=0.143$ "would quickly move the values of $r_{\rm d}$ and $H_0$ out of the purple band, creating a tension with BAO" (arXiv:2010.04158) [src: main text, inline, discussion of Fig. 1].
- *At a higher matter density.* CMB peaks, BAO and SH0ES meet only at $\Omega_{\rm m}h^{2}\approx 0.167$ [src: main text, inline, discussion of Fig. 1]. So high a value, "unless one supplements the reduction in $r_{\rm d}$ by yet another modification of the model", raises $S_8$ and disagrees with DES and KiDS; the primordial amplitude and tilt are taken to have "similar best fit values in all modified recombination models" (arXiv:2010.04158) [src: main text, paragraphs around Fig. 2].
- *An intermediate case.* $\Omega_{\rm m}h^{2}=0.155$ (Model 2) fits BAO and the acoustic peaks (arXiv:2010.04158) [src: main text, inline, discussion of Fig. 2]; it is run with $h=0.71\pm0.01$, below the local value [src: Appendix C, inline (PDF v2)].
- *Status of the lensing leg.* It used DES with Pantheon supernovae, and KiDS, as published by 2020 (arXiv:2010.04158) [src: main text, discussion of Fig. 2]. `[der]` The BAO leg does not depend on it; the lensing leg must be redone with the lensing data in use today (`results.md#s8-and-growth`).

#### Step 4 — why ΛCDM itself cannot do it, and why late physics cannot fake a smaller horizon

- Within ΛCDM, a larger $\omega_{\rm m}$ lowers the horizon by $\delta r_{\rm s}^{\star}/r_{\rm s}^{\star}\approx-\nicefrac{{1}}{{4}}\,\delta\omega_{\rm m}/\omega_{\rm m}$, against one half without radiation. It lowers the distance $D_{\!A}^{\star}$ "by too much", $\omega_\Lambda$ must go down to compensate, and $H_0$ falls (arXiv:1908.03663) [src: Sect. III, inline].
- Suppose instead that ΛCDM holds until recombination and late physics has misled the inference of $\omega_{\rm m}$ (a misled baryon density is excluded at once: it would have to be nearly doubled, against the primordial abundances). Knox & Millea take three post-recombination effects in turn. Integrated Sachs–Wolfe: polarisation has none, yet EE and TE spectra also give a horizon larger than the distance ladder does, a result they take from Aylor et al. Lensing: the reconstructed power spectrum already constrains it strongly. Projection: "there is no change to the angular-diameter distance that can bring down $r_{\rm s}^{\star}$ (by increasing $\omega_{\rm m}$) and keep both $\theta_{\rm s}^{\star}$ and $\theta_{\rm s}^{\rm EQ}$ within acceptable ranges for the data" (arXiv:1908.03663) [src: Sect. IV.B.1 (PDF v2)] <!-- eq: notation -->. They view the first two as "exceedingly unlikely solutions" [src: same place].
- The third point rests on the scale of matter–radiation equality, $k_{\rm s}^{\rm EQ}\equiv 1/r_{\rm s}^{\rm EQ}\simeq\sqrt{3}\rho_{\rm m}\sqrt{\frac{16\pi G}{3\rho_{\rm rad}}}$ (arXiv:1908.03663) [src: Eq. 5], where $\rho_{\rm m}$ and $\rho_{\rm rad}$ are the densities of today if they scale as matter and radiation from equality on; it assumes ΛCDM before equality. It is proportional to $\omega_{\rm m}$, and Planck fixes its projection, $\ell_{\rm s}^{\rm EQ}\simeq 223$ [src: Sect. IV.B.1, inline (PDF v2)]. A 7% shorter horizon obtained in this way moves it by an amount "not reconcilable with the CMB power spectra determinations" [src: same place, text after Eq. 5].
- The conclusion is worded as a likelihood: "it is highly likely that it would include departures from the standard cosmological model prior to recombination" (arXiv:1908.03663) [src: Sect. IV.B.1, last paragraph (PDF v2)].

### Part B — the calibration argument and the larger matter density
<!-- key: part-b-the-calibration-argument-and-the-larger -->

#### Step 5 — the redshift diagram, not one number

- Bernal et al. 2016 reconstruct H(z) with a spline from BAO and supernovae, with a smooth expansion, a flat Universe, standard candles and a standard ruler, and let $r_s$ and $H_0$ float: the data fix their product (arXiv:1607.05617) [src: Sects. 4 and 5]. With BAO, the local $H_0$ and an early-Universe prior on $r_s$, the reconstruction accelerates sharply at z < 0.2, but once supernovae are included the shape cannot deviate significantly from that of ΛCDM: "Thus a phantom dark energy is not favoured by the data" [src: Sect. 5, text around Fig. 8; Sect. 6 (PDF v2)].
- Tiwari et al. 2026 write the same point without an expansion history. With η(z) the ratio of $d_L$ to $(1+z)^2d_A$, the combination $M_{B}+5\log_{10}\!\left[\frac{r_{d}}{\mathrm{Mpc}}\,\eta(z)\right]$ (arXiv:2607.08654) [src: Eq. 5, left-hand side] equals a function of uncalibrated data only, the apparent magnitudes and the BAO angles [src: Eq. 5, right-hand side, and text after it]. The left-hand side holds the two calibrations and η. For constant η the data fix one number, $\mathcal{A}=M_{B}+5\log_{10}\!\left[\frac{r_{d}}{\mathrm{Mpc}}\,\eta\right],$ [src: Eq. 6].
- With $\mathcal{M}$ the intercept of the low-redshift supernova diagram, $\mathcal{M}=M_{B}-5\log_{10}\!\left(\frac{H_{0}}{\mathrm{km\,s^{-1}\,Mpc^{-1}}}\right),$ (arXiv:2607.08654) [src: Eq. 8], the two combine into $\frac{H_{0}}{\mathrm{km\,s^{-1}\,Mpc^{-1}}}=\frac{1}{\eta\,(r_{d}/\mathrm{Mpc})}\,10^{(\mathcal{A}-\mathcal{M})/5}.$ [src: Eq. 9]. H(z) does not appear: "with fixed $r_{\rm d}$ and standard distance duality, modifications confined to the late-time expansion history cannot resolve the Hubble tension" [src: Sect. II, paragraph on Fig. 1 after Eq. 7], a point they cite to their Ref. [9]. The authors credit the $r_{\rm d}$–$M_B$ form to their Ref. [16] and a sound-horizon form to their Ref. [9] [src: Sect. II, first paragraph]. <!-- num: not a value -->
- The remaining freedom is then $\frac{\delta H_{0}}{H_{0}}=-\frac{\delta\eta}{\eta}\,.$ (arXiv:2607.08654) [src: Eq. 12], at fixed $r_{\rm d}$, $\mathcal{A}$ and $\mathcal{M}$.

#### Step 6 — from the calibration to a larger $\omega_m$

- $\Omega_m$ is fixed by the shape of the late expansion, whichever calibrator is used; the calibrator then fixes $\Omega_mh^2$. A SH0ES calibration therefore implies a larger $\omega_m$ than Planck gives under ΛCDM (arXiv:2407.18292) [src: Sect. II.A (PDF v1)]. This "is not a by-product of invoking early time new physics to resolve the tension. Rather, it is a requirement from the fact that the product of $\Omega_mh^2$ is well constrained once late-time data are calibrated with SH0ES" [src: same place].
- *Assumption:* flat ΛCDM at late times, tested with DESI first-year BAO and Pantheon+. Replacing Pantheon+ by DESY5 or Union3 "would push $\Omega_m$ (and $\omega_m$) to larger values, making the problem stressed in this paper even stronger" (arXiv:2407.18292) [src: Sect. II.A, footnote 7 (PDF v1)].
- *The use for model building.* Early dark energy can raise $\omega_m$ in step with $h^2$ and keep $\Omega_m$; in the paper's fits this degeneracy "is not perfect", and does not bring the tension "below the ∼ 3 − 3.5σ level", a statement it takes from its Refs. [25, 54] (arXiv:2407.18292) [src: Sect. II.B (PDF v1)]. A varying electron mass forces a lower $\Omega_m$, against BAO and supernovae if ΛCDM holds at late times; with $w_0w_a$ and curvature both free, a non-zero curvature compensates it [src: Sects. II.B and II.D (PDF v1)]. Numbers in `formalism.md#degeneracy-directions`.
- *A second reading of the same gap.* Zhou et al. 2026 note that a rescaled horizon, α in their notation, cancels in every ratio of BAO distances, so that within ΛCDM it cannot change the $\Omega_m$ which BAO infer: $\Delta\Omega_{m}(\text{BAO},\text{SN})\big|_{w=-1}\approx 0.037\quad\forall\;\alpha.$ (arXiv:2606.12822) [src: Eq. 5]. Freeing a smooth w(z) does not help in their analysis, since the two data sets ask for opposite deformations [src: Sect. III.A, text around Eq. 6 (PDF v1)]; they leave out perturbation-level effects, sharp features and calibration systematics [src: Sect. VII.D (PDF v1)]. With DES-SN5YR in place of Pantheon+ the gap is 0.035 [src: Sect. VII.A (PDF v1)]. `[der]` This is a statement on the disagreement between DESI DR2 and the supernova samples, separate from the calibration.

### Part C — late physics at fixed acoustic angle
<!-- key: part-c-late-physics-at-fixed-acoustic-angle -->

#### Step 7 — the shape wall

- *The quantity.* At fixed $\theta_s$ and fixed horizon, δH₀/H₀ equals δI/I (`formalism.md#degeneracy-directions`). The integral is cut at the last data point: $I_{<}\equiv\int_{0}^{z_{\max}}\,\frac{dz}{E(z)}\,,\qquad I_{>}\equiv\int_{z_{\max}}^{z_{\star}}\,\frac{dz}{E(z)}\,,$ (arXiv:2607.21244) [src: Eq. 9], and $\frac{\delta I}{I^{\text{fid}}}=\frac{\delta I_{<}+\delta I_{>}}{I^{\text{fid}}}=f_{<}\frac{\delta I_{<}}{I_{<}^{\text{fid}}}+f_{>}\frac{\delta I_{>}}{I_{>}^{\text{fid}}}\,,$ [src: Eq. 10], with weights equal to the fiducial fractions of the integral. The fiducial model is flat ΛCDM with $\Omega_m=0.31$ [src: Sect. III.B, text around Eqs. 15 and 16 (PDF v3)].
- *The measured part.* 1/E(z) is reconstructed with Gaussian processes (squared-exponential kernel) from supernovae without calibrators; BAO enter as $D_M$ and $D_H$ with the common amplitude $r_dh$ marginalised, so that they too carry shape only. Pantheon+ covers 0.01 < z < 2.26; DESY5-Dovekie 0.1 < z < 1.13, with 197 historical supernovae at 0.025 < z < 0.1; Union3 0.05 < z < 2.26; DESI DR2 0.510 < z < 2.330, without the averaged point at z = 0.295 (arXiv:2607.21244) [src: Sects. III.A and III.B (PDF v3)].
- *The part that is not measured* is more than half of the integral: 58% for the combinations with DESI. It is estimated from chains of ΛCDM and of wCDM on Pantheon+ and DESI; the authors stress that these are "model-guided estimates", not nonparametric bounds (arXiv:2607.21244) [src: Sect. III.B, inline; Sect. V (PDF v3)].
- *The two final numbers do not differ only by the model.* The "conservative" one uses ΛCDM and "disregards the central value" of the unmeasured part, keeping only its width. The "maximally permissive" one uses wCDM and keeps the non-zero central value. In the conservative case the two contributions are added linearly, "assuming that both can simultaneously saturate their respective upper limits" (arXiv:2607.21244) [src: Sect. V; caption of Table II (PDF v3)].
- *At the lowest redshifts*, where BAO give no normalisation in this reconstruction (the averaged point is left out), supernovae below z = 0.51 alone allow at 95% at most 0.80% for the part of the integral they cover, in the least constraining sample (arXiv:2607.21244) [src: Sect. V, inline (PDF v3)].
- *With early physics as well*, the wall limits the late contribution, and the early one, $(\delta H_{0}/H_{0})_{\text{early}}=-\delta r_{s}^{\star}/r_{s}^{\star}$, is added to it (arXiv:2607.21244) [src: Sect. II, inline, last paragraph].
- *Listed caveats:* a smooth expansion history, spatial flatness ("It is plausible that introducing non-zero spatial curvature could weaken some of our constraints"), distance duality, and the model-guided tail (arXiv:2607.21244) [src: Sect. V].

#### Step 8 — the response functions

- *Setting* (Heisenberg et al. 2022). A small deformation δH(z) of ΛCDM, to first order, zero for z > 300. The CMB is reduced to two numbers, $\theta_*$ and the shift parameter $R_*$, on the argument that "in order not to be directly excluded, any reasonable ΛCDM extension must keep" them "approximately fixed"; the authors say that a definite test "must resort to a Boltzmann code" (arXiv:2202.01202) [src: Sect. III, text after Eq. 19b]. <!-- eq: notation -->
- The variations are $\frac{\Delta\theta_{*}}{\theta_{*}}=\frac{\Delta r_{\text{s}}^{*}}{r_{\text{s}}^{*}}-\frac{\Delta d_{A}^{*}}{d_{A}^{*}}\ ,$ and $\frac{\Delta R_{*}}{R_{*}}=\frac{\Delta d_{A}^{*}}{d_{A}^{*}}+\frac{\delta\omega_{m}}{2\omega_{m}}\ .$ (arXiv:2202.01202) [src: Eqs. 19a and 19b]. Setting both to zero gives two linear equations for δh and δω_m [src: Eqs. 20a and 20b], solved as integrals of δH/H with response functions [src: Eqs. 21a to 22c].
- The response of $\omega_m$ is "very close to zero in the whole range 0<z<300", so that it is "completely justified to keep $\omega_m$ fixed" for late modifications, and then $\frac{\delta h}{h}\simeq-\frac{1}{I^{*}_{d_{A}}}\int^{\infty}_{0}\frac{\text{d}x_{z}}{1+x_{z}}R^{*}_{d_{A}}\frac{\delta H}{H}\ .$ (arXiv:2202.01202) [src: Eq. 25], where $I^*_{d_A}$ and $R^*_{d_A}$ are the responses of the distance to last scattering to $h$ and to δH.
- The response of $h$ is strictly negative, so a larger $h$ needs δH < 0 at some redshift, hence, "in the context of dark energy models", w(z) < −1 for some z (arXiv:2202.01202) [src: Sect. III, text after Eq. 24].
- *What it does not use:* BAO. `[der]` The argument therefore gives the sign that a late solution must have, not whether data allow it; Steps 5 and 7 supply the second.

#### Step 9 — the same machinery for the supernova magnitude

- For given parameters, the best-fit magnitude of the Pantheon sample shifts by $\Delta M=-5\frac{\delta h}{h}-\frac{5}{\sum_{ij}(C^{-1})_{ij}}\sum_{ij}\frac{(C^{-1})_{ij}\Delta d_{L}(z_{j})}{d_{L}(z_{j})}\ ,$ with $C$ the supernova covariance (arXiv:2202.01202) [src: Eq. 55]. Its response changes sign at low redshift: "models that rely on modifications at very low redshift may increase the Hubble constant without actually decreasing M" [src: Sect. V, text after Eq. 56].

### Part D — the $M_B$ prior against the $H_0$ prior
<!-- key: part-d-the-mb-prior-against-the-h0-prior -->

#### Step 10 — what each prior contains

- SH0ES first calibrates $M_B$ with anchors and Cepheids, then fits supernovae at 0.023 ≤ z ≤ 0.15 with a cosmographic expansion at $q_0=-0.55$, $j_0=1$ (arXiv:2101.08641) [src: Sect. 3, items 1 and 2]. A prior on $H_0$ replaces both steps by one number: "all information on the shape of the SN magnitude-redshift relation is lost" (Efstathiou 2021, arXiv:2103.08723) [src: Sect. 3, second paragraph].
- The magnitude depends on the light-curve calibration, so the SH0ES value can only be used with the sample SH0ES used (Supercal). For another sample, Camarena & Marra "demarginalize" the final $H_0$, repeating the second step with that sample's supernovae in the same redshift range (arXiv:2101.08641) [src: Sect. 3, paragraphs after Eq. 9 (PDF v3)].
- *Marginalised form.* With $S_0$, $S_1$, $S_2$ the sums over the inverse supernova covariance of Eq. 18, the prior adds $\chi^{2}_{\rm loc}=\frac{\left(S_{1}/S_{0}-M_{B}^{\rm R21}\right)^{2}}{S_{0}^{-1}+\sigma_{M_{B}^{\rm R21}}^{2}}\,.$ (arXiv:2101.08641) [src: Eq. 22 (PDF v3)] to the χ² marginalised over $M_B$ [src: Eq. 21 (PDF v3)].

#### Step 11 — what changes in practice

- *A sudden transition* ("hockey-stick" dark energy, w = −1 above $z_t$, then a linear change to $w_x$ at z = 0; prior 0.01 ≤ $z_t$ ≤ 0.1). With the $H_0$ prior the best fit reaches 72.5 km/s/Mpc and beats wCDM by Δχ² = −10.7, while its $M_B$ is 4.9σ from the calibration, "and this information is not included in the total χ²". With the $M_B$ prior the same model gives 69.3 km/s/Mpc and is worse than wCDM by 3.5 (CMB, BAO and Pantheon) (arXiv:2101.08641) [src: Table 3 and Sect. 5].
- *A smooth model.* For wCDM the change of prior has a "minimal" impact [src: Sect. 5, discussion of Figs. 5 and 6]. <!-- num: not a value -->
- *A flexible history.* With free transition amplitude, redshift and width, Pantheon, BAO and a Planck $r_{\rm d}$ allow $H_0=70.5\pm3.6$ km/s/Mpc, with a tail to high values from transitions below z ≈ 0.05; the SH0ES-like value stays at 67.73 ± 0.97 km/s/Mpc (Table 1; the text prints 67.75 ± 1.01) (arXiv:2103.08723) [src: Sect. 2, Table 1 and text after Eq. 10b]. "As long as the Planck value of $r_{\rm d}$ is correct and the relations of Eq. (4) apply, modifications to the expansion history at late times cannot explain the SH0ES data" [src: Sect. 2, last paragraph]; Eq. 4 is the flat, duality-respecting relation between the distances and H(z).
- *The cosmographic step.* Freeing $q_0$ moves the local value to 74.30 ± 1.45 km/s/Mpc with $q_0=-0.91\pm0.22$ (Supercal supernovae; uninformative prior on $q_0$) and shows "basically no correlation" between $M_B$ and $q_0$ (arXiv:2101.08641) [src: Sect. 3.1 and Table 2].
- *Double counting.* Even a prior on M double-counts when it is added to all Pantheon+ supernovae above z = 0.01, since those at 0.01 < z < 0.15 already entered the SH0ES result. Bansal & Huterer use the full PantheonPlus+SH0ES likelihood instead, and compare it in an appendix with a prior whose enlarged error is taken from Camarena & Marra (arXiv:2602.06293) [src: Appendix A, text around Eq. A1].

### Part E — changing the supernova sample
<!-- key: part-e-changing-the-supernova-sample -->

#### Step 12 — late solutions remain possible in one sample

- Nájera et al. 2026 fit a fourth-order expansion in $1-a$ to DES-Dovekie supernovae and DESI DR2 BAO, with $r_{\rm d}$ from the CMB "assuming standard physics before recombination". With DES supernovae only (0.073 < z < 1.14) $H_0$ comes out high; with the 197 legacy supernovae (0.025 < z < 0.087) it is low (values below) (arXiv:2610.23657) [src: Sect. 6, introduction and items 1 and 2].
- *Three hedges of their own.* The DES-only value extrapolates below z = 0.073 and depends on the polynomial order; averaged over orders two to six it is only 1.56σ above the CMB value; and in ΛCDM mocks the fourth-order fit overestimates $H_0$ "by ≈ 1σ" (arXiv:2610.23657) [src: Sect. 5.2, second paragraph].
- *The calibration does not improve.* Even without the legacy supernovae, the magnitude −19.38 of the DES supernovae is 4.2–4.3σ from SH0ES, given the CMB prior on $r_{\rm d}$: "a new manifestation of the Hubble tension that a late-time solution cannot remove by itself" (arXiv:2610.23657) [src: Sect. 6, item 5].
- *The opposite reading of the same catalogue.* Popovic & Sullivan 2026 use a sample that includes the legacy supernovae and find 66.82 ± 0.74 km/s/Mpc; known systematics move this by less than 0.1 km/s/Mpc, and reaching the local value would need a drift of the magnitudes dμ/dz of about 0.2 mag, which would push a flat-ΛCDM fit to $\Omega_M=0.23$, "10σ discrepant with other cosmological probes" (arXiv:2602.12822) [src: abstract; Table 1; Sect. 5]. In the body, that drift brings the fit only to 71.08 km/s/Mpc, "and a strongly-disfavoured fit" [src: Sect. 4.2]. Nájera et al. answer that this last step "pre-supposes ΛCDM at late times", that the polynomial in z does not converge over the range used, and that the exclusion "holds only if the legacy SNIa are accurate" (arXiv:2610.23657) [src: Sect. 5.5, second and third paragraphs]. `[der]` The two papers leave the question open.

## Variants and what they cost
<!-- key: variants-and-what-they-cost -->

The second column names the assumption given up, in the words of this file `[der]`; the third gives what the cited paper says.

| Way out | Assumption given up | What the paper says it costs | Source |
|---|---|---|---|
| Early physics that only lowers the horizon | standard $r_{\rm d}$ | tension with BAO at low $\Omega_{\rm m}h^{2}$, with lensing (DES, KiDS as of 2020) at high; "extra tensions are avoided" in some models "by supplementing the reduction" with "additional exotic physics" | arXiv:2010.04158 [src: main text, discussion of Fig. 3] <!-- num: not a value --> |
| Early physics with late freedom (varying $m_e$ with $w_0w_a$ and curvature) | ΛCDM after recombination too | residual tension ∼ 1.1σ ($Q_{\rm DMAP}$: root of the χ² difference with and without SH0ES; Planck, DESI first-year BAO, Pantheon+), at the cost of curvature $\Omega_k=-0.0114\pm 0.0031$ | arXiv:2407.18292 [src: Sect. II.D, text around Eq. 3, and Table III (PDF v1)] |
| Smooth late expansion with fast wiggles in H(z) | few degrees of freedom; smoothness over the BAO bins | scalar Horndeski model: Δχ² of 13.0, of which 8.3 from the local $H_0$ itself, for 19.8 more effective degrees of freedom; the wiggles "might invalidate assumptions made in the reduction of BOSS data" | Raveri, as reported by Knox & Millea, arXiv:1908.03663 [src: Sect. IV.A.1 (PDF v2)] |
| Transition in H(z) at z = 0.013 (illustrative choice) | smoothness at low redshift | Δχ² of −2 against ΛCDM: supernovae still set M | arXiv:2602.06293 [src: Sect. IV, second paragraph; Table I] |
| Step in the supernova magnitude at z ≈ 0.013 | one magnitude for calibrators and Hubble flow | Δχ² ≃ −40 with two more parameters; "it effectively simply removes the SH0ES measurements from the data"; $H_0$ returns to about 67 km/s/Mpc | arXiv:2602.06293 [src: Sect. IV] |
| Step at z ≈ 0.15 in both H and M | both of the above, mildly | Δχ² ≃ −16; limited by the DESI point near z ∼ 0.3 | arXiv:2602.06293 [src: Appendix C] |
| Non-minimally coupled scalar field | constant gravitational coupling, and a supernova magnitude that does not follow it; "albeit fine-tuned" | Δχ² of −27 with a magnitude tied to the coupling by a phenomenological law, only ≃ −10 without it; $H_0$ about 72 km/s/Mpc | arXiv:2602.06293 [src: Sects. I and VI; Table III] |
| Constant violation of distance duality | $d_L=(1+z)^2d_A$ | without a SH0ES prior the magnitude becomes −19.21 ± 0.23, 0.2σ from SH0ES; "mathematically equivalent to altering the calibration"; $H_0$ stays at 68.00 ± 0.41 km/s/Mpc with the prior | Teixeira et al. 2025, arXiv:2504.10464 [src: Sects. III.A and IV.A; Tables II and III (PDF v1)] <!-- eq: notation --> |
| Power-law violation below z = 0.9 with $w_0w_a$ | duality and a cosmological constant | $H_0=72.77\pm0.91$ km/s/Mpc with constant phantom w near −1.155 (Planck 2018, DESI first-year BAO, PantheonPlus, SH0ES prior) | arXiv:2504.10464 [src: Sect. V.B (PDF v1)] |
| Any violation of duality | photon conservation or reciprocity | must reach 8–10%; "strongly constrained by existing observations" | arXiv:2607.08654 [src: Sect. II, text after Eq. 12; Sect. III, first paragraph] |
| Physics at z ≪ 0.01 | that the local value is the global one | lowers the local $H_0$ instead of raising the other; "not constrained by our analysis" | arXiv:2607.21244 [src: Sect. V] |
| Local calibration (fifth force on Cepheids) | standard Cepheid physics | does not affect the time-delay measurement of 2019 | Desmond et al., as reported in arXiv:1908.03663 [src: Sect. IV.A.3 (PDF v2)] <!-- num: not a value --> |
| Doubting one supernova catalogue | homogeneous low-redshift supernovae | leaves $M_B$ in 4.2–4.3σ tension | arXiv:2610.23657 [src: Sect. 6, item 5] |

- *Phenomenological tests of the whole chain.* Imposing a shorter $r_{\rm d}$ (prior giving 136.8 ± 0.2 Mpc) on DESI DR2 BAO, BBN and Pantheon+, without CMB anisotropies, moves $H_0$ from $66.75^{+2.3}_{-1.37}$ to $72.93^{+0.67}_{-0.65}$ km/s/Mpc, lowers $\Omega_m$ to $0.271^{+0.005}_{-0.006}$, and raises the BAO χ² from 8.69 to 10.79 in a $w_0w_a$ background (Adi 2025, arXiv:2509.12331) [src: Table I]. The author leaves the CMB out because a shorter horizon without a model "will not be consistent when considering CMB data" [src: Sect. II].

## Numbers
<!-- key: numbers -->

| Quantity | Value | Assumptions | Source | Place read |
|---|---|---|---|---|
| Sound horizon from the local ladder, 2016 | 136.8 ± 4.0 Mpc | spline H(z), flat; BAO, supernovae, local $H_0=73.1\pm1.8$ in the joint fit; 2.6σ from Planck 2015 ΛCDM | arXiv:1607.05617 | Table 4 and Sect. 5 (PDF v2); the text of Sect. 5 prints 136.7 ± 4.1 |
| $c/(r_{\rm s}^{\rm drag}H_0)$ from BAO and supernovae | 29.54 ± 0.406 | BOSS and Pantheon; H(z) spline with five points; zero mean curvature | arXiv:1908.03663 | Sect. III, inline |
| $\mathcal{A}$ at η = 1 | −8.61 ± 0.02, against −8.404 ± 0.021 for Planck $r_{\rm d}$ with SH0ES $M_B$: 7.0σ | Pantheon+ (Gaussian process to BAO redshifts) and DESI DR2 | arXiv:2607.08654 | Sect. II, text after Eq. 7 |
| $H_0$ at η = 1 | 66.6 ± 0.7 km/s/Mpc | $r_{\rm d}=147.0\pm0.3$ Mpc; $\mathcal{M}=-28.5636\pm 0.0088$ | arXiv:2607.08654 | Eq. 11 |
| Reciprocity parameter, redshift average | 0.990 ± 0.008 | BAO and cosmic chronometers, $r_{\rm d}=147\pm0.3$ Mpc; violation in the transverse distance only | arXiv:2607.08654 | Sect. III, inline |
| δH₀/H₀ from the measured part, 95% | 0.63% (Pantheon+), 0.38% (DESY5-Dovekie), 0.80% (Union3), each with DESI DR2 | z < 2.33, Gaussian process, flat, duality | arXiv:2607.21244 | Table I (PDF v3) |
| δH₀/H₀ in total, 95% | 2.07% (conservative); 3.67% (maximally permissive) | see Step 7; Pantheon+ and DESI DR2 | arXiv:2607.21244 | Table II (PDF v3) |
| Residual tension at the permissive limit | ≈ 4.3σ | against H0DN | arXiv:2607.21244 | Sect. V |
| Effective $M_B$ priors | −19.2421 ± 0.0375 (Supercal); −19.2435 ± 0.0373 (Pantheon); −19.2389 ± 0.0336 (DES-SN3YR) | equivalent to $H_0=73.2\pm1.3$ km/s/Mpc | arXiv:2101.08641 | Table 1 |
| $M_B$ from the inverse ladder | −19.387 ± 0.021, against −19.214 ± 0.037 from Cepheids in the same paper | Pantheon, BAO, Planck $r_{\rm d}$, free late transition | arXiv:2103.08723 | Table 1 and Eq. 6 |
| $M_B$ prior for full Pantheon+ | −19.243 ± 0.032 | error enlarged to avoid double counting | arXiv:2602.06293 | Eq. A1 |
| $H_0$, DES supernovae only | 76.25 ± 2.87 km/s/Mpc; 74.77 ± 4.83 averaged over polynomial orders | DES-Dovekie, DESI DR2, CMB $r_{\rm d}$ | arXiv:2610.23657 | Sect. 6, item 1 |
| $H_0$, with legacy supernovae | 67.98 ± 0.69 km/s/Mpc; 71.03 ± 1.99 if their magnitude is free, with an offset 0.065 ± 0.039 mag | as above | arXiv:2610.23657 | Sect. 6, items 2 and 3 |
| Joint fit with a rescaled horizon | 70.3 ± 0.3 km/s/Mpc at a 0.8% shorter horizon, 3.2σ below SH0ES | ΛCDM at late times (w = −1), horizon ratio fixed at its optimum α = 0.992; DESI DR2, Planck plik_lite, Pantheon+ with the SH0ES $M_B$ prior | arXiv:2606.12822 | abstract; Sect. IV; Table II (PDF v1) |

## What goes wrong
<!-- key: what-goes-wrong -->

- Calling the shape wall "2%, nonparametric". Only the part below z = 2.33 is nonparametric; 58% of the integral is estimated within ΛCDM or wCDM, and the 2.07% also drops a non-zero central value (arXiv:2607.21244) [src: Sect. V; Table II (PDF v3)].
- Reading "late-time modifications cannot raise $H_0$". The paper says they cannot solve the tension "on their own" and may give "a subdominant contribution" (arXiv:2607.21244) [src: Sect. V, last paragraph].
- Quoting the response-function result as an exclusion by data: it uses two CMB numbers and no BAO (arXiv:2202.01202) [src: Sect. III]. <!-- num: not a value -->
- Quoting a high $H_0$ as success. In the DES-only fit, "agreement in $H_0$ alone does not establish a complete resolution of the tension", since the magnitude still disagrees (arXiv:2610.23657) [src: Sect. 5.2, last paragraph]. <!-- num: not a value -->
- Using the SH0ES $M_B$ with a supernova sample other than the one it was derived for (arXiv:2101.08641) [src: Sect. 3, paragraph after Eq. 9 (PDF v3)]. <!-- num: not a value -->
- Treating a constant violation of duality as evidence for new physics: it cannot be told from a calibration shift, whereas a redshift-dependent one can (arXiv:2607.08654) [src: Sect. II, text after Eq. 4]. <!-- num: not a value -->
- Reading "seven hints" as seven proofs. Vagnozzi 2023 calls them hints that early physics alone is not enough, and prefaces his own scenario with "With the caveat that what follows is my opinion" (arXiv:2308.16628) [src: Sect. III]. His second hint restates the argument of Part A (arXiv:2010.04158) [src: Sect. II.B of arXiv:2308.16628]. <!-- num: not a value -->
- Printed slips to correct before copying. Knox & Millea print the comoving angular diameter distance as (1+z) times the luminosity distance, where a division is meant `[der]` (arXiv:1908.03663) [src: Sect. IV.A.2 (PDF v2)]; they print the shift of the equality multipole as plus three times that of the horizon, although their own two relations give a minus sign `[der]` [src: Sect. IV.B.1, text after Eq. 5 (PDF v2)]; they name $H_0$ as the single parameter that controls both $r_{\rm s}^\star$ and $H_0$, where $\omega_{\rm m}$ is meant `[der]` [src: Sect. V.A (PDF v2)]; and they speak of "reducing" the drag redshift by ending the drag epoch at a higher photon temperature, which is a larger redshift `[der]` [src: Sect. V.C, text after Eq. 6 (PDF v2)]. <!-- num: not a value -->
- Jedamzik et al. write in Appendix A that new physics "reduces" $z_\star$ to shorten the horizon; an earlier recombination, at larger $z_\star$, is needed `[der]` (arXiv:2010.04158) [src: Appendix A, paragraph after Eq. A2 (PDF v2)]. <!-- num: not a value -->
- Their prior on $h$ for Model 3 is printed 0.735 ± 0.14 (arXiv:2010.04158) [src: Appendix C, last sentence (PDF v2)].
- `[der]` That error is much wider than the SH0ES error quoted in the same paper, and is probably a slip. <!-- num: not a value -->

## Reading list
<!-- key: reading-list -->

- Origin of the argument: Bernal et al. 2016, arXiv:1607.05617 (two anchors, spline ladder); Aylor et al. 2018, arXiv:1811.00537, which argues that a change of the cosmological model, if one is needed, "is likely to be important in the two decades of scale factor evolution prior to recombination" [src: abstract].
- The survey of ways out: Knox & Millea 2019, arXiv:1908.03663, Sects. IV and V.
- The horizon alone: Jedamzik et al. 2020, arXiv:2010.04158, with Appendix A; Poulin et al. 2024, arXiv:2407.18292, for the matter density.
- The $M_B$ prior: Camarena & Marra 2021, arXiv:2101.08641; Efstathiou 2021, arXiv:2103.08723. Earlier, Benevento et al. 2020 showed that with the SH0ES calibration transferred to Pantheon supernovae, late transitions reach only 69.17 ± 1.09 km/s/Mpc (arXiv:2002.11707) [src: abstract].
- Late physics: Heisenberg et al. 2022, arXiv:2202.01202, and its companion arXiv:2201.11623; Sabogal et al. 2026, arXiv:2607.21244; Bansal & Huterer 2026, arXiv:2602.06293.
- Distance duality: Teixeira et al. 2025, arXiv:2504.10464; Tiwari et al. 2026, arXiv:2607.08654.
- The critique from the supernova side: Nájera et al. 2026, arXiv:2610.23657, against Popovic & Sullivan 2026, arXiv:2602.12822.
- Early and late together: Zhou et al. 2026, arXiv:2606.12822; Adi 2025, arXiv:2509.12331; Vagnozzi 2023, arXiv:2308.16628.

## Not verified
<!-- key: not-verified -->

- Heisenberg et al., arXiv:2201.11623: abstract only; the derivation above is that of arXiv:2202.01202.
- Raveri's reconstruction and the fifth-force proposal were read only as Knox & Millea report them; Refs. [9] and [16] of arXiv:2607.08654, and Refs. [25, 54] of arXiv:2407.18292, were not opened. <!-- num: not a value -->
- Claims of a mid-redshift solution with generalised age parameterisations (Jia et al. 2026, arXiv:2608.28260) and the negative result of a similar parameterisation (Ling & Wang 2026, arXiv:2610.30961) were read in abstract only: the first finds that the tension "could be alleviated (or even resolved)" [src: abstract of arXiv:2608.28260], the second that its version "does not raise $H_0$ significantly enough" [src: abstract of arXiv:2610.30961].
- Whether the shape wall changes when curvature is free: no calculation was found in this search (2026-12-23).
- A version of the $M_B$ prior for DES-Dovekie or for the merged supernova sample of 2026 (Camilleri et al., arXiv:2609.05053, seen in abstract only) was not looked for.
