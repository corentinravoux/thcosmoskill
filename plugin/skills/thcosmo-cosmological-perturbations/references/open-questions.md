# Open questions on cosmological perturbations

Scope: live debates, unresolved calculations, and stale claims in relativistic perturbation theory.

Snapshot: 2026-11-20

## Large-scale white noise at second order
<!-- key: large-scale-white-noise-at-second-order -->

- **Claim.** Barenboim, Ireland & Stebbins (arXiv:2511.13866) argue that non-linearities make unresolved small-scale dynamics act as a white-noise contribution to large-scale dynamics, which dominates the largest-scale power "in cases where the power spectrum is sub-Poissonian on large scales", "no matter the amplitude of the inhomogeneities"; for a near Harrison–Zel'dovich spectrum, "the non-observation of white noise on the Hubble scale precludes the extrapolation of this power law below the comoving 1 pc scale" [src: abstract, inline]. A companion paper adds a white-noise term $k_\mathrm{BH}/k$ to the primordial spectrum in CLASS and finds $k_\mathrm{BH} \leq 1.80 \times 10^{-13}~\mathrm{Mpc}^{-1}$ at 99 % confidence, implying a cutoff at $k_{\mathrm{cut}} \lesssim 3~\mathrm{pc}^{-1}$ or a running $α_s \lesssim -0.015$ (arXiv:2511.15803) [src: abstract, inline].
- **Reply.** Ireland (arXiv:2608.09897), a co-author of both papers, agrees that the "kurvature density variable Δρ does indeed develop LSWN at second order", but finds that it is not inherited as an infrared pole of the second-order comoving curvature perturbation $R_2$: the enhancement "was an artifact of using a linear Poisson equation to relate two genuinely second order quantities", and the constraint of arXiv:2511.15803 "and its implications for the small-scale primordial power spectrum are therefore invalid" [src: abstract].
- **State.** No further reply to arXiv:2608.09897 was found in this run.
- `[der]` The disagreement is over which second-order variable carries the white noise into observables; it is a gauge and variable question of the kind listed in `approximations.md`.

## Where the separate universe stops
<!-- key: where-the-separate-universe-stops -->

- Ultra-slow-roll transitions: the breakdown at the first transition is "well known"; Raveendran (arXiv:2506.23571) adds a breakdown for Π at the second transition, reads the curvature term of the extended δN formalism it cites as Artigas:2024ajh as a contribution of Π, and restricts "this modification of the local Hubble parameter" to a small and "strictly constant" first slow-roll parameter [src: abstract]. Ahmadi & Ahmadi (arXiv:2602.00902) propose gradient-corrected δN [src: abstract].
- `[der]` No paper read here compares the two prescriptions.
- Non-minimal coupling: the lower bounds derived in the Jordan frame are compared with those of "the classically equivalent Einstein frame description", for a Higgs-like toy model in the large-field limit (arXiv:2609.34788) [src: abstract]; the abstract does not say whether the bounds agree.
- Anisotropic backgrounds: for linear superhorizon perturbations of Bianchi I with a scalar coupled to a U(1) gauge field, the separate universe extends with an extra intrinsic-curvature contribution and a "nonlinear extension of the formalism" is discussed (arXiv:2607.11814) [src: abstract].
- `[der]` What would decide: explicit comparisons of δN with linear and second-order perturbation theory through the transitions.
- The loop-level question of whether ζ stays conserved through them belongs to `thcosmo-primordial-correlators` (Inomata, arXiv:2606.28247, for the decoupling limit) [src: abstract].

## Gauge of second-order observables
<!-- key: gauge-of-second-order-observables -->

- Second-order tensors: with the TT gauge at first order the second-order tensor "would be gauge invariant", the TT gauge existing under a vacuum condition (arXiv:2509.26159) [src: abstract]; the scalar-induced-wave debate, its resolution for radiation domination and the missing second-order description of the detector are in `thcosmo-cosmological-gravitational-waves`.
- Detector-side definition of the second-order strain: Domènech, Pi & Wang (arXiv:2512.15704) compute the strain "as measured by geodesic observers that emit and receive electromagnetic signals" and say this settles "the debate on gauge ambiguities", the measured strain coinciding "with the transverse-traceless components in the Newton gauge" [src: abstract]. `[der]` No reply to it was found in this run; whether it closes the open item recorded in `thcosmo-cosmological-gravitational-waves` is for that skill to decide.
- What is gauge invariant at second order: a quantity is gauge invariant to order n "iff $T_{0}$ and all its perturbations of order lower than n are, in any gauge, either vanishing, or constant scalars, or a combination of Kronecker deltas with constant coefficients" (Bruni et al., arXiv:gr-qc/9609040) [src: Sect. 4.1, inline, text after Proposition 1].
- `[der]` In the papers read here, other second-order variables are made gauge invariant either on a fixed slicing, as the second-order ζ on uniform-density hypersurfaces (arXiv:astro-ph/0406398, Sect. 3.5, text after Eq. 134 (PDF v2)), or by Nakamura's decomposition, which rests on a conjecture he calls "almost correct" in the cosmological case "except for some special modes" (arXiv:1912.12805, Sect. II.E).
- Observers at second order: the light-cone formalism removes divergences at the observer position "in a completely model independent way" for the luminosity distance (arXiv:2510.25690) [src: abstract].
- `[der]` Whether this agrees with standard-gauge second-order distance calculations is not tested in the abstract read.
- Localized sources: Compère & Hoque (arXiv:2610.26623) obtain gauge-invariant multipoles without the non-local SVT projection [src: abstract]; their relation to the standard variables is given in that paper [src: abstract].

## Anisotropic backgrounds and the large-angle anomalies
<!-- key: anisotropic-backgrounds-and-the-large-angle -->

- **Claim.** Pereira, Pitrou & Uzan say the Bianchi I effects on perturbations "may be related to some anomalies of the cosmic microwave background anisotropies on large angular scales" (arXiv:0707.0736) [src: abstract]; Scholtens et al. motivate Bianchi models by "increasing challenges to the cosmological principle, based on new observations of e.g. supernovae and the cosmic bulk flow" (arXiv:2605.14970) [src: abstract].
- **Against.** Saadeh et al. find anisotropic expansion "strongly disfavoured, with odds of 121,000:1 against", with Planck temperature and polarisation and all Bianchi degrees of freedom (arXiv:1605.07178) [src: abstract, inline]; for the dipole-like directional variation of CMB parameters, the fully asymmetric Bianchi I metric "cannot account for the observed dipole-like anisotropy" (arXiv:2508.05185) [src: abstract].
- **Open.** Predictions on scales that violate the WKB condition in the shear-dominated era depend on "unknown initial conditions" (arXiv:0801.3596) [src: abstract]; `[der]` none of the papers read here computes a Bianchi V or other non-Bianchi-I CMB prediction against data, the toy Bianchi V spectrum of arXiv:2605.14970 being a simulation [src: abstract]. The anomalies themselves are in cosmoskill `cosmo-tensions-anomalies`.

## Unresolved or not computed here
<!-- key: unresolved-or-not-computed-here -->

- Isocurvature from a thermal inflaton: Laine & Procacci show that isocurvature vanishes outside the horizon for their system, while stating that they do not succeed in offering "an intuitively clear physical phenomenon" behind it (arXiv:2607.06983) [src: Sect. 8.3, first paragraph].
- Dark-sector isocurvature transferred to the inflaton sector without direct interactions, if the dark sector "is radiation-like and constitutes a significant fraction of the energy density", and its use to discriminate freeze-in from freeze-out by future isocurvature measurements (arXiv:2510.21917) [src: abstract] (**forecast** in the sense of "can potentially discriminate").
- Ultralight-axion isocurvature: "Given the tensor bound, any primary CMB detection in these two lightest regimes would indicate a non-inflationary origin of the isocurvature modes or a breakdown of the standard frozen-field misalignment scenario" (arXiv:2608.07803) [src: abstract].

## Misconceptions and stale claims
<!-- key: misconceptions-and-stale-claims -->

- "The longitudinal gauge is the physical gauge": Malik & Wands write that "it may therefore appear that this gauge is somehow preferred", but "any unambiguous choice of time-slicing and threading can be used to define explicitly gauge-invariant perturbations" (arXiv:0809.4944) [src: Sect. 7.1.1].
- "ζ is always conserved outside the horizon": only for negligible non-adiabatic pressure and shear (Wands et al., arXiv:astro-ph/0003278, Eq. 18) or P(ρ) (arXiv:astro-ph/0411220) [src: abstract]; at "transitions to an ultra-slow-roll phase", "gradient interactions induce a significant non-conservation of the comoving curvature perturbation" (arXiv:2602.00902) [src: abstract].
- "δN equals the curvature perturbation in any sign convention": ζ = δN holds for Malik & Wands' sign of ζ (arXiv:0809.4944, Eq. 11.1); Lyth, Malik & Sasaki equate the e-fold difference from flat to uniform-density slicing with ψ on the final slice (arXiv:astro-ph/0411220, Sect. IV, Eq. 35), and denote ψ on uniform-density slices by −ζ (arXiv:astro-ph/0411220, Sect. III.A).
- `[der]` In their sign convention the e-fold difference is therefore minus their ζ.
- "Isocurvature modes are only CDM and baryon modes": two neutrino modes, density and velocity, complete the regular set (arXiv:astro-ph/9904231) [src: abstract].
- "The Hubble sphere is a horizon" and "galaxies receding faster than light cannot be seen": Davis & Lineweaver (arXiv:astro-ph/0310808) write that "The particle horizon, not the Hubble sphere, marks the size of our observable universe" and that "the Hubble sphere is not a horizon" except "when the expansion is exponential", as in de Sitter, during inflation "or in the asymptotic limit of eternally expanding FRW universes" [src: Sect. 3.3 and its footnote 5]; for $(\Omega_{\rm M},\Omega_{\Lambda})=(0.3,0.7)$ "all galaxies beyond a redshift of z=1.46 are receding faster than the speed of light" [src: Sect. 3.3, third paragraph, inline]. The Hubble sphere recedes "as long as the deceleration parameter $q=-\ddot{R}R/\dot{R}^{2}>-1$" [src: Sect. 3.3, footnote 2, inline]. From supernova apparent magnitudes they "observationally rule out the special relativistic Doppler interpretation of cosmological redshifts at a confidence level of 23 sigma" [src: abstract].
- "Synchronous-gauge growth outside the horizon is growth": the super-horizon δ are "strongly gauge-dependent" (arXiv:astro-ph/9506072) [src: Sect. 8].

