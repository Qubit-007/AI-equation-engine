# AI Equation Engine

> **Can a neural network constrained by hard physical laws discover clean, closed-form equations—and survive a brutal 30-gate elimination tournament?**

This public showcase presents the **Dual-Mode Physics-Constrained AI Equation Synthesizer** across two domains:
1. **30-Gate Quantum Gravity Dynamical Arena** (`qg-dynamical-arena`, Phases 2–7): adversarial elimination testing candidate regulators against classical GR, regular black holes, bounce cosmologies, UV unitarity, gauge Ward identities, Iyer–Wald entropy, and emergent 3+1D spacetime.
2. **OpenFOAM 3D Turbulence Closure Synthesizer** (`synthesizer-paper`): zero-shot CFD benchmark using 3D tensor invariants and symbolic regression evaluated inside real OpenFOAM v2412 simulations.

---

## Architecture: Neural $\to$ Symbolic $\to$ Adversarial Gates

Instead of training a black-box model to fit a single curve, the engine forces every candidate law through a closed loop of **physical axioms**, **symbolic distillation**, and **adversarial elimination gates**:

```mermaid
flowchart LR
    A["Physics Axioms & Constraints\n(No NaN/Inf, Causality, Symmetry)"] --> B["Neural Regulator\nDiscovery"]
    B --> C["Symbolic Distillation\n(Compact Closed-Form Law)"]
    C --> D["30-Gate Adversarial Arena\n(PDEs, Complex Poles, QFT, WDW)"]
    D -->|"FAIL"| E["Eliminated\n(Honest Failure Report)"]
    D -->|"PASS"| F["Next Tighter Gate\n(Closer to Proof)"]
```

### Top Candidate Law (Phase 5–7)
$$g(x) = (1 - 0.444\,x^2)\,e^{-0.484\,x^2}, \qquad \beta_{\text{throat}} = 1.22, \quad \gamma_{\text{UV}} = 0.851$$

- **Minkowski limit ($x = 0$):** exact $g(0) = 1.0$ (Cassini PPN deviation `1.94e-14`)
- **Cosmological bounce:** smooth sign flip at $x_b \approx 1.50$ (cures Big Bang & BKL shear crunch)
- **Ghost-free entire propagator:** $a(z) = e^{0.484 z^2}$ with `0` finite ghost poles in $\mathbb{C}$

---

## The 30-Gate Quantum Gravity Elimination Funnel

Every textbook baseline and prior-phase champion was tested against the **exact same 30 gates**. **Zero baselines survived.**

| Model | Gates Passed | Score | G27 (QFT) | G28 (Ward) | G29 (Wald) | G30 ($d_s$ 4D) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`Phase5_Seed_11`** | **`29 / 30`** | **`91.46`** | PASS | PASS | **FAIL (DK cliff)** | PASS |
| `Phase5_Seed_22` | `29 / 30` | `91.37` | PASS | PASS | FAIL (DK cliff) | PASS |
| `Phase5_Seed_44` | `29 / 30` | `91.27` | PASS | PASS | FAIL (DK cliff) | PASS |
| `Phase5_Seed_33` | `29 / 30` | `91.26` | PASS | PASS | FAIL (DK cliff) | PASS |
| `Phase5_Seed_55` | `28 / 30` | `90.08` | PASS | PASS | FAIL (DK cliff) | PASS |
| `Phase4_Seed_55` | `23 / 30` | `77.01` | FAIL | FAIL | FAIL | FAIL |
| `Phase3_Seed_55` | `22 / 30` | `75.78` | FAIL | FAIL | FAIL | FAIL |
| `LQG_Polymer_Bounce` | `19 / 30` | `65.61` | FAIL | FAIL | FAIL | FAIL |
| `Simpson_Visser_2019` | `13 / 30` | `45.02` | FAIL | FAIL | FAIL | FAIL |
| `Hayward_2006` | `12 / 30` | `51.11` | FAIL | FAIL | FAIL | FAIL |
| `Bardeen_1968` | `12 / 30` | `44.59` | FAIL | FAIL | FAIL | FAIL |
| `GR_Schwarzschild` | `6 / 30` | `27.40` | FAIL | FAIL | FAIL | FAIL |
| `Unconstrained_Ablation` | `3 / 30` | `11.06` | FAIL | FAIL | FAIL | FAIL |

![Phase 7 30-Gate Scoreboard and 23-Item Checklist](assets/qg/fig14_phase7_30gate_scoreboard.png)

---

## Which Gates Are Necessary Conditions Toward a Real Proof?

Passing numerical gates **never** proves a Theory of Everything—it **eliminates impossible theories** and narrows the search space to mathematically consistent candidates.

### Phase 7 Highlights (`G27–G30`)
![Phase 7 Physics: QFT Limit, Gauge Ward, Wald Entropy & Spectral Dimension](assets/qg/fig13_phase7_qft_entropy_emergence.png)

- **G27 (`A2` Weak-Gravity QFT Limit — PASS):** Applying the exact same form factor to flat-space 1-loop matter propagators matches textbook QFT RG running to **`0.06%`** (`6.24e-4`), suppresses the UV tail to **`1.02e-267`**, and freezes smoothly above $M_*$.
- **G28 (`A10` Gauge Ward & Anomalies — PASS):** Ball–Chiu nonlocal vertex preserves the $U(1)$ Ward–Takahashi identity to **`1.45e-15`** (while a naive sharp UV cutoff breaks it at **`1.90`**), keeps VP transversality exact (`9.76e-17`), preserves the Fujikawa chiral index to **`1.11e-16`**, cancels Standard Model + mixed-gravitational anomalies (`2.29e-16`), and keeps the bounce Weyl/Gauss–Bonnet density finite (`max|E4| = 658.3`).
- **G29 (`B11` Iyer–Wald Entropy & Microstates — HONEST FAIL):** Macroscopic $M > 2.2\,M_P$ matches $A/(4G)$ to **`1.85e-10`** (1st-law slope err `1.09e-5`), discrete puncture microstates (`a0 = 0.693 l_P^2`) give the universal $-\frac{3}{2}\ln(A/a_0)$ correction, and **pure BGKM Wald entropy stays strictly `> 0` everywhere**. **However**, we kept the gate strict and caught a genuine **Dolgov–Kawasaki instability** ($f'(R_{\mathcal{H}}) < 0$, $S_{\text{Wald}} < 0$) for **`M < 2.19 M_P`** when gluing the light Starobinsky $R^2$ scalaron onto the unbackreacted bounce-throat metric.
- **G30 (`B14` Emergent 3+1D Spacetime — PASS):** Heat-kernel spectral dimension flows smoothly from UV **`0.256`** through $d_s = 2$ at $\sigma_* = 0.893$ to emergent IR **`3.9999995`** (`|d_s(IR) - 4| = 4.65e-7`).

### Honest 23-Item Quantum Gravity Checklist Standing
- **`SOLID_PASS` (1):** `C20` (reproducibility, 41/41 automated tests in the source suite)
- **`EFFECTIVE_PASS` (9):** `A1` (GR limit), `A3` (1-loop UV finiteness), `A5` (linearized 4D nonlocal action + Bianchi), `A6` (no-ghost unitarity + WDW norm=1), `A7` (causality & GRB bounds), `B13` (singularity resolution), `C17` (falsifiable predictions), `C18` (existing data), `D22` (compact formula)
- **`PARTIAL_PROXY` (11):** `A2` (weak-gravity QFT), `A4` (background independence), `A8` (problem of time), `A9` (Hilbert space), `A10` (gauge/anomalies), `B11` (Wald entropy & microstates), `B12` (Hawking/Page curve), `B14` (emergent 3+1D), `B16` (holographic bound), `D21` (uniqueness), `D23` ($U(1)$ EM unification)
- **`UNSOLVED` (2):** **`B15`** (cosmological constant $10^{120}$ problem) and **`C19`** (physical experimental confirmation via CMB-S4 / LiteBIRD / LISA / Einstein Telescope / tabletop BMV entanglement)

---

## Earlier Phase Progression

| Phase | Gates | Focus | Figure |
| :--- | :---: | :--- | :--- |
| Phase 3 | 14 | Inner-horizon mass inflation, Big Bang bounce, Kerr, Hawking shutoff | [fig5](assets/qg/fig5_phase3_killer_physics.png) / [fig6](assets/qg/fig6_phase3_14gate_scoreboard.png) |
| Phase 4 | 18 | BKL anisotropic shear bounce, Mukhanov–Sasaki, Planck/BICEP CMB, UV unitarity | [fig7](assets/qg/fig7_phase4_bigger_bang.png) / [fig8](assets/qg/fig8_phase4_18gate_scoreboard.png) |
| Phase 5 | 22 | Entire functions (0 complex ghost poles), Bianchi, Fermi-LAT GRB, Page curve | [fig9](assets/qg/fig9_phase5_checklist_gates.png) / [fig10](assets/qg/fig10_phase5_22gate_scoreboard.png) |
| Phase 6 | 26 | Linearized 4D BGKM action, unified $U(1)$ EM, minisuperspace WDW bounce | [fig11](assets/qg/fig11_phase6_action_and_wdw.png) / [fig12](assets/qg/fig12_phase6_26gate_scoreboard.png) |

---

## Second Domain: OpenFOAM 3D Turbulence Closure Synthesizer

The same physics-constrained symbolic architecture was applied to real **OpenFOAM v2412** separated-flow CFD benchmarks (`pehill_case_1p0`, `bump_h38`, `cbfs13700`, `squareDuct_Re_2000`, `fp_case`) using 3D tensor invariants.

![OpenFOAM Synthesizer Architecture](assets/turbulence/fig1_architecture.png)
![Zero-Shot Backward-Facing Step](assets/turbulence/fig3_cbfs_zeroshot.png)

---

## Run the Lightweight Demos

No GPU, Julia, or OpenFOAM required to run the showcase demos:

```bash
python demos/run_qg_demo.py
python demos/run_turbulence_demo.py
```

See [REFERENCES.md](REFERENCES.md) for all verified peer-reviewed DOIs and observational bounds.
