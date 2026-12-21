# Models of fundamental-theory cosmology

Scope: one card per construction or scenario, chosen by literature weight: string vacua and their uplifts, string inflation, string quintessence, quantum-cosmological initial states, holographic cosmology, and the alternatives to inflation; formalism in `formalism.md`, model-independent results and no-go theorems in `results.md`.

Snapshot: 2026-12-21

Inflation models without an ultraviolet embedding (Starobinsky, Higgs, α-attractors, monomials) have their cards in `thcosmo-inflation`. Observational verdicts on $n_s$ and $r$ are quoted here only where a paper read this session ties them to a string or alternative scenario.

## String vacua and de Sitter constructions
<!-- key: string-vacua-and-de-sitter-constructions -->

### KKLT (Kachru, Kallosh, Linde & Trivedi 2003)
<!-- key: kklt-kachru-kallosh-linde-trivedi-2003 -->
- **Defining equations:** $K=-3\ln[-i(\rho-\overline{\rho})]$ (arXiv:hep-th/0301240) [src: Eq. 11]; $W=W_{0}+Ae^{ia\rho}~.$ [src: Eq. 12]; uplift $\delta V={8D\over(\rm Im\,\rho)^{3}}$ [src: Eq. 16].
- **Parameters:** flux superpotential $W_0$ (tuned small), the instanton or gaugino-condensate coefficient A and exponent a, the uplift coefficient D, which depends on the number of anti-D3-branes and on the warp factor at the end of the throat (arXiv:hep-th/0301240) [src: Sect. III.A].
- **Predictions:** a supersymmetric AdS vacuum with all moduli fixed, which a small number of anti-D3-branes uplift to "a metastable de Sitter ground state"; the lifetime of these vacua "is much greater than the cosmological timescale of 10^10 years", and KKLT "prove, under certain conditions, that the lifetime of dS space in string theory will always be shorter than the recurrence time" (arXiv:hep-th/0301240) [src: abstract, inline]. With $W_0=-10^{-4}$, A = 1, a = 0.1 the AdS minimum is at $\sigma_{cr}\sim 113$ [src: Sect. II.C, inline], and $D=3\times10^{-9}$ uplifts it to a dS minimum close to zero [src: Sect. III.B, inline].
- **Consistency:**
  - The two-step procedure (integrate out complex-structure moduli and dilaton first) is consistent "when these fields have large supersymmetric masses, which is the generic situation", as Baumann & McAllister summarise their Ref. 365, but fails for $h^{1,2}_{-}=0$ (their Refs. 361, 362) (arXiv:1404.2601) [src: Sect. 3.3.3, inline].
  - Moritz, Retolaza & Westphal, from a 10D lift, "find that the simplest KKLT vacua with a single Kähler modulus stabilized by a gaugino condensate cannot be uplifted to de Sitter", the uplift flattening out into AdS vacua, while racetrack stabilisation "can avoid this issue" (arXiv:1707.08678) [src: abstract]. Reply: Kachru, Kim, McAllister & Zimet analyse the construction in ten-dimensional supergravity, "finding exact agreement with the four-dimensional effective theory" (arXiv:1908.04788) [src: abstract].
  - Sethi argues that flux backgrounds breaking supersymmetry below the Kaluza–Klein scale behave at weak coupling "generically" as "a rolling solution, not a static space-time", which "offers an explanation for why there appear to be many effective field theory models that seemingly evade the known no-go theorems" (arXiv:1709.03554) [src: abstract]; reply: none found.
  - Anti-brane uplift: Baumann & McAllister record that "the known, approximate solutions for p anti-D3-branes in a KS background are singular", a challenge they credit to their Ref. 427 (arXiv:1404.2601) [src: Sect. 3.4.2]. Lüst finds fully backreacted solutions for anti-D3-branes smeared over the tip "only if the number of antibranes does not exceed $g_s M^2 / 93$", a bound that "severely constrains KKLT-like de Sitter vacua in type IIB orientifold compactifications" (arXiv:2612.25294) [src: abstract]; reply: none found (paper of 2026-12-15).
- **Observational status:** not applicable; the explicit constructions are at leading order. McAllister et al. build type IIB compactifications that yield, "at leading order in the α′ and g_s expansions", de Sitter vacua of the KKLT form, with one anti-D3-brane in a Klebanov–Strassler throat and all moduli stabilised, and state that "Finding vacua that demonstrably survive subleading corrections, and in which the quantization conditions are completely understood, is an important open problem" (arXiv:2406.13751) [src: abstract, inline]. Compagnin et al. construct 1,159,086 candidate de Sitter vacua at the same order, with 't Hooft coupling "as large as $g_s M\approx 3.45$ in our examples", after cancelling a mod 2 flux-quantisation obstruction with compensator bundles on seven-branes (arXiv:2612.06295) [src: abstract, inline].
- **Status date:** 2026-12-21

### Large Volume Scenario (Balasubramanian, Berglund, Conlon & Quevedo 2005)
<!-- key: large-volume-scenario-balasubramanian-berglund -->
- **Defining equations:** $\alpha^{\prime}$-corrected Kähler potential $K=-2\ln\left[{\cal V}+\frac{\xi}{2g_{\rm s}^{3/2}}\right]\ ,\qquad\xi\equiv-\frac{\chi(X_{6})\zeta(3)}{2(2\pi)^{3}}\ ,$ (arXiv:1404.2601) [src: Eq. 3.100 (PDF v1)]; limit ${\cal{V}}\to\infty\ ,\quad{\rm with}\ \ a_{s}\tau_{s}=\ln{\cal V}\ .$ [src: Eq. 3.120 (PDF v1)]; Swiss-cheese volume ${\cal V}=\alpha\left(\tau_{b}^{3/2}-\sum_{r=1}^{N_{s}}\lambda_{r}(\tau_{s}^{r})^{3/2}\right)\ ,$ [src: Eq. 3.124 (PDF v1)].
- **Parameters:** $W_0$ of order unity, $\hat\xi>0$ (that is χ < 0), $h^{1,1}_{+}=N_s+N_b>1$ (arXiv:1404.2601) [src: Sect. 3.3.3, inline].
- **Predictions:** "Under general circumstances" there is a limit in which the potential "approaches zero from below, with an associated non-supersymmetric AdS minimum at exponentially large volume"; both this and its de Sitter uplift are tachyon-free, "for the class of vacua described in this paper" the gravitino mass is independent of the flux discretuum, and "The inclusion of α′ corrections plays a crucial role" (arXiv:hep-th/0502058) [src: abstract].
- **Consistency:** Baumann & McAllister list the necessary conditions ($\hat{\xi}>0$; $h^{1,1}_{+}>1$; $N_s\geq1$ Kähler moduli from blowups of points) and add that "for $N_{b}>1$, it is necessary that further corrections, beyond (3.119), render stable the $N_{b}-1$ flat directions"; in certain ensembles of supergravity theories "the probability of stability is exponentially small in $N_{b}$", whether this applies to LVS being "an important open question" (arXiv:1404.2601) [src: Sect. 3.3.3, inline]. T-brane uplift: Junghans finds that the string-frame volume is bounded by a topological number "often $\mathcal{O}(1)$ or smaller", which rules out controlled de Sitter vacua "in many models with $h^{1,1}=2$ if the non-perturbative superpotential is generated by D3-brane instantons", and concludes "that it is unlikely that the scenario of T-brane uplifting can be realized in string theory in a self-consistent manner" (arXiv:2609.35985) [src: abstract, inline]; reply: none found. <!-- num: not a value -->
- **Observational status:** not applicable.
- **Status date:** 2026-12-21

`[der]` KKLT and LVS differ as Baumann & McAllister list it: hierarchical cycle sizes in LVS, not in KKLT; $W_0$ exponentially small in KKLT and of order unity in LVS; supersymmetric AdS in KKLT, non-supersymmetric in LVS; "in both scenarios some form of 'uplifting' effect is required to achieve a de Sitter vacuum" (arXiv:1404.2601, Sect. 3.3.3). <!-- num: not a value -->

## String inflation
<!-- key: string-inflation -->

The equations of these classes are in `formalism.md`, section "String inflation". Baumann & McAllister conclude that "no model is completely successful on all points of the above checklist" (arXiv:1404.2601) [src: Sect. 4.6].

### Warped D3-brane inflation (KKLMMT)
<!-- key: warped-d3-brane-inflation-kklmmt -->
- **Defining equations:** D3-brane Kähler potential $K=-3\ln\Big[T+\bar{T}-\gamma k(z_{\alpha},\bar{z}_{\alpha})\Big]\equiv-2\ln{\cal{V}}\ ,$ (arXiv:1404.2601) [src: Eq. 4.20 (PDF v1)].
- **Parameters:** warping of the throat, position of the D3-brane, the volume-stabilising superpotential.
- **Predictions:** "At first sight a warped compactification geometry seems to produce a naturally flat inflaton potential" (Kachru et al., arXiv:hep-th/0308055) [src: abstract].
- **Consistency:** the volume stabilisation "typically modifies the inflaton potential and renders it too steep for inflation"; the authors "conclude that brane inflation models can only work if restrictive assumptions about the method of volume stabilization, the warping of the internal space, and the source of inflationary energy are satisfied", and "argue that this may not be a real problem, given the large range of available fluxes and background geometries in string theory" (arXiv:hep-th/0308055) [src: abstract].
- **Observational status:** not read this session.
- **Status date:** 2026-12-21

### Axion monodromy inflation
<!-- key: axion-monodromy-inflation -->
- **Defining equations:** ${\cal L}=-\frac{1}{2}(\partial\phi)^{2}-\mu^{4-p}\phi^{p}\ .$ (arXiv:1404.2601) [src: Eq. 5.162 (PDF v1)].
- **Parameters:** the power p, the scale μ; modulations of the potential (features) with an amplitude and a frequency.
- **Predictions:** a leading $\phi^{2/3}$ potential on Nil manifolds with "$n_s\approx 0.98$ and $r\approx 0.04$ with 60 e-foldings" (arXiv:0803.3085) [src: abstract, inline]; "in this broad class of models", a linear potential with "$r\approx 0.07$" (arXiv:0808.0706) [src: abstract, inline].
- **Consistency:** "approximate shift symmetries of the system naturally control corrections to the axion potential" and the mechanism "is compatible with moduli stabilization", according to McAllister, Silverstein & Westphal (arXiv:0808.0706) [src: abstract]. The weak gravity conjecture "explains why some apparently natural models of inflation resist an embedding in string theory" (arXiv:hep-th/0601001) [src: abstract]; the distance conjecture bounds the field range of an EFT with cutoff Λ (arXiv:2102.01111) [src: Eq. 6.4]. Reply: none read.
- **Observational status:** BICEP/Keck data up to the 2018 season, with WMAP and Planck maps, give $r_{0.05}<0.036$ at 95% confidence (arXiv:2110.00483) [src: abstract]. Oscillatory features: with Planck PR4, DESI DR2 BAO and Pantheon+, and with ACT and SPT added, Hannestad et al. "find no robust oscillatory feature in current data", with $A_\mathrm{osc} < 0.056$ and $A_\mathrm{osc} < 0.062$ (95%) for the two data sets (arXiv:2611.27265) [src: abstract].
- **Status date:** 2026-12-21

### Fibre inflation
<!-- key: fibre-inflation -->
- **Defining equations:** $V = V_0 (3-4 e^{-\hat\varphi/\sqrt{3}})$ (Cicoli, Burgess & Quevedo, arXiv:0808.0691) [src: abstract, inline].
- **Parameters:** the overall coefficient $V_0$; "for a broad class of vacua all adjustable parameters enter only through the overall coefficient $V_0$, and in particular do not enter into the slow-roll parameters" (arXiv:0808.0691) [src: abstract].
- **Predictions:** $r \simeq 6(n_s - 1)^2$; "In a simple reheating scenario a reheating temperature of $T_{rh}\simeq 10^{9}$ GeV gives $N_e\simeq 58$, corresponding to $n_s\simeq 0.970$ and $r\simeq 0.005$" (arXiv:0808.0691) [src: abstract, inline].
- **Consistency:** the model arises in type IIB compactifications "with large-volume moduli stabilisation" (arXiv:0808.0691) [src: abstract]; the LVS caveats of the card above apply `[der]`.
- **Observational status:** not read this session against post-2021 data.
- **Status date:** 2026-12-21

### DBI inflation
<!-- key: dbi-inflation -->
- **Defining equations:** in the strong-coupling limit of the field theory, the Dirac–Born–Infeld Lagrangian of a probe D3-brane moving toward the horizon of the AdS Poincaré patch (Silverstein & Tong, arXiv:hep-th/0310221) [src: abstract]; the action itself was not transcribed this session.
- **Parameters:** the warp factor of the throat and the potential.
- **Predictions:** slow-roll inflation "for a massive scalar at subPlanckian VEV without need for a flat potential (realizing a version of k-inflation in a microphysical framework)" (arXiv:hep-th/0310221) [src: abstract]; its non-Gaussianity belongs to `thcosmo-primordial-correlators`.
- **Consistency:** not read this session.
- **Observational status:** not read this session.
- **Status date:** 2026-12-21

## String quintessence
<!-- key: string-quintessence -->

### Single-field exponential quintessence from string asymptotics
<!-- key: single-field-exponential-quintessence-from -->
- **Defining equations:** $V=V_{0}\,e^{-\frac{\lambda}{M_{p}}\,\hat{\varphi}}\ ,\quad V_{0},\,\lambda>0\ ,$ (Andriot, arXiv:2603.25797) [src: Eq. 2.76].
- **Parameters:** the exponential rate λ; in Andriot's review (arXiv:2603.25797) the SdSC bound (2.77) gives $\lambda\geq\sqrt{2}$ in 4d asymptotics [src: Eq. 2.77 and Sect. 3]; Andriot considers "single field exponential models (2.76) for quintessence with $\lambda\geq\sqrt{2}$" [src: Sect. 2.4]. A compactification on a curved Einstein manifold, discussed in his Ref. 79, gives the rate $4\sqrt{2}/\sqrt{(d-2)(10-d)}$ in d dimensions, for 3 ≤ d ≤ 9, which "obeys, as expected, the SdSC bound" [src: Sect. 2.4].
- **Predictions:** (arXiv:2603.25797) late-time acceleration at the scalar-dominated fixed point if and only if $\text{Acceleration with }P_{\varphi}\quad\Leftrightarrow\quad\lambda<\sqrt{2}\ .$ [src: Eq. 3.15]; candidate realistic solutions with radiation, matter and dark-energy domination "only exist for a 'low' exponential rate", "namely $\lambda\lesssim\sqrt{3}$", and are thawing models with the field frozen during radiation–matter domination "(with $\Delta\varphi\leq 0.04\,M_{p}$)" and a sub-Planckian late displacement $\Delta\varphi\leq 1\,M_{p}$; for $\lambda>\sqrt{2}$ "their acceleration (today) is transient" [src: Sect. 3.3]. Asymptotic acceleration is realised in some stringy solutions "in the form of an eternal acceleration while $\ddot{a}\rightarrow 0$"; Andriot shows that the NCHC implies that in an expanding solution whose acceleration admits a finite limit, "this limit must be $\ddot{a}\rightarrow 0$" [src: Sect. 3.3].
- **Consistency:** asymptotic regimes are where the swampland bounds "can be better trusted" (arXiv:2603.25797) [src: Sect. 2.4]; "there are several loopholes" to the claim that the SdSC bound makes single-field exponential quintessence too steep, "in particular coupling to matter" [src: Sect. 2.4].
- **Observational status:** "Comparing to the latest observations however discards these solutions realised in string theory asymptotics, because lower λ are favored, i.e. flatter potentials", and standard quintessence ($w_{\varphi}\geq-1$) cannot fit the large phantom regime that appears in the same observations; a coupling to matter "can generate an effective phantom regime within a healthy model", with candidate solutions, "especially one with $\lambda=\sqrt{2}$, which provide a good fit of the data, including the phantom regime" (arXiv:2603.25797) [src: Sect. 3.3, inline]. The data sets behind "the latest observations" are named in Andriot's Sect. 3.2.3, not read here.
- **Status date:** 2026-12-21

### Dark dimension
<!-- key: dark-dimension -->
- **Defining equations:** not transcribed this session.
- **Parameters:** one extra dimension "of micron size", obtained from swampland principles combined with the smallness of Λ (Vafa, arXiv:2610.04909) [src: abstract].
- **Predictions:** KK graviton dark matter, neutrino masses tied to $Λ^{1/4}$, a QCD axion decay constant $f_a\sim Λ^{1/12}\sim 10^9-10^{10}$ GeV at the 5d Planck scale $M_5$, and "a concrete realization of an evolving dark sector", in which the evolution of the diameter of the dark dimension correlates the variation of dark energy with that of the dark-matter mass (arXiv:2610.04909) [src: abstract, inline].
- **Consistency:** not read this session.
- **Observational status:** according to Vafa, it fits "the recent DESI DR2 (+CMB+supernovae) data while avoiding the phantom crossing that the $w_0w_a$CDM parametrization would suggest—the apparent phantom behavior instead arises from the evolving dark matter mass", and "The fits suggest that the dark energy field sits in the interior of moduli space, near an unstable critical point" (arXiv:2610.04909) [src: abstract]; the fits are not by this review and were not read.
- **Status date:** 2026-12-21

## Quantum-cosmological initial states
<!-- key: quantum-cosmological-initial-states -->

### No-boundary (Hartle–Hawking) wave function
<!-- key: no-boundary-hartle-hawking-wave-function -->
- **Defining equations:** $\Psi(b,\chi)=\int_{\cal{C}}{\cal D}a{\cal D}\phi\,e^{-I_{E}(a,\phi)}\sim\sum e^{-I_{E}(b,\chi)}\;,$ with $\displaystyle a^{\prime}(0)=+1\,.$ (Lehners, arXiv:2303.08802) [src: Eqs. 106, 107]; in the path-integral form that "provides a unification of quantum gravity dynamics and initial conditions", $\displaystyle\Psi(\phi_{f})=\int_{\cal C}^{\phi_{f}}\,e^{\frac{i}{\hbar}S}\,.$ [src: Eq. 234], which Lehners credits to his Ref. 143.
- **Parameters:** the choice of integration contour ${\cal C}$ and of the lapse integration range; the potential.
- **Predictions:** Lehners lists the explanations that the no-boundary wave function "may offer", "in a 4-dimensional effective approach": a theory of probabilistic initial conditions; classicalisation that "requires the presence of a dynamical attractor, such as inflation or ekpyrosis"; resolution of the big-bang singularity, since "No-boundary instantons are finite and regular"; a spatially finite universe with positive average spatial curvature, which "might very well have been diluted to such an extent as not to be measurable today"; quantum fields initially in their vacua; and the rule that at nucleation "only scalar fields may have a non-zero energy density" (arXiv:2303.08802) [src: Sect. 4.3, items 1–9]. Smaller potential values are preferred (arXiv:2303.08802) [src: Sect. 3.2, text after Eq. 113].
- **Consistency:**
  - Inflation: "it is not yet clear whether the no-boundary wave function assigns high probabilities to long inflationary phases or not, or to which particular type of inflationary background", and whether near-flatness is explained "will require more work" (arXiv:2303.08802) [src: Sect. 4.3].
  - Lorentzian path integral: Feldbrugge, Lehners & Turok argue that the Lorentzian path integral "is a better starting point for quantum cosmology than the Euclidean version" and find, in a minisuperspace calculation with a positive cosmological constant and with no-boundary conditions, that "the dominant saddle contributes a semiclassical exponential factor which is precisely the inverse of the famous Hartle-Hawking result" (arXiv:1703.02076) [src: abstract]; in a follow-up they find "that primordial tensor (gravitational wave) fluctuations are unsuppressed" and "prove a general theorem to this effect, in a wide class of theories" (arXiv:1705.00192) [src: abstract]. Reply: Diaz Dorronsoro, Halliwell, Hartle, Hertog & Janssen show that "the standard no-boundary wave function has a natural expression in terms of a Lorentzian path integral with its contour defined by Picard-Lefschetz theory", the wave function being real and predicting "an ensemble of asymptotically classical, inflationary universes with nearly-Gaussian fluctuations and with a smooth semiclassical origin" (arXiv:1705.05340) [src: abstract].
  - Normalisation: Abdalla, Antonini, Bousso, Iliesiu, Levine & Shahbazi-Moghaddam compute with the gravitational path integral both the amplitude and "the norms by which its square is divided", and find that this "dramatically alters predictions: the probability for any closed universe is either nearly 1, or exactly 1" (arXiv:2602.02682) [src: abstract]. Reply: Freivogel, Fumagalli & Pierratos describe measurements of the non-orthogonal states by positive operator-valued measures and show, "Under certain reasonable assumptions", that the pretty good measurement "resolves this issue, reproducing the Hartle-Hawking result" (arXiv:2612.00161) [src: abstract].
- **Observational status:** no test read this session; the positive spatial curvature it implies may be unmeasurable today (arXiv:2303.08802, Sect. 4.3, item 6).
- **Status date:** 2026-12-21

### Tunnelling (Vilenkin) wave function
<!-- key: tunnelling-vilenkin-wave-function -->
- **Defining equations:** one of the two small-a WKB branches $\Psi\approx e^{\pm\frac{12\pi^{2}}{\hbar\Lambda}\left((1-\frac{a^{2}\Lambda}{3})^{3/2}-1\right)}\,.$ (arXiv:2303.08802) [src: Eq. 66]; which sign defines the tunnelling state was not read in a primary source this session.
- **Parameters:** not read in a primary source this session.
- **Predictions:** not read in a primary source this session.
- **Consistency:** Feldbrugge, Lehners & Turok group "Hartle and Hawking's no boundary proposal and Vilenkin's tunneling proposal" as theories of the beginning formulated as a semiclassical path integral, both subject to the obstruction they identify (arXiv:1705.00192) [src: abstract].
- **Observational status:** not read this session.
- **Status date:** 2026-12-21

## Loop quantum cosmology
<!-- key: loop-quantum-cosmology -->

### LQC with a pre-inflationary bounce
<!-- key: lqc-with-a-pre-inflationary-bounce -->
- **Defining equations:** effective Friedmann equation $\left[\frac{\dot{a}(t)}{{a(t)}}\right]^{2}=\frac{8\pi G}{3}\rho(t)\left[1-\frac{\rho(t)}{\rho_{\mathrm{max}}}\right],\qquad\rho(t)=\frac{C^{2}}{2a^{6}(t)},$ (arXiv:2612.10143) [src: Eq. 2]; primordial spectrum $\mathcal{P}_{\mathcal{R}}(k)\,=\,f(k)\,A_{s}\,\left(\frac{k}{k_{\star}}\right)^{n_{s}-1}\!\!\!,$ [src: Eq. 31].
- **Parameters:** (arXiv:2612.10143) the LQG area gap (fixing $\rho_{\rm max}\approx 0.41\,\rho_{\rm Pl}$) [src: Sect. 2.2, inline]; the initial state of perturbations at the bounce, which differs between LQC groups [src: Sect. 5.3, inline]; the inflaton potential.
- **Predictions:** Ashtekar et al. report that the evolution of sharply peaked Gaussian states leads to a bounce, the Hubble rate vanishing when the density reaches $\rho_{\rm max}$ [src: Sect. 2.2], a result also obtained numerically for homogeneous isotropic models with a scalar field by Ashtekar, Pawlowski & Singh, who solve the Hamiltonian constraint "to show that the big bang is replaced by a big bounce" (arXiv:gr-qc/0602086) [src: abstract]. Power suppression on large scales: with 2018 Planck data, the review's first approach gives $S_{1/2}$ "reduced to ∼14308", against ∼1209 observed and ∼42496 for the standard ansatz, so that "the difference from the observed value is reduced by a factor of 3 relative to standard inflation"; the lensing amplitude $A_L=1$, outside the 1σ contour for the standard ansatz, "is brought to within the 1σ contour in LQC" (arXiv:2612.10143) [src: Sect. 5.3]. "departure from (near-) scale invariance occurs also for tensor modes, and is a robust feature of LQC" [src: Sect. 5.3].
- **Consistency:** Bojowald, Diaz & Duque find current models "either be incompatible with a consistent space-time structure, or to have physical singularities", the latter "in spite of a non-zero scale factor in the isotropic background dynamics"; their new effective Friedmann equation gives "a bounce is obtained at sub-Planckian densities, preceded by a physical singularity at infinite scale factor that resembles a time-reversed big rip" (arXiv:2507.08116) [src: abstract]; reply: none found.
- **Observational status:** the review notes that "the status of the $A_L$-anomaly depends on the likelihood pipelines" and that "independent measurements such as those from ACT and SPT lensing are needed to settle the issue definitively" (arXiv:2612.10143) [src: Sect. 5.3]. Measured values of $A_L$ belong to cosmoskill `cosmo-cmb`.
- **Status date:** 2026-12-21

## Holographic cosmology
<!-- key: holographic-cosmology -->

### Holographic cosmology from a three-dimensional QFT (McFadden & Skenderis)
<!-- key: holographic-cosmology-from-a-three-dimensional -->
- **Defining equations:** cosmological observables "encoded in the correlation functions of a three-dimensional quantum field theory (QFT)" (arXiv:0907.5542) [src: abstract]; the dictionary was not transcribed this session.
- **Parameters:** "models containing only two parameters, N and a dimensionful coupling constant" (arXiv:0907.5542) [src: abstract].
- **Predictions:** a primordial spectrum different from a power law (arXiv:1607.04878) [src: abstract].
- **Consistency:** the non-perturbative regime: the dual QFT "becomes non-perturbative" for $l\lesssim 30$, and "Lattice simulations of 3d QFT's can provide non-perturbative predictions for large-angle statistics" (Afshordi et al., arXiv:1607.04878) [src: abstract].
- **Observational status:** against Planck data, "ΛCDM does a better job globally, while the holographic models provide a (marginally) better fit to data without very low multipoles (i.e. $l\lesssim 30$)"; "the data rules out the dual theory being Yang-Mills theory coupled to fermions only, but allows for Yang-Mills theory coupled to non-minimal scalars with quartic interactions" (arXiv:1607.04878) [src: abstract]. No later test was read this session.
- **Status date:** 2026-12-21

### Holographic constraints on the landscape (Bedroya & Steinhardt)
<!-- key: holographic-constraints-on-the-landscape -->
- **Defining equations:** not transcribed this session.
- **Parameters:** none; a set of consistency conditions on scalar potentials.
- **Predictions:** potentials "with extended plateaus, excessively steep or shallow asymptotics, certain zero crossings, and specific alignments of stable AdS minima in moduli space" are incompatible with a well-defined dual description; "requiring the validity of the effective theory in the future vacuum—a natural holographic criterion—automatically enforces the Trans-Planckian Censorship Conjecture (TCC) for classical cosmological solutions with positive potentials"; "Taken together, these constraints exclude the leading proposals to realize scale-separated AdS vacua and metastable de Sitter vacua in the string theory landscape such as DGKT and KKLT" (arXiv:2511.15784) [src: abstract].
- **Consistency:** the constraints include results obtained "making the standard assumption that the CFT dual to a stable AdS vacuum must be realized as a worldvolume theory of a brane in string theory" (arXiv:2511.15784) [src: abstract]; reply: none found.
- **Observational status:** not applicable.
- **Status date:** 2026-12-21

## Alternatives to inflation
<!-- key: alternatives-to-inflation -->

Brandenberger & Peter conclude that "Bouncing cosmologies still have a long way to go before they can be considered as sound as the inflationary paradigm", since inflationary models are self-consistent as an EFT coupled to Einstein gravity while bouncing models are not, and that "none of the bouncing cosmologies considered here are at the present time fully understood" (arXiv:1603.05834) [src: Sect. VI]. They also write that "the current observations cannot be interpreted as favoring inflation", the red tilt "is not a unique prediction of inflation" [src: Sect. VI].

### Matter bounce
<!-- key: matter-bounce -->
- **Defining equations:** $v_{k}(\eta)\,=\,c_{1}\eta^{2}+c_{2}\eta^{-1}\,,$ (arXiv:1603.05834) [src: Eq. 20], in a contracting phase with p = 0 followed by a non-singular bounce.
- **Parameters:** the bounce physics (which violates the NEC in GR with flat spatial sections) and the matter content; a component corresponding to the current dark energy (e.g. a small cosmological constant) gives "a slight red tilt", a result the review credits to its references [src: Sect. II.B].
- **Predictions:** scale-invariant scalar and tensor spectra, with "the tensor to scalar ratio before the bounce phase is predicted to be of order one"; "generically a large value of r is predicted" (arXiv:1603.05834) [src: Sect. IV.C]; $n_{\mathrm{t}}\,=\,(n_{\mathrm{s}}-1)\,,$ [src: Eq. 73].
- **Consistency:** NEC violation needs ghost condensates or similar fields, "with possibly many resulting instabilities" (arXiv:1603.05834) [src: Sect. VI]; during the bounce the scalar modes may be enhanced relative to the tensors, "studied in [131] in the case of a particular two field scenario" [src: Sect. IV.C].
- **Observational status:** "a simple matter bounce is in tension with the data", as the review puts it with respect to the absence of measurable non-Gaussianity or tensor modes (arXiv:1603.05834) [src: Sect. VI]. Status of the 2016 review; no later data comparison read.
- **Status date:** 2026-12-21

### Ekpyrotic (and cyclic) scenario
<!-- key: ekpyrotic-and-cyclic-scenario -->
- **Defining equations:** $V(\phi)\,=-|V_{0}|\exp\left(\sqrt{\frac{2}{p}}\frac{\phi}{m_{\mathrm{Pl}}}\right)$, $p\ll1$ (arXiv:1603.05834) [src: Eq. 35]; $(1+w)\,=\,\frac{2}{3\beta}$ [src: Eq. 36].
- **Parameters:** p (equivalently w ≫ 1); the bounce or brane collision; the entropy-field sector.
- **Predictions:** the original proposal produces the hot big bang "by the collision of a brane in the bulk space with a bounding orbifold plane", addresses the horizon, flatness and monopole problems and generates "a nearly scale-invariant spectrum of density perturbations without invoking superluminal expansion (inflation)", with "a strongly blue gravitational wave spectrum" as a distinguishing prediction (Khoury, Ovrut, Steinhardt & Turok, arXiv:hep-th/0103239) [src: abstract]. In Brandenberger & Peter's account the adiabatic scalar and tensor spectra keep their vacuum slope, so the observed scalars "must hence be due to a non-standard mechanism such as entropy fluctuations, while there is no possibility of an additional generation mechanism for tensor modes" (arXiv:1603.05834) [src: Sect. IV.C]. "flat or open slow contraction admits a stable past attractor that asymptotes to Minkowski space and is past geodesically complete, as well as a stable, flat, homogeneous, and isotropic future attractor with negligible Weyl curvature"; such cosmologies have no particle horizon, and models with a semi-infinite slow-contraction phase "also evade the Borde–Guth–Vilenkin theorem" (Khaldieh, Rosenzweig & Steinhardt, arXiv:2607.07815) [src: abstract (PDF v3)].
- **Consistency:** Kallosh, Kofman & Linde object that the visible brane tension "is positive in the usual HW phenomenology with stronger coupling on the hidden brane", that a realistic scenario must "fine-tune the bulk brane potential with an accuracy of $10^{-50}$", the potential taking "a very unusual form" $V(\phi)=-10^{-22}M_p^4\exp(-5000\,\phi/M_p)$ in terms of a canonically normalized field φ describing the position of the brane, and that the perturbation mechanism "exponentially amplifies not only quantum fluctuations, but also initial inhomogeneities" (arXiv:hep-th/0104073) [src: abstract, inline]; reply: not read this session. The ekpyrotic phase "permits to avoid the BKL instability in the flat case", as the review notes after its Ref. 158, but curvature "could spoil the picture through a mixmaster phenomenon" (arXiv:1603.05834) [src: Sect. V.G, inline].
- **Observational status:** a detection of primordial tensors would contradict it `[der]` from the statement that the tensor spectrum keeps its vacuum slope (arXiv:1603.05834, Sect. IV.C).
- **Status date:** 2026-12-21

### String gas cosmology
<!-- key: string-gas-cosmology -->
- **Defining equations:** T-duality $R\,\rightarrow\,\frac{\ell_{\mathrm{s}}^{2}}{R}\,,$ and the Hagedorn temperature (arXiv:1603.05834) [src: Eq. 45; Sect. II.E].
- **Parameters:** the entropy of the string gas, which sets the width of the Hagedorn plateau [src: Sect. II.E, caption of Fig. 3].
- **Predictions:** "indications that it may be possible to obtain a nearly scale-invariant spectrum" from string thermodynamics in the Hagedorn phase (arXiv:hep-th/0511140) [src: abstract]; in the model of the review's Refs. 17–18, a consistency relation between r and $1-n_s$, with "a value of r below the current observational bounds" predicted for the observed $n_s$ (arXiv:1603.05834) [src: Sect. IV.C].
- **Consistency:** "String gas cosmology is based on fundamental principles of superstring theory, but at the moment has no good implementation in terms of an effective action" (arXiv:1603.05834) [src: Sect. VI].
- **Observational status:** the absence of measurable non-Gaussianity and tensors "is also obtained naturally in string gas cosmology" (arXiv:1603.05834) [src: Sect. VI] (2016).
- **Status date:** 2026-12-21

## Not verified
<!-- key: not-verified -->

- Racetrack, Kähler-moduli, blow-up and poly-instanton inflation, N-flation and D3/D7 inflation (arXiv:1404.2601, Sects. 5.2, 5.4.1, 5.5) were not read.
- The cyclic model, the pre-big-bang scenario, Galileon and ghost-condensate bounces, and emergent-universe scenarios other than string gas were not read.
- The observational status of fibre, KKLMMT and DBI inflation against post-2021 data, and the dark-dimension fits to DESI DR2, were not read.
- Replies to arXiv:1709.03554, arXiv:2609.35985, arXiv:2612.25294, arXiv:2511.15784 and arXiv:2507.08116 were not searched.
