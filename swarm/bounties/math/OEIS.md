# OEIS status of our jump sequences

Last checked 2026-12-10.

## Sequences

| r, k | jump sequence | in OEIS? |
|---|---|---|
| r=3, k=1..7 | 1, 2, 5, 12, 24, 46, 83 | no |
| r=4, k=1..7 | 1, 2, 6, 16, 42, 101, 212 | no (6-term coincidence with A143123, diverges at 241 vs our 212) |
| r=5, k=1..6 | 1, 2, 7, 23, 73, 201 | no |
| r=6, k=1..6 | 1, 2, 8, 29, 114, 357 | no (5-term coincidence with A150993, diverges at 773) |
| r=7, k=1..5 | 1, 2, 9, 38, 168 | no |
| r=8, k=1..5 | 1, 2, 10, 46, 230 | no |
| r=9, k=1..5 | 1, 2, 11, 57, 313 | no |

## The one real match

A227589, "Maximum label within a minimal labeling of n identical 4-sided dice yielding the most possible sums." Its data is `1, 4, 7, 12, 16, 23, 29, 38, 46, 57, 67, 80, 92, 107, 121, 138, 154, 173, 191, 212, ...`. From index 3 onward this is our k=4 formula `(r²+r+4)/2 + 2·⌊(r+1)/2⌋`. The dice problem and our problem are the same object, so k=4 is classical.

## What survives as a novelty claim

- The B_4 jump sequence `1, 2, 6, 16, 42, 101, 212` is not in OEIS. The 212 term is the first value that any search has produced.
- The B_3, B_5, B_6, B_7, B_8 and B_9 jump sequences are not in OEIS.
- The k=3 closed form (jump point = r + 2) and the k=4 closed form are classical or at least known; present them as observations with proofs, never as new results.
- The 212 witness `{1, 5, 35, 82, 196, 207, 212}` is new.

## What does not survive

- Any claim that the k=4 formula is new. Cite A227589.
- Any claim that the k=3 formula is new. It is folklore.

## Notes for the theory lane

The frontier is unchanged: Cilleruelo 1.576 (2001) then Green 1.518 (2001). The 2016 paper is Timmons, handles g≥2 only, and is worse at g=1. See swarm/prompts/theory-a.txt.
