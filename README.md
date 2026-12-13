# Explicit Bilinear Multiplication Tensors for Finite-Field Jet Rings and Truncated/Cyclic Algebras over $\mathbb{F}_2$ and $\mathbb{F}_5$

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25141447.svg)](https://doi.org/10.5281/zenodo.25141447)

This release provides **16 explicitly verified bilinear multiplication tensors** (6 over $\mathbb{F}_2$ and 10 symmetric $U = V$ tensors over $\mathbb{F}_5$) for primary finite-field jet rings $\mathbb{F}_{q^m}[t]/(t^e) \cong \mathbb{F}_q[x]/(p(x)^e)$ and their truncated, cyclic, and negacyclic quotient algebras.

### Key Results

1. **New Upper Bound for Length-11 Truncated Multiplication over $\mathbb{F}_2$:**
   $$\mathbf{R}_{\mathbb{F}_2}\!\bigl(\mathrm{T}_{11}\bigr) \;\le\; \mathbf{35}, \qquad \mathrm{T}_{11} := \mathbb{F}_2[x]/(x^{11}),$$
   strictly improving the previously published upper bound of **36** (Cenk and Özbudak, *Theoretical Computer Science* 2011; listed as the best-known upper bound in Wang, arXiv:2603.07280v11, August 2026, Tables 1 and 6) and narrowing the open interval from $[27, 36]$ to **$[27, 35]$**.
2. **Primary Jet-Ring Upper Bounds over $\mathbb{F}_2$ Beating Compositional and Full-Product Bounds:**
   - $\mathbf{R}_{\mathbb{F}_2}\bigl(\mathbb{F}_8[t]/(t^2)\bigr) \le \mathbf{16}$ (improving the compositional bound $6 \times 3 = 18$ by $-2$ and the full-product bound $\mathbf{R}_{\mathbb{F}_2}(\mathrm{P}_6) \le 17$ [Mon05, Wan26] by $-1$), yielding by CRT an explicit **rank-35** tensor for $\mathrm{C}_{14} = \mathbb{F}_2[x]/(x^{14} - 1)$ (vs. compositional CRT $3 + 18 + 18 = 39$ and $\mathrm{P}_6$-CRT $3 + 17 + 17 = 37$).
   - $\mathbf{R}_{\mathbb{F}_2}^{\mathrm{sym}}\bigl(\mathbb{F}_{16}[t]/(t^2)\bigr) \le \mathbf{24}$ (symmetric $U = V$, improving the compositional bound $9 \times 3 = 27$ by $-3$ and $\mathbf{R}_{\mathbb{F}_2}(\mathrm{P}_8) \le 26$ [FH07, Wan26] by $-2$), yielding by CRT an explicit **symmetric rank-27** tensor for $\mathrm{C}_{10} = \mathbb{F}_2[x]/(x^{10} - 1)$ matching the Randriambololona (2012) / Wang (2026) Table 5 upper bound.
   - $\mathbf{R}_{\mathbb{F}_2}\bigl(\mathbb{F}_8[t]/(t^3)\bigr) \le \mathbf{28}$ (improving the compositional bound $6 \times 5 = 30$ by $-2$).
3. **Explicit Symmetric ($U = V$) Elliptic-Curve Jet-Ring and Cyclic/Negacyclic Tensors over $\mathbb{F}_5$:**
   Using Riemann–Roch evaluation on the maximal elliptic curve $E/\mathbb{F}_5 : y^2 = x^3 + 3x$ ($\#E(\mathbb{F}_5) = 10$ rational points and $N_2 = 5$ degree-2 places), we publish **10 explicit symmetric ($U = V$) bilinear tensors** realizing the genus-1 Chudnovsky–Randriambololona bound $\mathbf{R}_{\mathbb{F}_5}^{\mathrm{sym}} \le 3d - 5$ for $5 \le d \le 10$ across $\mathrm{T}_5$, $\mathbb{F}_{25}[t]/(t^3)$, $\mathbb{F}_{125}[t]/(t^2)$, $\mathbb{F}_{25}[t]/(t^4)$, $\mathbb{F}_{625}[t]/(t^2)$, $\mathbb{F}_{125}[t]/(t^3)$, and $\mathbb{F}_{25}[t]/(t^5)$ — strictly improving both compositional and $\mathbb{P}^1$-CRT upper bounds — together with explicit symmetric CRT corollaries for $\mathrm{C}_{15}$ (rank **35**), $\mathrm{C}_{15}^-$ (rank **35**), and $\mathrm{C}_{20}^-$ (rank **50**).

No claim of global optimality is made for any algebra in this release: all exact bilinear complexities remain open within their respective lower- and upper-bound intervals.

---

## 1. Summary of Verified Bilinear Tensors

All entries below are generated directly from `tensors/index.json` and independently checked over all $d^3$ structure constants (which proves exactness on all $q^{2d}$ input pairs by $\mathbb{F}_q$-bilinearity).

### 1.1 Binary Field ($\mathbb{F}_2$) Tensors

| File | $\mathbb{F}_2$-Algebra | Dim $d$ | Prior Published / Baseline Bounds | Rank $R$ | Sym ($U=V$) | $\mathrm{nnz}(U)$ | $\mathrm{nnz}(V)$ | $\mathrm{nnz}(W)$ |
|---|---|---:|---|---:|:---:|---:|---:|---:|
| `tensors/f2_t11_r35.txt` | `T_11 = F_2[x]/(x^11)` | 11 | LB 27 [Wan26]; prev UB 36 [CO11, Wan26] | **35** | No | 133 | 131 | 152 |
| `tensors/f2_f8_t2_r16.txt` | `F_8[t]/(t^2) ~= F_2[x]/((x^3+x+1)^2)` | 6 | Compositional 6*3 = 18; full product P_6 UB 17 [Mon05, Wan26] | **16** | No | 50 | 46 | 46 |
| `tensors/f2_c14_r35.txt` | `C_14 = F_2[x]/(x^14 - 1)` | 14 | Compositional CRT 3+18+18 = 39; P_6-CRT 3+17+17 = 37 | **35** | No | 268 | 264 | 263 |
| `tensors/f2_f16_t2_r24.txt` | `F_16[t]/(t^2) ~= F_2[x]/((x^4+x^3+x^2+x+1)^2)` | 8 | Compositional 9*3 = 27; full product P_8 UB 26 [FH07, Wan26] | **24** | Yes | 92 | 92 | 94 |
| `tensors/f2_c10_r27.txt` | `C_10 = F_2[x]/(x^10 - 1)` | 10 | LB 22 [Wan26]; UB 27 [Ran12, Wan26]; compositional CRT 3+27 = 30 | **27** | Yes | 132 | 132 | 145 |
| `tensors/f2_f8_t3_r28.txt` | `F_8[t]/(t^3) ~= F_2[x]/((x^3+x+1)^3)` | 9 | Compositional 6*5 = 30 | **28** | No | 108 | 109 | 114 |

### 1.2 Prime Field ($\mathbb{F}_5$) Symmetric ($U = V$) Tensors

| File | $\mathbb{F}_5$-Algebra | Dim $d$ | Prior / Baseline Comparison | Rank $R$ | Sym ($U=V$) | $\mathrm{nnz}(U)$ | $\mathrm{nnz}(V)$ | $\mathrm{nnz}(W)$ |
|---|---|---:|---|---:|:---:|---:|---:|---:|
| `tensors/f5_t5_sym_r10.txt` | `T_5 = F_5[x]/(x^5) ~= C_5 ~= C_5^-` | 5 | Explicit symmetric E/F_5 realization (10 rational points); P_4+2 = 10 | **10** | Yes | 39 | 39 | 35 |
| `tensors/f5_f25_t3_sym_r13.txt` | `F_25[t]/(t^3) ~= F_5[x]/((x^2-2)^3)` | 6 | Compositional 3*5 = 15; P^1-CRT P_6 = 14; realizes E/F_5 bound 3d-5 = 13 | **13** | Yes | 63 | 63 | 57 |
| `tensors/f5_f125_t2_sym_r13.txt` | `F_125[t]/(t^2) ~= F_5[x]/((x^3+3x+3)^2)` | 6 | Compositional 5*3 = 15; P^1-CRT P_6 = 14; realizes E/F_5 bound 3d-5 = 13 | **13** | Yes | 63 | 63 | 64 |
| `tensors/f5_f25_t4_sym_r19.txt` | `F_25[t]/(t^4) ~= F_5[x]/((x^2-2)^4)` | 8 | Compositional 3*7 = 21; P^1-CRT P_8 = 20; realizes E/F_5 bound 3d-5 = 19 | **19** | Yes | 123 | 123 | 108 |
| `tensors/f5_f625_t2_sym_r19.txt` | `F_625[t]/(t^2) ~= F_5[x]/((x^4+2)^2)` | 8 | Compositional 8*3 = 24; P^1-CRT P_8 = 20; realizes E/F_5 bound 3d-5 = 19 | **19** | Yes | 121 | 121 | 118 |
| `tensors/f5_f125_t3_sym_r22.txt` | `F_125[t]/(t^3) ~= F_5[x]/((x^3+3x+3)^3)` | 9 | Compositional 5*5 = 25; P^1-CRT P_9 = 23; realizes E/F_5 bound 3d-5 = 22 | **22** | Yes | 161 | 161 | 156 |
| `tensors/f5_f25_t5_sym_r25.txt` | `F_25[t]/(t^5) ~= F_5[x]/((x^2-2)^5)` | 10 | Compositional 3*9 = 27; P^1-CRT P_10 = 26; realizes E/F_5 bound 3d-5 = 25 | **25** | Yes | 169 | 169 | 203 |
| `tensors/f5_c15_sym_r35.txt` | `C_15 = F_5[x]/(x^15 - 1)` | 15 | Compositional CRT 10+27 = 37; P^1-CRT 10+26 = 36 | **35** | Yes | 390 | 390 | 416 |
| `tensors/f5_c15_neg_sym_r35.txt` | `C_15^- = F_5[x]/(x^15 + 1)` | 15 | Compositional CRT 10+27 = 37; P^1-CRT 10+26 = 36 | **35** | Yes | 414 | 414 | 427 |
| `tensors/f5_c20_neg_sym_r50.txt` | `C_20^- = F_5[x]/(x^20 + 1)` | 20 | Compositional CRT 27+27 = 54; P^1-CRT 26+26 = 52 | **50** | Yes | 676 | 676 | 812 |

---

## 2. Algebraic Structure, Isomorphisms, and CRT Corollaries

### 2.1 Characteristic-2 Primary Decompositions

Over $\mathbb{F}_2$, Frobenius squaring forces every even-length cyclic polynomial to factor into squares of irreducible polynomials:

- **Length-14 cyclic convolution ($\mathrm{C}_{14}$):**
  $$x^{14} - 1 \;=\; (x^7 - 1)^2 \;=\; (x + 1)^2 (x^3 + x + 1)^2 (x^3 + x^2 + 1)^2.$$
  Because $x \mapsto x + 1$ maps $(x^3 + x + 1)^2 = x^6 + x^2 + 1$ isomorphically onto $(x^3 + x^2 + 1)^2 = x^6 + x^4 + 1$, the Chinese Remainder Theorem gives $\mathrm{C}_{14} \cong \mathrm{T}_2 \times \mathbb{F}_8[t]/(t^2) \times \mathbb{F}_8[t]/(t^2)$. Combining the rank-3 tensor for $(x+1)^2$ with two isomorphic copies of our rank-16 $\mathbb{F}_8[t]/(t^2)$ tensor produces `tensors/f2_c14_r35.txt` of rank $3 + 16 + 16 = \mathbf{35}$.
- **Length-10 cyclic convolution ($\mathrm{C}_{10}$):**
  $$x^{10} - 1 \;=\; (x^5 - 1)^2 \;=\; (x + 1)^2 (x^4 + x^3 + x^2 + x + 1)^2,$$
  so $\mathrm{C}_{10} \cong \mathrm{T}_2 \times \mathbb{F}_{16}[t]/(t^2)$. Combining the symmetric rank-3 tensor for $(x+1)^2$ with our symmetric rank-24 tensor `tensors/f2_f16_t2_r24.txt` gives the explicit symmetric rank-27 tensor `tensors/f2_c10_r27.txt`.
- **Jet-ring isomorphism:** For any separable irreducible polynomial $p(x) \in \mathbb{F}_q[x]$ of degree $m$, Hensel lifting produces a unique root $\alpha(x) \in \mathbb{F}_q[x]/(p(x)^e)$ satisfying $p(\alpha) \equiv 0 \pmod{p^e}$ and $\alpha \equiv x \pmod{p}$, giving the canonical $\mathbb{F}_q$-algebra isomorphism
  $$\Phi : \mathbb{F}_{q^m}[t]/(t^e) \;\xrightarrow{\;\sim\;}\; \mathbb{F}_q[x]/(p(x)^e), \qquad \Phi(\bar{x}^i t^k) = \alpha(x)^i p(x)^k \bmod p(x)^e.$$

### 2.2 Elliptic-Curve Riemann–Roch Realizations over $\mathbb{F}_5$

Consider the maximal elliptic curve over $\mathbb{F}_5$:

$$E/\mathbb{F}_5 : y^2 = x^3 + 3x,$$

which attains the Hasse–Weil upper bound with $\#E(\mathbb{F}_5) = 10$ rational points ($\mathcal{O}_\infty$ together with $(0,0), (1,\pm 2), (2,\pm 2), (3,\pm 1), (4,\pm 1)$) and $N_2 = (20 - 10)/2 = 5$ places of degree 2 (including the ramified 2-torsion place $y = 0, x^2 + 3 = 0$).

For any jet ring $A = \mathbb{F}_{5^m}[t]/(t^e)$ of dimension $d = me \in \{5, 6, 8, 9, 10\}$:
1. Choose a place $Q$ of degree $m$ on $E$ and set $D = eQ$ ($\deg D = d$), so $\mathcal{O}_{E,Q}/\mathfrak{m}_Q^e \cong \mathbb{F}_{5^m}[t]/(t^e)$.
2. Choose a rational point $P_0 \in E(\mathbb{F}_5) \setminus \{\mathcal{O}_\infty\}$ and define $G = (d + 1)\mathcal{O}_\infty - P_0$ ($\deg G = d$) such that $G \not\sim D$ in $\mathrm{Pic}^0(E)$. By Riemann–Roch on genus $g = 1$, $\ell(G - D) = 0$, so evaluation $\mathrm{ev}_D : L(G) \xrightarrow{\sim} A$ is an $\mathbb{F}_5$-linear isomorphism.
3. Products of elements in $L(G)$ lie in $L(2G)$ ($\dim L(2G) = 2d$). Evaluating at all 10 rational places (using the first derivative at $P_0$ and the leading pole coefficient at $\mathcal{O}_\infty$) together with $k = d - 5$ places of degree 2 (each evaluated via the symmetric rank-3 multiplication algorithm for $\mathbb{F}_{25}/\mathbb{F}_5$) yields an injective evaluation map whenever $2G \not\sim S$, producing a **symmetric ($U = V$) bilinear tensor** of rank
   $$R = 10 + 3(d - 5) = 3d - 5.$$

By characteristic-5 Frobenius factorization, this immediately induces explicit symmetric CRT tensors for:
- $\mathrm{C}_{15} = \mathbb{F}_5[x]/(x^{15} - 1) = (x - 1)^5 (x^2 + x + 1)^5 \cong \mathrm{T}_5 \times \mathbb{F}_{25}[t]/(t^5)$: symmetric rank $10 + 25 = \mathbf{35}$ (`tensors/f5_c15_sym_r35.txt`), using the affine isomorphism $x \mapsto 2y + 1$ mapping $x^2 - 2$ to $4(y^2 + y + 1)$.
- $\mathrm{C}_{15}^- = \mathbb{F}_5[x]/(x^{15} + 1) = (x + 1)^5 (x^2 - x + 1)^5 \cong \mathrm{T}_5 \times \mathbb{F}_{25}[t]/(t^5)$: symmetric rank $10 + 25 = \mathbf{35}$ (`tensors/f5_c15_neg_sym_r35.txt`), using $x \mapsto 2y - 1$.
- $\mathrm{C}_{20}^- = \mathbb{F}_5[x]/(x^{20} + 1) = (x^2 - 2)^5 (x^2 - 3)^5 \cong \mathbb{F}_{25}[t]/(t^5) \times \mathbb{F}_{25}[t]/(t^5)$: symmetric rank $25 + 25 = \mathbf{50}$ (`tensors/f5_c20_neg_sym_r50.txt`), using $x \mapsto 2y$ mapping $x^2 - 2$ to $4(y^2 - 3)$.

---

## 3. Sample Explicit Tensors

### 3.1 Rank-16 Tensor for $\mathbb{F}_8[t]/(t^2) \cong \mathbb{F}_2[x]/(x^6 + x^2 + 1)$ (`tensors/f2_f8_t2_r16.txt`)

```text
# Explicit Bilinear Multiplication Tensor over F_2
# Algebra: F_8[t]/(t^2) ~= F_2[x]/((x^3+x+1)^2)
# Modulus (c_0..c_6): 1 0 1 0 0 0 1
# Dimension: 6 | Rank: 16 | Symmetric (U=V): No
# Format: u_0..u_5 v_0..v_5 w_0..w_5 (entries in F_2)
110010 101100 011001
101110 000010 000011
100101 011100 000110
100100 000110 101010
101010 001110 010110
100101 000001 001101
111000 001101 010011
110011 110100 111101
111111 001011 111001
011100 001001 111010
100001 011001 100010
000010 101110 011010
110001 011100 001101
101111 111111 000100
011000 100000 001100
010011 110111 111000
```

### 3.2 Symmetric Rank-13 Tensor for $\mathbb{F}_{25}[t]/(t^3) \cong \mathbb{F}_5[x]/((x^2 - 2)^3)$ (`tensors/f5_f25_t3_sym_r13.txt`)

```text
# Explicit Bilinear Multiplication Tensor over F_5
# Algebra: F_25[t]/(t^3) ~= F_5[x]/((x^2-2)^3)
# Modulus (c_0..c_6): 2 0 2 0 4 0 1
# Dimension: 6 | Rank: 13 | Symmetric (U=V): Yes
# Format: u_0..u_5 v_0..v_5 w_0..w_5 (entries in F_5)
220211 220211 420010
010140 010140 143032
331402 331402 412103
224302 224302 302014
300231 300231 222010
103442 103442 211334
240214 240214 422010
012012 012012 440004
442334 442334 304410
440131 440131 240130
411222 411222 432232
211343 211343 111403
122010 122010 302044
```

---

## 4. Independent Verification

A standalone zero-dependency Python 3 verifier is bundled. For every tensor in `tensors/index.json`, it verifies the SHA-256 digest, checks exact metadata and zero-dead-term invariants, exhaustively checks all $d^3$ structure constants over $\mathbb{F}_q$, evaluates 256 deterministic random polynomial products mod $M(x)$, and runs a mandatory last-term mutation control that must fail:

```bash
sha256sum -c SHA256SUMS
python3 verify_jet_ring_tensors.py
```

---

## 5. References

- **[AGW91]** A. Averbuch, Z. Galil, and S. Winograd, *"Classification of all the minimal bilinear algorithms for computing the coefficients of the product of two polynomials modulo a polynomial. Part II: The algebra $G[u]/\langle Q^l\rangle$"*, Theoretical Computer Science 86(2), pp. 143–203, 1991.
- **[Blä05]** M. Bläser, *"A complete characterization of the algebras of minimal bilinear complexity"*, SIAM Journal on Computing 34(2), pp. 277–298, 2005.
- **[CO11]** M. Cenk and F. Özbudak, *"Multiplication of polynomials modulo $x^n$"*, Theoretical Computer Science 412(29), pp. 3451–3462, 2011.
- **[FH07]** H. Fan and M. A. Hasan, *"Comments on 'Five, six, and seven-term Karatsuba-like formulae'"*, IEEE Transactions on Computers 56(5), pp. 716–717, 2007.
- **[Mon05]** P. L. Montgomery, *"Five, six, and seven-term Karatsuba-like formulae"*, IEEE Transactions on Computers 54(3), pp. 362–369, 2005.
- **[Ran12]** H. Randriambololona, *"Bilinear complexity of algebras and the Chudnovsky–Chudnovsky interpolation method"*, Journal of Complexity 28(4), pp. 489–517, 2012 (arXiv:1107.0336).
- **[Wan26]** C. Wang, *"Automated Lower Bounds for Bilinear Complexity over Finite Fields"*, arXiv:2603.07280v11, August 2026.
