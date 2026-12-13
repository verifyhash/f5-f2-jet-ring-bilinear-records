#!/usr/bin/env python3
"""
Standalone zero-dependency verifier for explicit bilinear multiplication tensors
over F_2 and F_5 (jet rings F_{q^d}[t]/(t^e) and truncated/cyclic/negacyclic rings).

For each tensor listed in tensors/index.json, this script verifies:
  1. SHA-256 digest and metadata consistency (field, dimension, rank, symmetry, nnz).
  2. Absence of zero (dead) rank-1 terms.
  3. Exact agreement on all d^3 structure constants:
       sum_{r=1}^R u_{r,i} * v_{r,j} * w_{r,k} == [x^k](x^{i+j} mod M(x))  in F_q
     for all 0 <= i, j, k < d (which proves exactness on all q^{2d} pairs by bilinearity).
  4. 256 deterministic random polynomial multiplication tests mod M(x).
  5. Mandatory last-term mutation control (perturbing term R must break exactness).
"""
import hashlib
import json
import pathlib
import random
import sys

ROOT = pathlib.Path(__file__).resolve().parent


def poly_trim(a):
    while a and a[-1] == 0:
        a.pop()
    return a


def poly_mul(a, b, q):
    if not a or not b:
        return []
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if not x:
            continue
        for j, y in enumerate(b):
            if y:
                r[i + j] = (r[i + j] + x * y) % q
    return poly_trim(r)


def poly_mod(a, m, q):
    a = [x % q for x in a]
    dm = len(m) - 1
    inv_lead = pow(m[-1] % q, q - 2, q)
    while len(a) > dm:
        c = (a[-1] * inv_lead) % q
        if c:
            off = len(a) - 1 - dm
            for i in range(dm + 1):
                a[off + i] = (a[off + i] - c * m[i]) % q
        a.pop()
    return poly_trim(a)


def load_tensor(path, q, d):
    terms = []
    for raw in path.read_text().splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        parts = s.split()
        if len(parts) != 3:
            raise ValueError(f"Expected 3 columns in {path.name}, got {len(parts)}")
        u = [int(ch) for ch in parts[0]]
        v = [int(ch) for ch in parts[1]]
        w = [int(ch) for ch in parts[2]]
        if len(u) != d or len(v) != d or len(w) != d:
            raise ValueError(f"Dimension mismatch in {path.name}")
        if any(not (0 <= x < q) for x in u + v + w):
            raise ValueError(f"Entry out of range for F_{q} in {path.name}")
        if not any(u) or not any(v) or not any(w):
            raise ValueError(f"Dead (zero) rank-1 term found in {path.name}")
        terms.append((u, v, w))
    return terms


def check_all_structure_constants(q, mod_coeffs, terms):
    d = len(mod_coeffs) - 1
    for i in range(d):
        for j in range(d):
            want = poly_mod([0] * (i + j) + [1], mod_coeffs, q)
            want += [0] * (d - len(want))
            got = [0] * d
            for u, v, w in terms:
                c = (u[i] * v[j]) % q
                if c:
                    for k in range(d):
                        got[k] = (got[k] + c * w[k]) % q
            if got != want:
                return False, (i, j, got, want)
    return True, None


def eval_bilinear(q, d, terms, a, b):
    out = [0] * d
    for u, v, w in terms:
        su = sum(u[i] * a[i] for i in range(d)) % q
        if not su:
            continue
        sv = sum(v[j] * b[j] for j in range(d)) % q
        if not sv:
            continue
        p = (su * sv) % q
        for k in range(d):
            if w[k]:
                out[k] = (out[k] + p * w[k]) % q
    return out


def main():
    index_path = ROOT / "tensors" / "index.json"
    idx = json.loads(index_path.read_text())
    entries = idx["tensors"]
    assert len(entries) == idx["count"], "index.json count mismatch"

    rng = random.Random(20261213)
    for entry in entries:
        fpath = ROOT / entry["file"]
        raw = fpath.read_bytes()
        sha = hashlib.sha256(raw).hexdigest()
        assert sha == entry["sha256"], f"SHA-256 mismatch for {entry['file']}"

        q = entry["field_q"]
        d = entry["dim"]
        mod_coeffs = entry["modulus_coeffs"]
        assert len(mod_coeffs) == d + 1 and mod_coeffs[-1] == 1

        terms = load_tensor(fpath, q, d)
        assert len(terms) == entry["rank"], f"Rank mismatch for {entry['file']}"
        sym = all(u == v for u, v, _ in terms)
        assert sym == entry["symmetric"], f"Symmetry flag mismatch for {entry['file']}"
        nnz_u = sum(sum(1 for x in u if x) for u, _, _ in terms)
        nnz_v = sum(sum(1 for x in v if x) for _, v, _ in terms)
        nnz_w = sum(sum(1 for x in w if x) for _, _, w in terms)
        assert (nnz_u, nnz_v, nnz_w) == (entry["nnz_U"], entry["nnz_V"], entry["nnz_W"]), (
            f"nnz mismatch for {entry['file']}"
        )

        # 1. Exhaustive d^3 structure-constant verification
        ok, err = check_all_structure_constants(q, mod_coeffs, terms)
        assert ok, f"Structure-constant failure on {entry['file']}: {err}"

        # 2. 256 random polynomial multiplication tests
        for _ in range(256):
            a = [rng.randrange(q) for _ in range(d)]
            b = [rng.randrange(q) for _ in range(d)]
            got = eval_bilinear(q, d, terms, a, b)
            want = poly_mod(poly_mul(a, b, q), mod_coeffs, q)
            want += [0] * (d - len(want))
            assert got == want, f"Random multiplication failure on {entry['file']}"

        # 3. Last-term must-fail mutation control
        mut_terms = [(u[:], v[:], w[:]) for u, v, w in terms]
        u_last, v_last, w_last = mut_terms[-1]
        w_last[0] = (w_last[0] + 1) % q
        ok_mut, _ = check_all_structure_constants(q, mod_coeffs, mut_terms)
        assert not ok_mut, f"Mutation control unexpectedly passed on {entry['file']}"

        print(
            f"[PASS] {entry['file']:36s} | F_{q} | d={d:2d} | R={len(terms):2d} | "
            f"sym={'Yes' if sym else 'No ':3s} | nnz=({nnz_u:3d},{nnz_v:3d},{nnz_w:3d}) | "
            f"d^3={d**3:4d} + 256 rand + mut-fail"
        )

    print(f"\nALL {len(entries)} EXPLICIT BILINEAR TENSORS VERIFIED EXACTLY (0 FAILURES).")


if __name__ == "__main__":
    main()
