# Models of relativistic cosmology

Scope: model cards for inhomogeneous exact solutions used as cosmological models (LTB void models, Szekeres and Swiss-cheese models), backreaction-driven ("timescape", averaged) cosmologies, and the weak-field and fully relativistic schemes used to simulate structure formation.

Snapshot: 2026-12-10

## Inhomogeneous exact-solution models
<!-- key: inhomogeneous-exact-solution-models -->

### LTB giant-void models (Λ = 0) as an alternative to dark energy
<!-- key: ltb-giant-void-models-lambda-0-as-an -->
- **Defining equations:** the LTB metric and evolution equation with $\Lambda=0$ (`references/formalism.md`, Inhomogeneous exact solutions; arXiv:1102.1449, Eqs. 15–16), with the observer near the centre of a large underdensity; García-Bellido & Haugbølle "propose two concrete LTB models describing a local void in which the only arbitrary functions are the radial dependence of the matter density Omega_M and the Hubble expansion rate H" (arXiv:0802.1523) [src: abstract].
- **Parameters:** "4 or 5 independent parameters" in the García-Bellido & Haugbølle models (arXiv:0802.1523) [src: abstract]; the bang-time function, often set constant (arXiv:1108.2222) [src: abstract].
- **Predictions:** the apparent acceleration "may alternatively be explained by the effects of a giant underdense void if we relax the assumption of homogeneity on large scales" (arXiv:1108.2222) [src: abstract]; a first-order kSZ signal: violations of the Copernican principle at Gpc scale "will inevitably cause a first order anisotropic kinetic Sunyaev Zel'dovich (kSZ) effect" (arXiv:1009.3967) [src: abstract].
- **Consistency:** in 2008, "all observations can be accommodated within 1 sigma", with best-fit $\chi^2$ "very close to that of the LCDM model" (arXiv:0802.1523) [src: abstract]; Bolejko et al. argue that a central-observer LT model "must be, in our view, only considered as an intermediate model where the angular inhomogeneities have been smoothed around the observer" (arXiv:1102.1449) [src: Sect. 10, second paragraph].
- **Observational status:** excluded as an explanation of dark energy in the cited analyses: "If large scale radial inhomogeneities have amplitude large enough to explain the "dark energy" phenomena, the induced kSZ power spectrum will be much larger than the ACT/SPT upper limit. This single test confirms the Copernican principle and rules out the adiabatic void model as a viable alternative to dark energy" (Zhang & Stebbins 2010, arXiv:1009.3967) [src: abstract]; with a free bang time, "it is not enough to simultaneously explain the supernovae observations, the small-angle CMB, the local Hubble rate, and the kSZ effect", which "effectively rules out simple LTB models as an explanation of dark energy" (Bull, Clifton & Ferreira 2011, arXiv:1108.2222) [src: abstract].
- **Status date:** 2026-12-10

### ΛLTB local-void and weak-inhomogeneity models
<!-- key: lambdaltb-local-void-and-weak-inhomogeneity -->
- **Defining equations:** LTB with $\Lambda\neq0$ (arXiv:1102.1449, Eqs. 15–16); Magklara et al. use "exact nonlinear, compensated density profiles with free depth, width, shell location and exterior matter density, keeping the observer at the symmetry centre" (arXiv:2611.12556) [src: abstract].
- **Parameters:** void profile (depth, width, shell, exterior density) (arXiv:2611.12556) [src: abstract]; Zhang & Zhang present "analytical expressions of the distance-redshift relation and the kSZ effect in a universe with weak CP violation" (arXiv:2610.05729) [src: abstract].
- **Predictions:** for an observer inside an underdensity, "gravitationally induced outflows and redshift can inflate the locally inferred recession scale $cz'$ despite having $H_0 = H_0^\mathrm{CMB}$"; previously published semi-analytic void models "predict a rapid convergence to CMB-consistent expansion for $z \gtrsim 0.2$" (Banik et al. 2026, arXiv:2602.03928) [src: abstract, inline]. "A cosmological constant $Λ$ in a universe weakly violating the cosmological principle (CP) can mimic a dynamical dark energy (DDE) in a FRW universe" (arXiv:2610.05729) [src: abstract, inline].
- **Consistency:** "In the local approximation, common LTB ruler evolution shifts angular and transverse three-dimensional BAO together and cannot by itself explain their discrepancy" (arXiv:2611.12556) [src: abstract]; reply: none found.
- **Observational status:** for the KBC void, "when the existence of the KBC LLV is fully accounted for, this tension is reduced from $3.4σ$ to $2.75σ$", with kSZ constraints "fully compatible" (Hoscheit & Barger 2018, arXiv:1801.01890) [src: abstract, inline]. With DESI DR2 BAO and DES-Dovekie supernovae, "Conditional on evaluating BAO predictions at effective redshifts, LTB improves the full-sample $χ^2$ by 8.5 with three additional parameters", but "The full-sample gain occurs in at least 7% of simulated flat-$Λ$CDM data sets and does not establish an inhomogeneity detection" (Magklara & Perivolaropoulos 2026, arXiv:2611.12556) [src: abstract, inline]. With DESI DR2, Planck and any of four supernova compilations, the data "show no preference over DDE or $Λ$LTB"; adding kSZ "rules out a large portion of the CP violation parameter space", but "the existence of a $\sim 300$ Mpc$/h$ region with $\sim 10\%$ matter density excess is still allowed by the current data" (Zhang & Zhang 2026, arXiv:2610.05729) [src: abstract, inline].
- **Status date:** 2026-12-10

### Szekeres and Swiss-cheese models
<!-- key: szekeres-and-swiss-cheese-models -->
- **Defining equations:** the Szekeres metric (arXiv:1102.1449, Eqs. 1–6; `references/formalism.md`); in the Szekeres Swiss-cheese model of Bolejko & Célérier, "we match the Szekeres inhomogeneity (holes) to the Friedmann background (cheese)" (arXiv:1005.2584) [src: Sect. II.3, first paragraph].
- **Parameters:** for the axially symmetric Szekeres model proposed as a model of the local universe, "three metric functions to be fitted to data between the observer and the transition to homogeneity", expanded in Chebyshev polynomials truncated "after the second order terms", leaving "nine constant parameters: six for the metric functions, plus the observer's location and the cosmological constant" (Célérier 2026, arXiv:2604.16160) [src: abstract].
- **Predictions:** for supernova dimming in Szekeres Swiss cheese, "one cannot fully explain the dimming of the supernovae using small scale ~50 Mpc inhomogeneities. To fit successfully the data we need structures of order of 500 Mpc size or larger. However, this result might be an artifact due to the use of axial light rays in axially symmetric models" (Bolejko & Célérier 2010, arXiv:1005.2584) [src: abstract].
- **Consistency:** none found in this run.
- **Observational status:** no fit to data read in this run; arXiv:2604.16160 gives "the proper ingredients needed to implement the data fitting to the model in the future" [src: abstract].
- **Status date:** 2026-12-10

## Backreaction and averaged models
<!-- key: backreaction-and-averaged-models -->

### Timescape cosmology
<!-- key: timescape-cosmology -->
- **Defining equations:** not read in this run; see "Not verified". Seifert et al. describe it as follows: "Timescape, while statistically homogeneous and isotropic, departs from average Friedmann-Lemaître-Robertson-Walker evolution, and replaces dark energy by kinetic gravitational energy and its gradients" (arXiv:2412.15143) [src: abstract].
- **Parameters:** not read in this run.
- **Predictions:** `[der]` a distance–redshift relation different from ΛCDM's, which Seifert et al. compare with ΛCDM on the Pantheon+ supernovae (arXiv:2412.15143) [src: abstract].
- **Consistency:** timescape "invokes backreaction of inhomogeneities" (arXiv:2412.15143) [src: abstract]; Green & Wald prove that, "within our framework, if the matter stress-energy tensor satisfies the weak energy condition", small-scale inhomogeneities can only add a traceless effective stress-energy, so that "nonlinear effects produced by small scale inhomogeneities cannot mimic the effects of dark energy" (arXiv:1011.4920) [src: abstract]; reply: Buchert et al. 2015 argue that "It is therefore incorrect to infer that Green and Wald have proven a general result that addresses the essential physical questions of backreaction in cosmology" (arXiv:1505.07800) [src: abstract]. No paper criticising the 2024 supernova analysis itself was read in this run.
- **Observational status:** "When considering the entire Pantheon+ sample, we find very strong evidence ($\ln B> 5$) in favour of timescape over $Λ$CDM", and "even restricting the sample to redshifts beyond any conventional scale of statistical homogeneity, $z > 0.075$, timescape is preferred over $Λ$CDM with $\ln B> 1$", using "the Tripp equation for supernova standardisation alone" (Seifert et al. 2024, arXiv:2412.15143) [src: abstract]. The supernova data are in cosmoskill `cosmo-supernovae`.
- **Status date:** 2026-12-10

### Buchert scaling cosmologies
<!-- key: buchert-scaling-cosmologies -->
- **Defining equations:** the Buchert equations (`references/formalism.md`, Averaging and backreaction) with "coupled scaling solutions in which the kinematical backreaction and averaged spatial curvature evolve with scaling index $n$" (Davari & Appleby 2026, arXiv:2612.05125) [src: abstract].
- **Parameters:** the scaling index $n$; "(I) does not recover the $n=-2$ open-FLRW geometric limit, whereas (II) and (III) recover the corresponding FLRW redshift and distance relations" (arXiv:2612.05125) [src: abstract]. <!-- num: not a value -->
- **Predictions:** redshift and distances depend on the light-propagation prescription: "(I) the evolving-curvature template metric of Larena et al. (2009); (II) a curvature-matched template metric; and (III) the statistical-homogeneity prescription of Rasanen (2009)" (arXiv:2612.05125) [src: abstract].
- **Consistency:** "current constraints on scaling cosmologies are sensitive at the level of their statistical uncertainties to how the averaged dynamics are mapped onto the light cone" (arXiv:2612.05125) [src: abstract]; reply: none found.
- **Observational status:** from cosmic chronometers, PantheonPlus and angular BAO, "$n=-0.68\pm0.26$ (I), $n=-0.65\pm0.27$ (II), and $n=-0.36\pm0.35$ (III). Thus, $n=0$ is disfavoured at $2.4$--$2.6σ$ in the template prescriptions but is consistent with the statistical-homogeneity result. All three yield minimum $χ^2$ values comparable to those of flat $Λ$CDM"; "As a conditional consistency test using compressed DESI DR2 BAO, the inferred matter fractions differ from the principal combination by $4.1σ$ and $2.6σ$ for (I) and (II), respectively, while remaining consistent under (III)" (Davari & Appleby 2026, arXiv:2612.05125) [src: abstract].
- **Status date:** 2026-12-10

## Relativistic simulation schemes
<!-- key: relativistic-simulation-schemes -->

These cards are schemes for computing structure formation in general relativity, not models of new physics; their "observational status" is their validation as the cited paper states it.

### Weak-field relativistic N-body in Poisson gauge (gevolution)
<!-- key: weak-field-relativistic-n-body-in-poisson-gauge -->
- **Defining equations:** metric ansatz $\mathrm{d}s^{2}=g_{\mu\nu}\mathrm{d}x^{\mu}\mathrm{d}x^{\nu}=a^{2}(\tau)\left[-\left(1+2\Psi\right)\mathrm{d}\tau^{2}-2B_{i}\mathrm{d}x^{i}\mathrm{d}\tau+\left(1-2\Phi\right)\delta_{ij}\mathrm{d}x^{i}\mathrm{d}x^{j}+h_{ij}\mathrm{d}x^{i}\mathrm{d}x^{j}\right]\,,$ (arXiv:1604.06065) [src: Sect. 2, Eq. 2.1 (PDF v2)], with a weak-field expansion of the Einstein equations and particles on geodesics [src: abstract].
- **Parameters:** all six metric degrees of freedom are computed [src: abstract]. <!-- num: not a value -->
- **Predictions:** gravitational slip from neutrino shear stress (arXiv:1604.06065) [src: abstract]; gravitomagnetism, which "produces frame-dragging, the leading-order post-Newtonian effect", is the test case of the code comparison (arXiv:2003.08014) [src: abstract].
- **Consistency:** validated "by considering the Schwarzschild solution and, in the Newtonian limit, by comparing with the Newtonian N-body codes Gadget-2 and RAMSES" (arXiv:1604.06065) [src: abstract]; it cannot treat strong fields, a notion that "is actually gauge dependent" [src: Sect. 1, footnote 1].
- **Observational status:** in the shearing-dust comparison, "a sample of these codes produce consistent results beyond the Newtonian regime" (arXiv:2003.08014) [src: abstract]; version 2.0 is GPU-accelerated and public (arXiv:2607.17929) [src: abstract].
- **Status date:** 2026-12-10

### Constrained ADM N-body with AMR (GRAMSES)
<!-- key: constrained-adm-n-body-with-amr-gramses -->
- **Defining equations:** ADM formalism with constant-mean-curvature and minimum-distortion gauges, ten elliptic equations and three hyperbolic ones (Barrera-Hinojosa & Li 2019, arXiv:1905.08890) [src: abstract]. <!-- num: not a value -->
- **Parameters:** "The current version of GRAMSES" drops the tensor modes by "the conformal flatness approximation" [src: abstract].
- **Predictions:** intended for "the detailed behaviour of spacetime inside virialised cosmic structures" and "the impact of backreaction effects on the cosmic expansion" (arXiv:1905.08890) [src: abstract].
- **Consistency:** none found in this run.
- **Observational status:** took part in the code comparison of arXiv:2003.08014, per the review (arXiv:2409.01939) [src: Sect. 5.1].
- **Status date:** 2026-12-10

### Full numerical relativity with a dust fluid (BSSN, Einstein Toolkit)
<!-- key: full-numerical-relativity-with-a-dust-fluid -->
- **Defining equations:** ADM split (arXiv:2409.01939, Eq. 20); Giblin, Mertens & Starkman use "the Baumgarte-Shapiro-Shibata-Nakamura (BSSN) formalism of numerical relativity in synchronous gauge" (arXiv:1511.01105) [src: abstract]; Bentivegna & Bruni model "a universe filled with an inhomogeneous pressureless fluid" (arXiv:1511.05124) [src: abstract].
- **Parameters:** grid resolution and initial data; Macpherson et al. simulate "cosmological scales ranging from $k\sim 10^{-2}~\mathrm{Mpc}^{-1}$ to $k\sim 1~\mathrm{Mpc}^{-1}$" "Due to limited resolution" (arXiv:2409.01939) [src: Sect. 5.1, inline].
- **Predictions:** backreaction, local curvature and expansion variations (`references/results.md`).
- **Consistency:** the gevolution authors write that approaches "based on a fluid description of the matter sources" "are expected to break down at the nonlinear scale", where trajectories of mass elements cross (arXiv:1604.06065) [src: Sect. 1, fifth paragraph].
- **Observational status:** "agreement to within one part in 10^3 between the numerical relativity solution and the linear solution for density, velocity and metric perturbations in the Hubble flow over a factor of ~350 change in scale factor" (arXiv:1611.05447) [src: abstract].
- **Status date:** 2026-12-10

### Newtonian N-body read in the N-body gauge
<!-- key: newtonian-n-body-read-in-the-n-body-gauge -->
- **Defining equations:** Newtonian simulation coordinates identified with the relativistic $N$-body gauge (Fidler et al. 2015, arXiv:1505.04756) [src: abstract].
- **Parameters:** none beyond the Newtonian simulation.
- **Predictions:** "all first-order relativistic contributions (in the absence of radiation)" (arXiv:1505.04756) [src: abstract]; positions in conformal Newtonian gauge and observable coordinates by the formulas of Chisari & Zaldarriaga (arXiv:1101.3555) [src: abstract].
- **Consistency:** first order only; beyond it, the comparison of East et al., "for cold matter with various magnitude initial inhomogeneities on scales comparable to the Hubble horizon", finds that GR and Newtonian results "only notably differ in regions where the weak gravity assumption breaks down" (arXiv:1711.06681) [src: abstract].
- **Observational status:** not a model with data constraints.
- **Status date:** 2026-12-10

## Not verified
<!-- key: not-verified -->

- The defining equations and parameters of the timescape model (Wiltshire) were not read in this run.
