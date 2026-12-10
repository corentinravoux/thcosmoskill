# Open questions in relativistic cosmology

Scope: live debates, unresolved calculations, forecasts (labelled) and stale claims in relativistic effects, lensing beyond Born, backreaction, inhomogeneous models and relativistic simulations.

Snapshot: 2026-12-10

## Is backreaction significant?
<!-- key: is-backreaction-significant -->

- **Green and Wald:** "We prove that, within our framework, if the matter stress-energy tensor satisfies the weak energy condition" the only effect of small-scale inhomogeneities is a traceless effective stress-energy; "In particular, nonlinear effects produced by small scale inhomogeneities cannot mimic the effects of dark energy" (arXiv:1011.4920) [src: abstract].
- **Buchert et al. 2015:** "Is there proof that backreaction of inhomogeneities is irrelevant in cosmology?" — "No"; they argue that the two-dimensional example "differs from the actual problem in important respects, and it assumes what is to be proven", that "the proof of the trace-free property of backreaction is unphysical and the theorem about it fails to be a mathematically general statement", that "the scheme that underlies the trace-free theorem does not involve averaging and therefore does not capture crucial non-local effects", and that "their arguments are to a large extent coordinate-dependent" (arXiv:1505.07800) [src: abstract].
- **Reply:** Green & Wald "respond to the criticisms of a recent paper of Buchert et al. [arXiv:1505.07800]" (arXiv:1506.06452) [src: abstract]; the content of the reply was not read in this run.
- **Within the Buchert framework:** whether backreaction "could explain cosmological observations without the introduction of dark energy or modified gravity" is the possibility Buchert & Räsänen review while "highlighting open questions" (arXiv:1112.5335) [src: abstract]; Kolb et al. leave the answer to "a fully non-perturbative approach" (arXiv:astro-ph/0506534) [src: abstract].
- **Data:** with "the Tripp equation for supernova standardisation alone", "When considering the entire Pantheon+ sample", Seifert et al. "find very strong evidence ($\ln B> 5$) in favour of timescape over $Λ$CDM", and for $z > 0.075$ only "$\ln B> 1$" (arXiv:2412.15143) [src: abstract]; for Buchert scaling solutions the inference depends on the light-cone prescription (arXiv:2612.05125) [src: abstract].
- `[der]` The full-GR simulations in `references/results.md` (Numerical relativity) give the size of backreaction in their own set-ups only.

## Local inhomogeneity and the Hubble tension
<!-- key: local-inhomogeneity-and-the-hubble-tension -->

- **For:** Banik et al. 2026 examine "if a large local void can explain the Hubble tension and its appearance only at low $z$", summarising "evidence suggestive of a local underdensity from multi-wavelength galaxy number counts" (arXiv:2602.03928) [src: abstract]; Hoscheit & Barger find the KBC void compatible with low-redshift supernovae and kSZ (arXiv:1801.01890) [src: abstract].
- **Against or undecided:** in a ΛLTB fit, "DESI rejects the specific deep profile preferred without it", and the full-sample gain "occurs in at least 7% of simulated flat-$Λ$CDM data sets and does not establish an inhomogeneity detection" (arXiv:2611.12556) [src: abstract]. The measured void and $H_0$ values belong to cosmoskill `cosmo-distance-ladder-h0` and `cosmo-tensions-anomalies`.
- **What decides:** Banik et al. list "improved mapping of the local density and velocity field, fits to galaxy distance catalogues at the field level, kinematic Sunyaev-Zel'dovich constraints on coherent outflows, fast radio bursts, and the long-term prospect of redshift drift measurements" (arXiv:2602.03928) [src: abstract].

## Relativistic effects as probes
<!-- key: relativistic-effects-as-probes -->

- **Detection status.** A relativistic dipole is reported at "$4.17σ_{\rm JK}$" in DESI DR1 at $0.10<z<0.30$ (arXiv:2612.09545) [src: abstract]; Bonvin, Hui & Gaztañaga warn that lensing and evolution, "generally considered 'Newtonian'", "represent a contaminant in the search for general relativistic corrections" (arXiv:1309.1321) [src: abstract].
- **Relativistic effects versus primordial non-Gaussianity.** **Forecast**: neglecting GR effects "can bias $f_{\rm NL}$ constraints at the $1$-$3σ$ level for Euclid and SPHEREx" (arXiv:2607.06697) [src: abstract]; the low-redshift Doppler term "generally mimics the effect of the local type primordial non-Gaussianity with the effective nonlinearity parameter $f_{\rm NL}^{\rm eff}$ of a few" (arXiv:1602.03186) [src: abstract]; in the bispectrum, "In a primordial Gaussian universe", "These relativistic projection effects, if ignored in the analysis of observations, could be mistaken for primordial non-Gaussianity" (arXiv:1610.03351) [src: abstract].
- **What decides:** multi-tracer analyses, which "substantially improve the measurability of the Doppler term" (arXiv:2607.06697) [src: abstract]; estimators that are optimal beyond the plane-parallel limit (arXiv:2607.05513) [src: abstract]; and light-cone statistics without mode mixing (arXiv:2605.29806) [src: abstract].
- **Redshift drift as a probe of inhomogeneity.** In gevolution, inhomogeneity-induced fluctuations "can in extreme cases be of the same order as the cosmic signal for $z\lesssim0.15$" (arXiv:2505.04731) [src: abstract].

## Numerical relativity and the accuracy of Newtonian simulations
<!-- key: numerical-relativity-and-the-accuracy-of -->

- **How Newtonian is structure formation?** Full-GR fluid and Newtonian N-body calculations agree "even well into the nonlinear regime" for the cases of East et al., "cold matter with various magnitude initial inhomogeneities on scales comparable to the Hubble horizon" (arXiv:1711.06681) [src: abstract]; Macpherson et al. find global backreaction "of order $10^{-8}$" "under our assumptions", while calling their results "preliminary" (arXiv:1807.01711) [src: abstract]. The open side: Buchert & Räsänen argue that "If backreaction is substantial, then current Newtonian simulations (as well as Newtonian analytical studies) are inapplicable in circumstances where deviations of the intrinsic curvature are important" (arXiv:1112.5335) [src: Sect. 2.5]. Resolution and the fluid approximation limit the full-GR side (arXiv:2409.01939, Sect. 5.1; arXiv:1604.06065, Sect. 1).
- **Can inhomogeneities mimic evolving dark energy for some observers?** One of 20 synthetic observers infers DESI-like parameters at 2σ in a simplified set-up (arXiv:2606.05479) [src: abstract]; the sample is described by its authors as "our small sample" and "our limited sample size" [src: abstract].

## Stale claims and misconceptions
<!-- key: stale-claims-and-misconceptions -->
- "Inhomogeneous models are an alternative to FLRW." Bolejko, Célérier & Krasiński: "In fact, they are not an alternative, but an exact perturbation of the latter" (arXiv:1102.1449) [src: abstract].
- "A giant local void can replace dark energy." Ruled out by the kSZ effect "as a viable alternative to dark energy" for the adiabatic void model (arXiv:1009.3967) [src: abstract] and, with free bang time, for "simple LTB models" (arXiv:1108.2222) [src: abstract]. Smaller local voids as a cause of the $H_0$ tension are a separate, live question (above).
- "Relativistic corrections only matter near the horizon." In the bispectrum, "relativistic corrections can be non-negligible at smaller scales than in the case of the power spectrum" (arXiv:1610.03351) [src: abstract]; at low redshift the velocity-dependent magnification is "important, especially for redshifts z < 1" (arXiv:0810.0180) [src: abstract].
- "Newtonian N-body simulations miss relativistic effects at first order." If the Newtonian coordinates are identified with those of the $N$-body gauge, "a conventional Newtonian $N$-body simulation includes all first-order relativistic contributions (in the absence of radiation)" (arXiv:1505.04756) [src: abstract].

- "Lensing biases the area of constant-redshift surfaces and the mean flux density by an amount of order $\langle κ^2 \rangle$, a new non-Newtonian effect." Kaiser & Peacock 2015 find the area perturbation "roughly a part-in-a-million effect", the $\langle κ^2 \rangle$ bias applying to non-linear functions of the magnification such as $\langle D\rangle$, and answer that "Claims for large bias in area or flux density of sources appear to have resulted from misinterpretation of such effects: they do not represent a new non-Newtonian effect, nor do they invalidate standard cosmological analyses" (arXiv:1503.08506) [src: abstract]; ray tracing finds that "the change in area of surfaces of constant cosmic time is compatible with zero" and that the biases on other distance measures "can reach slightly less than $1\%$ at high redshift" and "are well understood" (arXiv:2012.07802) [src: abstract].

## Not verified
<!-- key: not-verified -->

- The content of Green & Wald's reply (arXiv:1506.06452) and any published critique of the timescape supernova analysis (arXiv:2412.15143) were not read in this run.
