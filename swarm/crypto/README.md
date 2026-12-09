# Cryptanalysis bench

`bench.py` runs every attack on this machine and prints measured numbers:

- AES-128 differential fault analysis, 8 faulty ciphertexts, full key recovery.
- AES-128 DFA other fault totals: 7 faults (0/11 recover), 9 faults (2/18 recover).
- AES-128 DFA round-10 input fault: 0% recovery below 16 faults, ~100% at 32 faults (no MixColumns in final round).
- RSA-2048 Bellcore fault, full private-key recovery from one faulty signature (s_p component fault and q_inv recombination-coefficient fault).
- RSA-2048 d_p CRT-exponent fault, full private-key recovery from one faulty signature (single-bit fault in d = d mod (p-1)).
- RSA-2048 CRT multiplication fault, 0/200 key recoveries — the q*h multiplication step is immune to Bellcore attack (gcd always 1), distinct from both h fault (recovers) and addition fault (immune).
- DSA-2048 nonce reuse, private key from two signatures.
- SHA-256 diffusion by round count, one-bit input difference.
- SHA-256 reduced-round differential: fixed one-bit input difference is
  deterministic at 1 round, biased at 2 rounds, uniform by 3 rounds.
- SHA-256 two-bit differential search: all 496 two-bit input differences in
  message word 0 tested at 3 rounds; none show bias (0/496).
- SHA-256 two-bit word-1 search: all 496 two-bit input differences in
  message word 1 tested at 2 rounds; all biased (496/496).
- SHA-256 cross-word two-bit search: all 1024 two-bit diffs split across
  words 0 and 1 (one bit in each) tested at 2 rounds; 38/1024 biased
  (3.7%), 4.6x more than within-word word-0@2r (4/496 = 0.8%).  Splitting
  the difference across words INCREASES bias — bias is not word-localized.
- SHA-256 two-bit differential IV-dependence: cross-word two-bit diffs at
  2 rounds tested with two IVs (standard SHA-256 vs SHA-224), same messages
  for both.  SHA-256 IV: 44/1024 biased (4.3%), SHA-224 IV: 31/1024 biased
  (3.0%), only 12/1024 biased with BOTH IVs (32 SHA-256-only, 19 SHA-224-only).
  Differential bias is strongly IV-dependent — most biased diffs are IV-specific,
  not a general property of the compression function.
- SHA-256 weight-6 position-collapse map: all C(32,6)=906192 six-bit input
  differences.  Word 0@1r = 986/906192 (d=1), word 1@2r = 16/906192,
  word 2@3r = 20/906192, word 3@4r = 23/906192 (all d=1, residual ~20/906192
  for words 1-3).  Word 0@2r = 0/906192 (d=2) is a d-effect (extra diffusion
  round), NOT a word-position effect.  Position-collapse is NOT binary: word 0
  at d=1 shows ~50x MORE bias than words 1-3.  The map is graded by d = r-k,
  not word index.  (Falsified claim: "word 0 uniquely collapses.")
  Carry-pair structure: weight-4 word-0@1r = 39/2283 (1.7%), weight-5 = 18/556 (3.2%),
  weight-6 = 53/986 (5.4%) of biased diffs contain the 2-bit carry-chain pair (20,21).
  The carry rate increases monotonically with weight (1.7% -> 3.2% -> 5.4%).
  At weight 6 d=1, carry-pair rate by word position: word 0@1r = 5.4%,
  word 1@2r = 13.0%, word 2@3r = 5.0%, word 3@4r = 4.3%.  Carry-pair bias is
  NOT word-0-specific (word 1 EXCEEDS word 0), so carry-chain structure is a
  general but sparse feature across word positions, not a unique driver tied
  to word-0 position.  What differs is the count of biased diffs (word 0 ~50x
  more than words 1-3), not the carry-pair rate.  The carry hypothesis does
  NOT extend cleanly to lower weights; the carry-chain pattern is weight-specific
  and sparse, not a universal driver of residual bias.  At weight 4 d=1, carry-pair
  rate is flat across word positions: word 0@1r = 1.7%, word 1@2r = 1.4%,
  word 2@3r = 1.8%, word 3@4r = 2.9% (vs weight 6: 5.4%, 13.0%, 5.0%, 4.3%).
  Carry-pair rate is weight-dependent (rises with weight) but position-independent
  (flat within a weight) at weight 4 (~1.4-2.9%).  At weight 5, carry-pair rate
  shows a THIRD pattern: 0% (w1), 4.3% (w2), 8.0% (w3) — rising from w1 to w3
  with a dip at w1 (0%) vs w0 (3.2%).  At weight 6, carry-pair rate is variable
  (4.3-13.0%) with w1 exceeding w0.  The transition from flat (w4) to variable
  (w6) is NOT a simple step; weight 5 has its own rising structure.
  At weight 3 d=1 (~4950 biased diffs/word, 200x more than weight 5),
  carry-pair rate is 0.60-0.61% for ALL words 0-3 (exactly 30 carry-pair
  diffs each) — extending the monotonic weight trend downward: 0.60% (w3)
  < 1.7% (w4) < 3.2% (w5) < 5.4% (w6).  The exactly-30 invariant across
  all four words is strong evidence of a deterministic structural quantity,
  not Poisson noise (which would give 30±5.5 per word).
  Adjacent-pair control: at weight 6 d=1 word 0@1r, carry-pair (20,21)
  appears in 47/963 = 4.88% of biased diffs, but the adjacent pair (30,31)
  appears in 82/963 = 8.52% — (20,21) is NOT the unique maximum among the
  31 adjacent bit pairs.  Carry-chain is therefore not a uniquely special
  driver of residual bias; adjacent-pair enrichment is a broader position
  effect, not a carry-specific mechanism.
  Adjacent-pair control at weight 4 d=1 word 0@1r: carry-pair (20,21)
  appears in 3/253 = 1.19% of biased diffs, but adjacent pair (30,31)
  appears in 16/253 = 6.32% — (30,31) dominates at weight 4.
  Adjacent-pair control at weight 5 d=1 word 0@1r: carry-pair (20,21)
  appears in 18/556 = 3.24% of biased diffs, but adjacent pair (0,1)
  appears in 40/556 = 7.19% — the BOTTOM pair (0,1) dominates at weight 5,
  NOT (30,31).  The dominant adjacent pair is weight-dependent: (30,31) at
  weights 4 and 6, but (0,1) at weight 5.  Carry-chain is not a uniquely
  special driver at any weight; adjacent-pair enrichment is a broader
  position effect whose dominant position varies with input weight.
  d=2 collapse map (weight 6): word 0@2r = 0/906192, word 1@3r = 0/906192,
  word 2@4r = 0/906192, word 3@5r = 0/906192 (all collapse at d=2).  Weight 5 d=2: word 0@2r = 0/201376,
  word 1@3r = 0/201376, word 2@4r = 0/201376, word 3@5r = 0/201376 (collapse
  extends to all four words at weight 5).  Weight 4 d=2: word 0@2r = 0/35960,
  word 1@3r = 0/35960, word 2@4r = 0/35960, word 3@5r = 0/35960 (collapse
  extends to all four words at weight 4).  Weight 3 d=2: word 0@2r = 1/4960 (full 200 samples,
  unique to word 0), word 1@3r = 0/4960, word 2@4r = 0/4960, word 3@5r =
  0/4960 (full 200 samples each; words 1-3 all collapse, the 1/4960 residual
  is unique to word 0).  Weight-3 d=2 carry-pair test: the single biased
  diff at word 0@2r is (10,11,12) -- an adjacent-bit trio, NOT the carry
  pair (20,21).  The carry-chain hypothesis (that (20,21) drives residual
  bias) holds at weight 2 d=2 but FAILS at weight 3 d=2.  Weight 2 d=2:
  word 0@2r = 4/496 (500 samples) — ALL
  four biased diffs are adjacent-bit pairs (4,5),(5,6),(12,13),(20,21);
  carry-chain pair (20,21) among them, connecting low-weight d=2 residual
  bias to the weight-4..6 carry-pair structure (rate rises 1.7% -> 3.2% -> 5.4%).
  Floor check: weight-4 word 0@2r at 50 samples (no
  early exit) = 0/35960, consistent with genuine collapse at 10x the 5-sample
  floor depth (200 samples = ~134s, over the 60s bench budget).  d=3 collapse map: weights 2-5 all show 0 or less.
  (weight 2: 0/496, weight 3: 0/4960, weight 4: 0/35960, weight 5: 0/201376,
  weight 6: 0/906192).  d>=3 is universally collapsed for weights 2-6.  d=4 collapse: weight 6
  word 0@4r = 0/906192 (first exhaustive check at d=4 for weight 6).  Position-0 d=1 bias
  (word 0@1r) decreases monotonically with weight: weight-4 = 2283/35960 (6.35%),
  weight-5 = 556/201376 (0.28%), weight-6 = 986/906192 (0.11%).  At d=1 the word index is always
  k = r-1, so position and absolute round are perfectly confounded; the d=1
  residual COUNT is weight-dependent but position-independent for words 1+:
  weight-4 words 1-3 = 222, 225, 206 (~218 constant) and weight-6 words 1-3 =
  16, 20, 23 (~20 constant), weight-5 word 2@3r = 22/201376 and word 3@4r =
  31/201376.  The residual count is roughly position-independent within a weight,
  not a rate.
- Pollard rho factoring growth from 32 to 56 bits, extrapolated to 2048 bits.
- ECDLP: BSGS vs Pollard rho operation count comparison on 14-18 bit
  prime-field curves, 32 qualifying instances.  Measured rho_ops / bsgs_ops
  ratio = 2.11x (theory: ~1.5-2x).  BSGS uses fewer group operations in
  84% of instances (27/32), at the cost of O(sqrt(n)) memory.  Confirms that
  for small curves, BSGS is more operation-efficient than rho, though neither
  scales to 256-bit curves.

Run it with:

```sh
python3 swarm/crypto/bench.py
```

A row is only real if it prints `PASS` after a genuine key recovery or a
measured number. Never add a row that asserts a break without the recovery.

## The live frontier, December 2026

On 2 December 2026 the NSA told National Security Systems operators to
accelerate the move to post-quantum cryptography because frontier AI companies
had disclosed discoveries that affect some cryptography in use. The same day,
the NSA, CISA and the White House cyber office said the discoveries do not
present an immediate and widespread threat. Eight companies — Amazon,
Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle — backed the
migration. No algorithm, key size, paper or demonstration has been published.

The only concrete technical signal is the NSA advisory's inventory line: flag
elliptic curves other than P-384 or P-521 for ECDH/ECDSA, plus EdDSA. Read
plainly, that points at P-256, X25519 and Ed25519, the 256-bit curves, and it
does not name RSA. Cloudflare's CEO went further on X — "assume anything that
uses RSA or Elliptic Curve cryptography" — then deleted the follow-up that said
"there are things worse than that" than cracking RSA-2048.

So the open question is narrow and measurable: does the best known classical
attack on 256-bit elliptic-curve discrete logarithms cost less than the
2^128 steps that Pollard rho implies, and does any published speedup survive at
full size? A bench row for this is worth more than another paragraph of alarm.

## Rules for a new row

- Novelty first. A row must answer an open question that no published paper answers;
  restating a known attack is calibration and does not count as a row.
- Name the closest prior art, the exact gap and the measurement that closes the gap
  in one sentence before adding the row. If the gap is empty, pick another question.
- Measure on the smallest instance that shows the effect, then state the
  extrapolation and the model behind it.
- A reduced-round or reduced-size success is not a break of the deployed
  primitive. Say which one the row proves.
- Keep every row under a minute, offline at run time, no network at run time. Prefer C++, Rust, or raw x86 for speed. Keep all compile artefacts in the repo (do not delete intermediate object files, binaries, or build outputs).
- Research may use the network: fetch papers, check prior art, and cite the
  closest known result before calling anything new.
- Commit the row with the measured output in the commit message.
