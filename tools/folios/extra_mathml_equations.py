#!/usr/bin/env python3
"""Verified LaTeX mappings for display equations in Cross-Scale Essays (55) and Time & Gravity (18).

Each key matches the exact raw formula string stored in tools/folios/essays/ or
tools/folios/timegravity/ (plus the three T.01/T.04/T.05 spine equations in build_timegravity.py).
Multi-clause formulas split cleanly across ``\\`` so flexbox MathML Core clauses wrap without
horizontal clipping on 375x812 mobile viewports, with zero negative-space ``\\!`` commands.
"""
from __future__ import annotations

EXTRA_EQUATIONS: dict[str, str] = {
    # ES.26 stronger-wind-feels-warmer
    "K_SP(v) = 10 √v + 10.45 − v = 35.45 − (√v − 5)²": (
        r"K_{\mathrm{SP}}(v) = 10\sqrt{v} + 10.45 - v = 35.45 - \bigl(\sqrt{v} - 5\bigr)^2"
    ),
    "T_core − T_eq = [ (R_t + R_0) / (R_t + R_ext(v)) ] · (T_core − T_a)": (
        r"T_{\mathrm{core}} - T_{\mathrm{eq}} = \frac{R_t + R_0}{R_t + R_{\mathrm{ext}}(v)}\,(T_{\mathrm{core}} - T_a)"
    ),
    # ES.25 humid-air-cools-wet-cloth
    "(c_p + w c_pv)(T − T_w) = L_v(T_w) · [w_s(T_w, P) − w]": (
        r"(c_p + w\,c_{pv})(T - T_w) = L_v(T_w)\,\bigl[w_s(T_w, P) - w\bigr]"
    ),
    # ES.24 capillary-wicking-kelvin-hysteresis-sieve
    "ΔP = 2 γ cos θ / r ,    h_eq = 2 γ cos θ / (ρ g r) ,    ΔP_bubble = 4 γ / r": (
        r"\Delta P = \frac{2\gamma\cos\theta}{r}, \quad h_{\mathrm{eq}} = \frac{2\gamma\cos\theta}{\rho g r}, \\ \Delta P_{\mathrm{bubble}} = \frac{4\gamma}{r}"
    ),
    "L(t)² = (γ r cos θ / (2 η)) t ,    τ(u) = −u − ln(1 − u) ,    t_g = 16 η γ cos θ / (ρ² g² r³)": (
        r"L(t)^2 = \frac{\gamma r \cos\theta}{2\eta}\,t, \quad \tau(u) = -u - \ln(1 - u), \\ t_g = \frac{16\eta\gamma\cos\theta}{\rho^2 g^2 r^3}"
    ),
    "RH_cond = exp(−r_K / (2 r)) ,    RH_evap = exp(−r_K / r) = RH_cond² ,    RH_cond − RH_cond² = 1/4 − (RH_cond − 1/2)²": (
        r"\mathrm{RH}_{\mathrm{cond}} = \exp\left(-\frac{r_K}{2 r}\right), \quad \mathrm{RH}_{\mathrm{evap}} = \exp\left(-\frac{r_K}{r}\right) = \mathrm{RH}_{\mathrm{cond}}^2, \\ \mathrm{RH}_{\mathrm{cond}} - \mathrm{RH}_{\mathrm{cond}}^2 = \frac{1}{4} - \left(\mathrm{RH}_{\mathrm{cond}} - \frac{1}{2}\right)^2"
    ),
    # ES.22 air-pressure-rises-as-you-climb
    "p = p₀ (1 − L h / T)^n": (
        r"p=p_0\left(1-\frac{L\,h}{T}\right)^{n}"
    ),
    # ES.21 satellite-that-never-set
    "tan(E) = (cos γ − R/d) / sin γ": (
        r"\tan E=\frac{\cos\gamma-R/d}{\sin\gamma}"
    ),
    # ES.20 bigger-cooler-cools-less
    "K (1 − K/2) [1 − 2 R K (1 − K/2)] exp(2 K R)": (
        r"K\left(1-\frac{K}{2}\right)\left[1-2RK\left(1-\frac{K}{2}\right)\right]e^{2KR}"
    ),
    # ---------------- CROSS-SCALE ESSAYS (55 equations across 23 equation-bearing essays) ----------------
    "D_p = γ_m M k_B T    ⟺    D_0 = k_B T / (M γ_m) = D_p / (M γ_m)²": (
        r"D_p = \gamma_m M k_B T, \\ \Longleftrightarrow\; D_0 = \frac{k_B T}{M \gamma_m} = \frac{D_p}{(M \gamma_m)^2}"
    ),
    "Kn = λ_mfp / R ,    γ_m(Kn ≫ 1) = (P / (ρ R)) √(8 m_g / (π k_B T)) · [1  or  1 + π/8]": (
        r"\mathrm{Kn} = \frac{\lambda_{\mathrm{mfp}}}{R}, \\ \gamma_m(\mathrm{Kn} \gg 1) = \frac{P}{\rho R}\sqrt{\frac{8 m_g}{\pi k_B T}}, \\ \cdot \left[1 \;\text{or}\; 1 + \frac{\pi}{8}\right]"
    ),
    "Γ_gas(λ_th ≪ Δx) = √(8π) P R² / √(m_g k_B T) ,    Γ_ph(λ_bb ≫ Δx) = (Λ_sc + Λ_em + Λ_abs) Δx²": (
        r"\Gamma_{\mathrm{gas}}(\lambda_{\mathrm{th}} \ll \Delta x) = \frac{\sqrt{8\pi}\, P R^2}{\sqrt{m_g k_B T}}, \\ \Gamma_{\mathrm{ph}}(\lambda_{\mathrm{bb}} \gg \Delta x) = (\Lambda_{\mathrm{sc}} + \Lambda_{\mathrm{em}} + \Lambda_{\mathrm{abs}})\,\Delta x^2"
    ),
    "D_eff(R, ξ) = [ k_B T / (6π η R) ] · exp( −π [ (R + r_f) / (ξ + 2 r_f) ]² )": (
        r"D_{\mathrm{eff}}(R, \xi) = \frac{k_B T}{6\pi \eta R} \\ \cdot \exp\left(-\pi \left(\frac{R + r_f}{\xi + 2 r_f}\right)^2\right)"
    ),
    "Delta_phi = phi_LR + phi_RL - phi_LL - phi_RR = 0.31 rad   ==>   C = |sin(Delta_phi / 2)| = 0.16": (
        r"\Delta\phi = \phi_{LR} + \phi_{RL} - \phi_{LL} - \phi_{RR} = 0.31\;\mathrm{rad}, \\ \Longrightarrow\; C = \left|\sin\frac{\Delta\phi}{2}\right| = 0.16"
    ),
    "V_smeared(r) = -G m_1 m_2 erf(r / 2*sigma) / r   ==>   sigma = 33 um: alpha_eff = -7.3 > -7.4  |  sigma = 35 um: alpha_eff = -10.2 < -7.4": (
        r"V_{\mathrm{smeared}}(r) = -\frac{G m_1 m_2}{r}\,\mathrm{erf}\left(\frac{r}{2\sigma}\right), \\ \sigma = 33\;\mu\mathrm{m}:\; \alpha_{\mathrm{eff}} = -7.3 > -7.4, \\ \sigma = 35\;\mu\mathrm{m}:\; \alpha_{\mathrm{eff}} = -10.2 < -7.4"
    ),
    "J = (k_+ - k_-) / N,   D_J = (k_+ + k_-) / (2 N^2),   Q_TUR = (Var(N) / <N>^2) (Delta_S / k_B) = (A / N) coth(A / (2 N)) >= 2": (
        r"J = \frac{k_+ - k_-}{N}, \quad D_J = \frac{k_+ + k_-}{2 N^2}, \\ Q_{\mathrm{TUR}} = \frac{\mathrm{Var}(N)}{\langle N \rangle^2}\frac{\Delta S}{k_B}, \\ = \frac{A}{N}\coth\left(\frac{A}{2 N}\right) \ge 2"
    ),
    "-grad p + eta laplacian(u) - (eta / kappa) u = 0,   ell_B = sqrt(kappa),   u(y) = (G kappa / eta) [1 - cosh(y / ell_B) / cosh(H / ell_B)]": (
        r"-\nabla p + \eta \nabla^2 u - \frac{\eta}{\kappa} u = 0, \quad \ell_B = \sqrt{\kappa}, \\ u(y) = \frac{G \kappa}{\eta}\left(1 - \frac{\cosh(y / \ell_B)}{\cosh(H / \ell_B)}\right)"
    ),
    "k = k_0 exp(-Delta_G_dag / (k_B T)),   k_rescued / k_initial = exp(Delta_Delta_G_dag / (k_B T)),   Delta_Delta_G_dag = 3 k_B T => e^3 ≈ 20.09": (
        r"k = k_0 \exp\left(-\frac{\Delta G^\ddagger}{k_B T}\right), \\ \frac{k_{\mathrm{rescued}}}{k_{\mathrm{initial}}} = \exp\left(\frac{\Delta\Delta G^\ddagger}{k_B T}\right), \\ \Delta\Delta G^\ddagger = 3 k_B T \Longrightarrow e^3 \approx 20.09"
    ),
    "dim ker(C) − dim coker(C) = (D − rank(C)) − (E − rank(C)) = D − E": (
        r"\dim\ker(C) - \dim\mathrm{coker}(C), \\ = (D - \mathrm{rank}(C)) - (E - \mathrm{rank}(C)) = D - E"
    ),
    "R ∈ ℝ^{E × (3V−6)} ,    N_floppy − N_self_stress = (3V − 6 − rank(R)) − (E − rank(R)) = (3V − 6) − E": (
        r"R \in \mathbb{R}^{E \times (3V - 6)}, \\ N_{\mathrm{floppy}} - N_{\mathrm{self\text{-}stress}} = (3V - 6) - E"
    ),
    "(C_loc)_{(m,q), ν} = (1/4) Tr( N_q · (−i [B_ν, L_m]) ) ∈ ℝ^{54 × 15} ,    rank = 9 ,  dim ker = 6 ,  dim coker = 45": (
        r"(C_{\mathrm{loc}})_{(m,q),\nu} = \frac{1}{4}\mathrm{Tr}\left(N_q \cdot (-i[B_\nu, L_m])\right), \\ \in \mathbb{R}^{54 \times 15}, \quad \mathrm{rank} = 9, \\ \dim\ker = 6, \quad \dim\mathrm{coker} = 45"
    ),
    "S_vN(ρ) = −Tr(ρ ln ρ)  [Tr ρ = 1, 0% discard]    ≠    V_Doob = D_KL(ℙ^h ‖ ℙ) = −ln h(0)  [nats]": (
        r"S_{\mathrm{vN}}(\rho) = -\mathrm{Tr}(\rho\ln\rho)\;[\mathrm{Tr}\,\rho = 1,\; 0\%\;\text{discard}], \\ \ne\; V_{\mathrm{Doob}} = D_{\mathrm{KL}}(\mathbb{P}^h \Vert \mathbb{P}) = -\ln h(0)\;[\mathrm{nats}]"
    ),
    "S_gen(k) = min(k ln 2, (N − k) ln 2) ,    S_Page(m, n) = Σ_{j=n+1}^{mn} (1/j) − (m − 1)/(2n)  (m ≤ n)": (
        r"S_{\mathrm{gen}}(k) = \min\left(k\ln 2,\, (N - k)\ln 2\right), \\ S_{\mathrm{Page}}(m, n) = \sum_{j=n+1}^{m n}\frac{1}{j} - \frac{m - 1}{2 n}\;(m \le n)"
    ),
    "h(k) = (1 − γ)^(N − k) ,    P^h(k, k+1) = P(k, k+1) h(k+1) / h(k) = 1 ,    V_Doob = −N ln(1 − γ)": (
        r"h(k) = (1 - \gamma)^{N - k}, \\ P^h(k, k+1) = P(k, k+1)\frac{h(k+1)}{h(k)} = 1, \\ V_{\mathrm{Doob}} = -N\ln(1 - \gamma)"
    ),
    "Ĉ |Ψ⟩⟩ = (H_C ⊗ I_4 − I_16 ⊗ H_Zych) |Ψ⟩⟩ = 0   ⟹   V(t_n) = |cos(Δω t_n / 2)| ,   η_QEP = 0": (
        r"\hat{C}|\Psi\rangle\rangle = (H_C \otimes I_4 - I_{16} \otimes H_{\mathrm{Zych}})|\Psi\rangle\rangle = 0, \\ \Longrightarrow\; V(t_n) = \left|\cos\frac{\Delta\omega\, t_n}{2}\right|, \quad \eta_{\mathrm{QEP}} = 0"
    ),
    "σ_95(Eöt-Wash 120ω) ≤ 33 µm ,    ℓ_P² D_2 ≤ T σ_a² N r_N³ / G² = 3.02 × 10⁻²⁶ kg²·s·m⁻¹": (
        r"\sigma_{95}(\text{Eöt-Wash }120\omega) \le 33\;\mu\mathrm{m}, \\ \ell_P^2 D_2 \le \frac{T \sigma_a^2 N r_N^3}{G^2} = 3.02 \times 10^{-26}\;\mathrm{kg^2 \cdot s \cdot m^{-1}}"
    ),
    "(X_A ⊗ X_B)(Z_A ⊗ Z_B)(X_A ⊗ X_B) = +Z_A ⊗ Z_B ,   γ_eff = γ_low-f / N_dd² + γ_white": (
        r"(X_A \otimes X_B)(Z_A \otimes Z_B)(X_A \otimes X_B) = +Z_A \otimes Z_B, \\ \gamma_{\mathrm{eff}} = \frac{\gamma_{\mathrm{low\text{-}f}}}{N_{\mathrm{dd}}^2} + \gamma_{\mathrm{white}}"
    ),
    "N_hyb(t) = max(0, ¼[u_+ + √(u_−² + 4 e^{−4ãτ} sin²(2bτ)) − 1]) ,    γ_crit^hyb = (G m² / ħ) max(0, √2 b − a)": (
        r"N_{\mathrm{hyb}}(t) = \max\Bigl(0,\, \frac{1}{4}\bigl[u_+ + \\ \sqrt{u_-^2 + 4 e^{-4\tilde{a}\tau}\sin^2(2 b\tau)} - 1\bigr]\Bigr), \\ \gamma_{\mathrm{crit}}^{\mathrm{hyb}} = \frac{G m^2}{\hbar}\max(0,\, \sqrt{2}\,b - a)"
    ),
    "1.547134 σ ≤ D_c(Δx, σ) < 2.210928 σ   ⟹   D_c,∞(33.08 µm) = 73.14 µm   (N_hyb ≡ 0 ∀ D ≥ 73.14 µm)": (
        r"1.547134\,\sigma \le D_c(\Delta x, \sigma) < 2.210928\,\sigma, \\ \Longrightarrow\; D_{c,\infty}(33.08\;\mu\mathrm{m}) = 73.14\;\mu\mathrm{m}, \\ (N_{\mathrm{hyb}} \equiv 0 \;\forall\, D \ge 73.14\;\mu\mathrm{m})"
    ),
    "I_schur(α) = F_αα − F_αη F_ηη⁻¹ F_ηα = ‖P_⊥ d_σ‖_W² ,    P_⊥ = I − Q Qᵀ W ,    Qᵀ W Q = I₂": (
        r"I_{\mathrm{schur}}(\alpha) = F_{\alpha\alpha} - F_{\alpha\eta} F_{\eta\eta}^{-1} F_{\eta\alpha} = \|P_\perp d_\sigma\|_W^2, \\ P_\perp = I - Q Q^{\mathsf{T}} W, \quad Q^{\mathsf{T}} W Q = I_2"
    ),
    "ξ* = {(25.00 µm, 1/3), (101.01 µm, 1/3), (3000.00 µm, 1/3)}   ⟺   max_{s ∈ [25, 3000] µm} x(s)ᵀ M(ξ*)⁻¹ x(s) = 3.0000": (
        r"\xi^* = \{(25.00\;\mu\mathrm{m}, \frac{1}{3}),\, (101.01\;\mu\mathrm{m}, \frac{1}{3}), \\ (3000.00\;\mu\mathrm{m}, \frac{1}{3})\}, \\ \Longleftrightarrow\; \max_{s \in [25, 3000]\,\mu\mathrm{m}} x(s)^{\mathsf{T}} M(\xi^*)^{-1} x(s) = 3.0000"
    ),
    "⟨M₃(t)⟩ = η³ + (3/2) η (1 − cos Δφ(t)) = η³ + 3 η sin²(Δφ(t) / 2)   ;   |⟨M₃⟩|_LHV ≤ 2 < |⟨M₃⟩|_bisep ≤ 2√2 ≈ 2.8284": (
        r"\langle M_3(t) \rangle = \eta^3 + \frac{3}{2}\eta(1 - \cos\Delta\phi(t)), \\ = \eta^3 + 3\eta\sin^2\frac{\Delta\phi(t)}{2}, \\ |\langle M_3 \rangle|_{\mathrm{LHV}} \le 2 < |\langle M_3 \rangle|_{\mathrm{bisep}} \le 2\sqrt{2} \approx 2.8284"
    ),
    "∂(ln Δφ_Q, ln √ϑ_AH) / ∂(ln M, ln m_atom) = [[2, 0], [10/3, 2]] (det = 4 ≠ 0)   ;   √ϑ_AH(¹⁷³Yb) / √ϑ_AH(¹²C) = 165.8×   (ϑ_AH: 27,500×)": (
        r"\frac{\partial(\ln\Delta\phi_Q,\, \ln\sqrt{\vartheta_{\mathrm{AH}}})}{\partial(\ln M,\, \ln m_{\mathrm{atom}})} = \begin{pmatrix} 2 & 0 \\ 10/3 & 2 \end{pmatrix}\;(\det = 4 \ne 0), \\ \frac{\sqrt{\vartheta_{\mathrm{AH}}}(^{173}\mathrm{Yb})}{\sqrt{\vartheta_{\mathrm{AH}}}(^{12}\mathrm{C})} = 165.8\times\;(\vartheta_{\mathrm{AH}}:\; 27{,}500\times)"
    ),
    "1 / [k²(1 + ℓ_b²k²)] = 1/k² − 1/(k² + ℓ_b⁻²)   ⟹   ΔG₂(r) = (2πτ)⁻¹[ln(r/2ℓ_b) + γ_E + K₀(r/ℓ_b)] ,   G₃(r) = (4πτr)⁻¹(1 − e^{−r/ℓ_b})": (
        r"\frac{1}{k^2(1 + \ell_b^2 k^2)} = \frac{1}{k^2} - \frac{1}{k^2 + \ell_b^{-2}}, \\ \Delta G_2(r) = \frac{1}{2\pi\tau}\left[\ln\frac{r}{2\ell_b} + \gamma_E + K_0\left(\frac{r}{\ell_b}\right)\right], \\ G_3(r) = \frac{1 - e^{-r/\ell_b}}{4\pi\tau r}"
    ),
    "R_brane(q, s; σ, ℓ_b) = R_touch(q, s; σ) − (q / κ_q) e^{(σ/ℓ_b)² − (κ_q − q)s} R_touch(κ_q, s; σ) ,    (σ/ℓ_b)² − (κ_q − q)s − (κ_q σ − s/2σ)² = −(qσ − s/2σ)² ≤ 0": (
        r"R_{\mathrm{brane}}(q, s; \sigma, \ell_b) = R_{\mathrm{touch}}(q, s; \sigma) \\ - \frac{q}{\kappa_q} e^{(\sigma/\ell_b)^2 - (\kappa_q - q)s}\, R_{\mathrm{touch}}(\kappa_q, s; \sigma), \\ \left(\frac{\sigma}{\ell_b}\right)^2 - (\kappa_q - q)s - \left(\kappa_q \sigma - \frac{s}{2\sigma}\right)^2 = -\left(q\sigma - \frac{s}{2\sigma}\right)^2 \le 0"
    ),
    "ΔV_bend / V_N = −e^{−r/ℓ_b} < 0   vs.   ΔV_RS2 / V_N = +(2/3)(ℓ_AdS / r)² > 0 ,    ΔV_QG / V_N = +[41 / (10π)](ℓ_Pl / r)² = +6.06 × 10⁻⁶² (r = 75 µm)": (
        r"\frac{\Delta V_{\mathrm{bend}}}{V_N} = -e^{-r/\ell_b} < 0, \quad \frac{\Delta V_{\mathrm{RS2}}}{V_N} = +\frac{2}{3}\left(\frac{\ell_{\mathrm{AdS}}}{r}\right)^2 > 0, \\ \frac{\Delta V_{\mathrm{QG}}}{V_N} = +\frac{41}{10\pi}\left(\frac{\ell_{\mathrm{Pl}}}{r}\right)^2 = +6.06 \times 10^{-62}\;(r = 75\;\mu\mathrm{m})"
    ),
    "2q + u + d = 0 ,  3q + l = 0 ,  6q + 3u + 3d + 2l + e = 0 ,  6q³ + 3u³ + 3d³ + 2l³ + e³ = 0  ⟹  (u + 4)³ + (d + 4)³ = e³": (
        r"2q + u + d = 0, \quad 3q + l = 0, \\ 6q + 3u + 3d + 2l + e = 0, \\ 6q^3 + 3u^3 + 3d^3 + 2l^3 + e^3 = 0, \\ \Longrightarrow\; (u + 4)^3 + (d + 4)^3 = e^3"
    ),
    "ℓ_Λ = (ℏc / ρ_Λ)^{1/4} = 88.11 µm (Planck 2018) ,    g_μν k^μ k^ν = 0  ⟹  (T_μν − ρ_vac g_μν) k^μ k^ν = T_μν k^μ k^ν": (
        r"\ell_\Lambda = \left(\frac{\hbar c}{\rho_\Lambda}\right)^{1/4} = 88.11\;\mu\mathrm{m}\;(\text{Planck 2018}), \\ g_{\mu\nu} k^\mu k^\nu = 0 \Longrightarrow (T_{\mu\nu} - \rho_{\mathrm{vac}} g_{\mu\nu}) k^\mu k^\nu = T_{\mu\nu} k^\mu k^\nu"
    ),
    "G_UV(q²) = [e^{ℓ_*²q²} q²]⁻¹  ⟹  V(r) = −(Gm₁m₂ / r) erf(r / 2ℓ_*) ,   V(0) = −Gm₁m₂ / (√π ℓ_*) ,   0 < F_erf(r) / F_N(r) < 1": (
        r"G_{\mathrm{UV}}(q^2) = \left(e^{\ell_*^2 q^2} q^2\right)^{-1} \Longrightarrow V(r) = -\frac{G m_1 m_2}{r}\,\mathrm{erf}\left(\frac{r}{2\ell_*}\right), \\ V(0) = -\frac{G m_1 m_2}{\sqrt{\pi}\,\ell_*}, \quad 0 < \frac{F_{\mathrm{erf}}(r)}{F_N(r)} < 1"
    ),
    "A(J) = ln[(w12+J)(w23+J)(w31+J) / (w12 w23 w31)],   sigma/k_B = J A,   Q_TUR = (sigma/k_B) * [(P_+ + P_-) - 2 c_2 J^2] / (c_1 J^2) >= 2": (
        r"A(J) = \ln\frac{(w_{12} + J)(w_{23} + J)(w_{31} + J)}{w_{12} w_{23} w_{31}}, \quad \frac{\sigma}{k_B} = J A, \\ Q_{\mathrm{TUR}} = \frac{\sigma}{k_B}\cdot\frac{(P_+ + P_-) - 2 c_2 J^2}{c_1 J^2} \ge 2"
    ),
    "w(p) = (1 / 4 pi) sum_f Omega_f(p),   V_signed = sum_k k * Vol({p : w(p) = k}) = (+1)(12,000) + 0(1,800) + (-1)(4,680) = +7,320 mm^3": (
        r"w(p) = \frac{1}{4\pi}\sum_f \Omega_f(p), \\ V_{\mathrm{signed}} = \sum_k k\,\mathrm{Vol}(\{p : w(p) = k\}), \\ = (+1)(12{,}000) + 0(1{,}800) \\ + (-1)(4{,}680) = +7{,}320\;\mathrm{mm}^3"
    ),
    "G_par − G_ser = w₁ w₂ (g₁ − g₂)² / [(w₁ + w₂)(w₁ g₂ + w₂ g₁)] ≥ 0": (
        r"G_{\mathrm{par}} - G_{\mathrm{ser}} = \frac{w_1 w_2 (g_1 - g_2)^2}{(w_1 + w_2)(w_1 g_2 + w_2 g_1)} \ge 0"
    ),
    "N(e₂) D(e₁) − N(e₁) D(e₂) = (e₂ − e₁) (a d − b c)² ≥ 0   for e₂ ≥ e₁": (
        r"N(e_2) D(e_1) - N(e_1) D(e_2) = (e_2 - e_1)(a d - b c)^2 \ge 0, \\ (e_2 \ge e_1)"
    ),
    "t_L = L² / (6 D)   |   Q(Fo) / (C₀ L) = Fo − 1/6 − (2/π²) Σ_{n=1}^∞ ((−1)^n / n²) exp(−n² π² Fo),   Fo = D t / L²": (
        r"t_L = \frac{L^2}{6 D}, \quad \mathrm{Fo} = \frac{D t}{L^2}, \\ \frac{Q(\mathrm{Fo})}{C_0 L} = \mathrm{Fo} - \frac{1}{6} - \frac{2}{\pi^2}\sum_{n=1}^{\infty}\frac{(-1)^n}{n^2}\exp(-n^2\pi^2\mathrm{Fo})"
    ),
    "t_L(1,2) = t_L1 + t_L2 + R₁ R₂ (C₁ + C₂) / [3 (R₁ + R₂)] = t_L(2,1)   |   M_eq(1→2) − M_eq(2→1) = (C₁ R₂ − C₂ R₁) / (R₁ + R₂)": (
        r"t_L(1,2) = t_{L1} + t_{L2} + \frac{R_1 R_2 (C_1 + C_2)}{3(R_1 + R_2)} = t_L(2,1), \\ M_{\mathrm{eq}}(1 \to 2) - M_{\mathrm{eq}}(2 \to 1) = \frac{C_1 R_2 - C_2 R_1}{R_1 + R_2}"
    ),
    "f_wall(φ) = 1 / cosh(φ) ≤ 24 / (24 + 12 φ² + φ⁴)   |   η(φ) = tanh(φ) / φ   (φ = L √(k/D) ≥ 0)": (
        r"f_{\mathrm{wall}}(\varphi) = \frac{1}{\cosh\varphi} \le \frac{24}{24 + 12\varphi^2 + \varphi^4}, \\ \eta(\varphi) = \frac{\tanh\varphi}{\varphi}\;\left(\varphi = L\sqrt{\frac{k}{D}} \ge 0\right)"
    ),
    "T²(r, ζ) − 1 = r²(2 − r²) / [(1 − r²)² + (2 ζ r)²]   |   ∂T²/∂(ζ²) = 4 r⁴ (r² − 2) / [(1 − r²)² + (2 ζ r)²]²": (
        r"T^2(r, \zeta) - 1 = \frac{r^2(2 - r^2)}{(1 - r^2)^2 + (2\zeta r)^2}, \\ \frac{\partial T^2}{\partial(\zeta^2)} = \frac{4 r^4 (r^2 - 2)}{\left[(1 - r^2)^2 + (2\zeta r)^2\right]^2}"
    ),
    "A(γ_i, γ_r) = 4 γ_i γ_r / (γ_i + γ_r)² = 1 − [(γ_i − γ_r) / (γ_i + γ_r)]² ≤ 1   |   Γ = (γ_r − γ_i) / (γ_r + γ_i)": (
        r"A(\gamma_i, \gamma_r) = \frac{4 \gamma_i \gamma_r}{(\gamma_i + \gamma_r)^2} = 1 - \left(\frac{\gamma_i - \gamma_r}{\gamma_i + \gamma_r}\right)^2 \le 1, \\ \Gamma = \frac{\gamma_r - \gamma_i}{\gamma_r + \gamma_i}"
    ),
    "r_{P,Q}² = [1 / (1 + μ)] (1 ∓ √[μ / (2 + μ)])   ⟹   H₁²(r_P) = H₁²(r_Q) = 1 + 2/μ   (∀ ζ₂ ≥ 0)": (
        r"r_{P,Q}^2 = \frac{1}{1 + \mu}\left(1 \mp \sqrt{\frac{\mu}{2 + \mu}}\right), \\ \Longrightarrow\; H_1^2(r_P) = H_1^2(r_Q) = 1 + \frac{2}{\mu}\;(\forall\,\zeta_2 \ge 0)"
    ),
    "R(Z₁, Z₂) = [(Z₂ − Z₁) / (Z₂ + Z₁)]²   |   T(Z₁, Z₂) = 4 Z₁ Z₂ / (Z₁ + Z₂)²   |   R + T = 1": (
        r"R(Z_1, Z_2) = \left(\frac{Z_2 - Z_1}{Z_2 + Z_1}\right)^2, \\ T(Z_1, Z_2) = \frac{4 Z_1 Z_2}{(Z_1 + Z_2)^2}, \quad R + T = 1"
    ),
    "T_slab(δ) = 4 Z₁ Z₂ / [(Z₁ + Z₂)² cos²δ + (Z_m + Z₁ Z₂ / Z_m)² sin²δ]   |   Z_m² (Z₁ + Z₂)² − (Z_m² + Z₁ Z₂)² = (Z_m² − Z₁²)(Z₂² − Z_m²)": (
        r"T_{\mathrm{slab}}(\delta) = \frac{4 Z_1 Z_2}{(Z_1 + Z_2)^2\cos^2\delta + \left(Z_m + \frac{Z_1 Z_2}{Z_m}\right)^2\sin^2\delta}, \\ Z_m^2(Z_1 + Z_2)^2 - (Z_m^2 + Z_1 Z_2)^2 = (Z_m^2 - Z_1^2)(Z_2^2 - Z_m^2)"
    ),
    "τ(δ) < −1   ⟺   cos²δ < [(Z_A − Z_B) / (Z_A + Z_B)]² = R_single(Z_A, Z_B)   |   T_N(π/2) = 4 (Z_A Z_B)^(2N) / (Z_A^(2N) + Z_B^(2N))²": (
        r"\tau(\delta) < -1 \;\Longleftrightarrow\; \cos^2\delta < \left(\frac{Z_A - Z_B}{Z_A + Z_B}\right)^2 = R_{\mathrm{single}}(Z_A, Z_B), \\ T_N\left(\frac{\pi}{2}\right) = \frac{4 (Z_A Z_B)^{2N}}{\left(Z_A^{2N} + Z_B^{2N}\right)^2}"
    ),
    "P_E / P_{E,0} = 1 / (K r_L)²   |   1 / P_RG = 1 / P_y + 1 / P_E   ⟺   P_RG = P_y P_E / (P_y + P_E)": (
        r"\frac{P_E}{P_{E,0}} = \frac{1}{(K r_L)^2}, \\ \frac{1}{P_{\mathrm{RG}}} = \frac{1}{P_y} + \frac{1}{P_E} \;\Longleftrightarrow\; P_{\mathrm{RG}} = \frac{P_y P_E}{P_y + P_E}"
    ),
    "4 (1 − λ_c)³ = 27 a (λ_c ξ)²   |   (1 − λ_c)² = 4 c₃ (λ_c ξ)  (ξ > 0)": (
        r"4(1 - \lambda_c)^3 = 27 a (\lambda_c \xi)^2, \\ (1 - \lambda_c)^2 = 4 c_3 (\lambda_c \xi) \quad (\xi > 0)"
    ),
    "q(u) = u(u − 1)(u − 2),   q_snap = 2 / (3√3)  (q_snap² = 4/27),   ΔΠ_snap = 2/3 + 1/12 = 3/4   |   q_exact(u; θ₀) = 2 u(u − 1)(u − 2) / [s_u s₀ (s₀ + s_u)]": (
        r"q(u) = u(u - 1)(u - 2), \quad q_{\mathrm{snap}} = \frac{2}{3\sqrt{3}}\;\left(q_{\mathrm{snap}}^2 = \frac{4}{27}\right), \quad \Delta\Pi_{\mathrm{snap}} = \frac{2}{3} + \frac{1}{12} = \frac{3}{4}, \\ q_{\mathrm{exact}}(u;\theta_0) = \frac{2 u(u - 1)(u - 2)}{s_u s_0 (s_0 + s_u)}"
    ),
    "K_t(r) = 1 + 2r = 1 + 2√(a / ρ) ,    r = 1 ⇒ K_t = 3 ,    r = 4 ⇒ K_t = 9": (
        r"K_t(r) = 1 + 2r = 1 + 2\sqrt{\frac{a}{\rho}}, \\ r = 1 \Longrightarrow K_t = 3, \quad r = 4 \Longrightarrow K_t = 9"
    ),
    "G / G_c = (σ / σ_0)² (a / a_0) ,    (σ_N / f_0)² = 1 / (1 + D / D_0) < min(1, D_0 / D)": (
        r"\frac{G}{G_c} = \left(\frac{\sigma}{\sigma_0}\right)^2 \frac{a}{a_0}, \\ \left(\frac{\sigma_N}{f_0}\right)^2 = \frac{1}{1 + D / D_0} < \min\left(1,\, \frac{D_0}{D}\right)"
    ),
    "N_f / N_ref,4 = (1 / s⁴) (1 / a_i − 1 / a_c) ,    Y_Fed(u) = √sec(π u / 2) ,    u = 2a / W ≤ 0.70": (
        r"\frac{N_f}{N_{\mathrm{ref},4}} = \frac{1}{s^4}\left(\frac{1}{a_i} - \frac{1}{a_c}\right), \\ Y_{\mathrm{Fed}}(u) = \sqrt{\sec\left(\frac{\pi u}{2}\right)}, \quad u = \frac{2a}{W} \le 0.70"
    ),

    # ---------------- TIME & GRAVITY (18 equations across 14 pages) ----------------
    "Δτ = g Δh T/c²,  V = |⟨ψ(τ₁)|ψ(τ₂)⟩| = |cos(ω Δτ/2)|": (
        r"\Delta\tau = \frac{g\, \Delta h\, T}{c^2}, \\ "
        r"V = \left| \langle \psi(\tau_1) | \psi(\tau_2) \rangle \right| = \left| \cos\!\left( \frac{\omega\, \Delta\tau}{2} \right) \right|"
    ),
    "φ = G m² t/(ħ d),  Δφ = φ_LR + φ_RL − φ_LL − φ_RR": (
        r"\phi = \frac{G m^2 t}{\hbar\, d}, \\ "
        r"\Delta\phi = \phi_{LR} + \phi_{RL} - \phi_{LL} - \phi_{RR}"
    ),
    "d²z/dτ² = −(A′(z)/2)(c dt/dτ)²,  A(z) = 1 + 2gz/c²  ⇒  a = −g": (
        r"\frac{d^2 z}{d\tau^2} = -\frac{A'(z)}{2}\left(c\frac{dt}{d\tau}\right)^2, \\ A(z) = 1 + \frac{2 g z}{c^2} \Longrightarrow a = -g"
    ),
    "ds² = −A(z) c² dt² + dz²,   A(z) = 1 + 2 g z / c²": (
        r"ds^2 = -A(z)\,c^2 dt^2 + dz^2, \\ A(z) = 1 + \frac{2 g z}{c^2}"
    ),
    "Δf/f ≈ (GM/c²)(1/R − 1/a)  −  GM/(2 a c²)      →   +45.65 µs/day − 7.21 µs/day = +38.44 µs/day": (
        r"\frac{\Delta f}{f} \approx \frac{G M}{c^2}\left(\frac{1}{R} - \frac{1}{a}\right) - \frac{G M}{2 a c^2}, \\ \longrightarrow\; +45.65\;\mu\mathrm{s/day} - 7.21\;\mu\mathrm{s/day} = +38.44\;\mu\mathrm{s/day}"
    ),
    "g₀₀ ≈ −(1 + 2Φ/c²),   G₀₀ = (8πG/c⁴) T₀₀,   T₀₀ ≈ ρc²   ⇒   ∇²Φ = 4πGρ": (
        r"g_{00} \approx -\left(1 + \frac{2\Phi}{c^2}\right), \quad G_{00} = \frac{8\pi G}{c^4} T_{00}, \\ T_{00} \approx \rho c^2 \Longrightarrow \nabla^2\Phi = 4\pi G\rho"
    ),
    "dΓ/dω = (2/3) G e² N² N_a / (π^{3/2} ε₀ c³ R0³ ω)    ⇒    z_s(R0) = a / R0³,  a ≈ 1.8 × 10⁻²⁹ m³": (
        r"\frac{d\Gamma}{d\omega} = \frac{2 G e^2 N^2 N_a}{3\pi^{3/2} \varepsilon_0 c^3 R_0^3 \omega}, \\ \Longrightarrow\; z_s(R_0) = \frac{a}{R_0^3}, \quad a \approx 1.8 \times 10^{-29}\;\mathrm{m}^3"
    ),
    "Ĥ|Ψ⟩⟩ = 0,   Ĥ = Ĥ_C ⊗ 1 + 1 ⊗ Ĥ_S,   |Ψ⟩⟩ = (1/√d) Σₙ |tₙ⟩ ⊗ e^{−iĤ_S tₙ}|ψ(0)⟩": (
        r"\hat{H}|\Psi\rangle\rangle = 0, \quad \hat{H} = \hat{H}_C \otimes 1 + 1 \otimes \hat{H}_S, \\ |\Psi\rangle\rangle = \frac{1}{\sqrt{d}}\sum_n |t_n\rangle \otimes e^{-i\hat{H}_S t_n}|\psi(0)\rangle"
    ),
    "T_U = ħa / (2π k_B c),   T_H = ħc³ / (8π G M k_B),   S_BH = k_B c³ A / (4 G ħ) = k_B A / (4 ℓ_P²)": (
        r"T_U = \frac{\hbar a}{2\pi k_B c}, \quad T_H = \frac{\hbar c^3}{8\pi G M k_B}, \\ S_{\mathrm{BH}} = \frac{k_B c^3 A}{4 G \hbar} = \frac{k_B A}{4 \ell_P^2}"
    ),
    "r_+ = (GM/c²)(1 + √(1 − χ²)),   A = 8π (GM/c²)² (1 + √(1 − χ²)),   Mc² = (κc² / 4πG) A + 2 Ω_H J": (
        r"r_+ = \frac{G M}{c^2}\left(1 + \sqrt{1 - \chi^2}\right), \\ A = 8\pi\left(\frac{G M}{c^2}\right)^2\left(1 + \sqrt{1 - \chi^2}\right), \\ M c^2 = \frac{\kappa c^2}{4\pi G} A + 2\Omega_H J"
    ),
    "β₀ − α₀γ₁ / (β₁ − α₁γ₂ / (β₂ − …)) = 0   ⇒   Mω_{220}(0.68) = 0.523975 − 0.081513 i": (
        r"\beta_0 - \frac{\alpha_0 \gamma_1}{\beta_1 - \frac{\alpha_1 \gamma_2}{\beta_2 - \cdots}} = 0, \\ \Longrightarrow\; M\omega_{220}(0.68) = 0.523975 - 0.081513\,i"
    ),
    "S(m, n) = Σ_{k=n+1}^{mn} 1/k − (m − 1)/(2n),   m ≤ n   (Page 1993)": (
        r"S(m, n) = \sum_{k=n+1}^{m n}\frac{1}{k} - \frac{m - 1}{2 n}, \\ m \le n\;(\text{Page 1993})"
    ),
    "[Ĥ_int, Π̂] = 0   ⇒   |ρ_{S,01}(N)| / |ρ_{S,01}(0)| = γ^N,   I(S : E_k) = h₂(γ^N) + h₂(γ^k) − h₂(γ^{N−k})": (
        r"[\hat{H}_{\mathrm{int}}, \hat{\Pi}] = 0 \Longrightarrow \frac{|\rho_{S,01}(N)|}{|\rho_{S,01}(0)|} = \gamma^N, \\ I(S : E_k) = h_2(\gamma^N) + h_2(\gamma^k) - h_2(\gamma^{N-k})"
    ),
    "Λ_sc(R, T_e, ε) = (8! · 8 ζ(9) c R⁶ / 9π) (k_B T_e / ħc)⁹ Re[(ε − 1)/(ε + 2)]²,   Γ_sc = Λ_sc Δx²": (
        r"\Lambda_{\mathrm{sc}}(R, T_e, \varepsilon) = \frac{8!\cdot 8\,\zeta(9)\,c R^6}{9\pi}\left(\frac{k_B T_e}{\hbar c}\right)^9, \\ \cdot \mathrm{Re}\left[\frac{\varepsilon - 1}{\varepsilon + 2}\right]^2, \quad \Gamma_{\mathrm{sc}} = \Lambda_{\mathrm{sc}}\,\Delta x^2"
    ),
    "Δτ(T) = −(2 G M_DM / c² v₀) [arsinh(v₀ T / b₁) − arsinh(v₀ T / b₂)]  →  −(2 G M_DM / c² v₀) ln(b₂ / b₁)": (
        r"\Delta\tau(T) = -\frac{2 G M_{\mathrm{DM}}}{c^2 v_0}\left[\mathrm{arsinh}\frac{v_0 T}{b_1} - \mathrm{arsinh}\frac{v_0 T}{b_2}\right], \\ \longrightarrow\; -\frac{2 G M_{\mathrm{DM}}}{c^2 v_0}\ln\frac{b_2}{b_1}"
    ),
    "δ(ν_A / ν_B) / (ν_A / ν_B) = ΔK_α d_e Φ_Pl cos(ω_φ t),   Φ_Pl = ħ √(8π G ρ_DM) / (m_φ c³)": (
        r"\frac{\delta(\nu_A / \nu_B)}{\nu_A / \nu_B} = \Delta K_\alpha\, d_e\, \Phi_{\mathrm{Pl}} \cos(\omega_\phi t), \\ \Phi_{\mathrm{Pl}} = \frac{\hbar\sqrt{8\pi G \rho_{\mathrm{DM}}}}{m_\phi c^3}"
    ),
    "Δh_char^mem = G E_rad / (c⁴ D_L),   Δh_+^mem(ι) = Δh_char^mem · sin²ι (17 + cos²ι) / 24,   ΔL / L₀ = (1/2) Δh_+^mem": (
        r"\Delta h_{\mathrm{char}}^{\mathrm{mem}} = \frac{G E_{\mathrm{rad}}}{c^4 D_L}, \\ \Delta h_+^{\mathrm{mem}}(\iota) = \Delta h_{\mathrm{char}}^{\mathrm{mem}}\cdot\frac{\sin^2\iota\,(17 + \cos^2\iota)}{24}, \\ \frac{\Delta L}{L_0} = \frac{1}{2}\Delta h_+^{\mathrm{mem}}"
    ),
    "Tr[6Y] = 2N_c − 4N_c + 2N_c − 6 + 6 = 0,   2 Tr[T_{SU(2)}²(6Y)] = N_c − 3 = 0,   Tr[(6Y)³] = −54(N_c − 3) = 0": (
        r"\mathrm{Tr}[6Y] = 2N_c - 4N_c + 2N_c - 6 + 6 = 0, \\ 2\,\mathrm{Tr}\left[T_{\mathrm{SU}(2)}^2(6Y)\right] = N_c - 3 = 0, \\ \mathrm{Tr}[(6Y)^3] = -54(N_c - 3) = 0"
    ),
}
