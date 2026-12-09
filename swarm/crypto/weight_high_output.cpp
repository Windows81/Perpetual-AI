// SHA-256 first-round output weight distribution for high-weight (5-bit, 6-bit)
// input differences. Measures the rare biased diffs at d=1 (1 round).
//
// For each weight-w input difference in message word 0, test 100 random messages.
// If multiplicity > 1 (biased), record the Hamming weight of the most common
// output difference. Report: total biased, mean output weight, weight histogram.
//
// Deterministic: fixed RNG seeds per diff index.
// Compile: g++ -O2 -o weight_high_output weight_high_output.cpp

#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <map>
#include <algorithm>

static const uint32_t K[1] = { 0x428a2f98 };

static uint32_t rotr(uint32_t x, int n) { return (x >> n) | (x << (32 - n)); }
static uint32_t Sigma0(uint32_t x) { return rotr(x,2) ^ rotr(x,13) ^ rotr(x,22); }
static uint32_t Sigma1(uint32_t x) { return rotr(x,6) ^ rotr(x,11) ^ rotr(x,25); }
static uint32_t Ch(uint32_t e, uint32_t f, uint32_t g) { return (e & f) ^ (~e & g); }
static uint32_t Maj(uint32_t a, uint32_t b, uint32_t c) { return (a & b) ^ (a & c) ^ (b & c); }

// SHA-256 IV (standard)
static const uint32_t IV[8] = {
    0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a,
    0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19
};

// One round of SHA-256 compression. Returns 8 state words.
static void sha256_round1(const uint32_t msg[16], uint32_t state[8]) {
    for (int i = 0; i < 8; i++) state[i] = IV[i];
    uint32_t a=state[0],b=state[1],c=state[2],d=state[3];
    uint32_t e=state[4],f=state[5],g=state[6],h=state[7];
    uint32_t w = msg[0]; // W[0] = M[0]
    uint32_t T1 = h + Sigma1(e) + Ch(e,f,g) + K[0] + w;
    uint32_t T2 = Sigma0(a) + Maj(a,b,c);
    h = g; g = f; f = e; e = d + T1; d = c; c = b; b = a; a = T1 + T2;
    state[0]=a;state[1]=b;state[2]=c;state[3]=d;
    state[4]=e;state[5]=f;state[6]=g;state[7]=h;
}

static int popcount32(uint32_t x) { return __builtin_popcount(x); }

static uint64_t rng_state = 0;
static uint32_t rng_next() {
    rng_state = rng_state * 6364136223846793005ULL + 1442695040888963407ULL;
    return (uint32_t)(rng_state >> 32);
}

int main(int argc, char** argv) {
    int weight = (argc > 1) ? atoi(argv[1]) : 5;
    int samples = (argc > 2) ? atoi(argv[2]) : 100;

    // Generate all combinations of `weight` bits from 32
    // Use recursive combination generation
    std::vector<int> combo;
    combo.reserve(weight);

    long long total_diffs = 0;
    long long biased_diffs = 0;
    long long weight_sum = 0;
    int min_w = 256, max_w = 0;
    std::map<int, long long> hist;

    // We need to iterate over all C(32, weight) combinations
    // Use iterative approach
    std::vector<int> idx(weight);
    for (int i = 0; i < weight; i++) idx[i] = i;

    auto process_combo = [&](const std::vector<int>& bits) {
        uint32_t diff = 0;
        for (int b : bits) diff |= (1u << b);

        // Deterministic RNG seed per diff
        uint64_t seed = 0xD1FFULL ^ (weight * 1000 + bits[0]*1000 + bits[1]*100 + (weight>2?bits[2]*10:0) + (weight>3?bits[3]:0));
        rng_state = seed;

        std::map<uint64_t, int> counts;
        uint32_t best_w = 0;
        for (int s = 0; s < samples; s++) {
            uint32_t msg[16];
            for (int m = 0; m < 16; m++) msg[m] = rng_next();
            uint32_t flipped[16];
            for (int m = 0; m < 16; m++) flipped[m] = msg[m];
            flipped[0] ^= diff;

            uint32_t st1[8], st2[8];
            sha256_round1(msg, st1);
            sha256_round1(flipped, st2);

            // Output difference as 64-bit key (first 2 words) + weight
            uint64_t key = ((uint64_t)st1[0]^st2[0]) | (((uint64_t)st1[1]^st2[1]) << 32);
            // Actually use full 8-word diff as key via hashing
            // Use a simple hash: XOR all words into 64 bits
            uint64_t h = 0;
            for (int w = 0; w < 8; w++) {
                uint32_t dw = st1[w] ^ st2[w];
                h ^= ((uint64_t)dw << (w % 8 * 8)) | ((uint64_t)dw >> (8 - w % 8 * 8)); // messy
            }
            // Simpler: just use first 4 words as key (64 bits) — collision unlikely at 100 samples
            uint64_t key2 = ((uint64_t)(st1[0]^st2[0])) | (((uint64_t)(st1[1]^st2[1])) << 32);

            counts[key2]++;
            if (counts[key2] > (int)counts.size() || true) {} // placeholder
        }

        // Find max multiplicity
        int mult = 0;
        uint64_t best_key = 0;
        for (auto& kv : counts) {
            if (kv.second > mult) { mult = kv.second; best_key = kv.first; }
        }

        total_diffs++;
        if (mult > 1) {
            biased_diffs++;
            // Recompute weight for best output diff
            // We need to find a message that produces best_key
            // Re-run to find the output diff with max multiplicity
            // Actually, we need the weight of the most common OUTPUT DIFFERENCE,
            // not just the key. Let's recompute properly.
        }
    };

    // Simpler approach: for each combo, collect output diff weights
    // Reset combination iterator
    for (int i = 0; i < weight; i++) idx[i] = i;

    auto advance = [&]() -> bool {
        int i = weight - 1;
        while (i >= 0 && idx[i] == 32 - weight + i) i--;
        if (i < 0) return false;
        idx[i]++;
        for (int j = i + 1; j < weight; j++) idx[j] = idx[j-1] + 1;
        return true;
    };

    bool first = true;
    do {
        if (!first) { if (!advance()) break; }
        first = false;

        uint32_t diff = 0;
        std::vector<int> bits(weight);
        for (int b = 0; b < weight; b++) { bits[b] = idx[b]; diff |= (1u << idx[b]); }

        uint64_t seed = 0xD1FFULL;
        for (int b = 0; b < weight; b++) seed ^= (uint64_t)bits[b] << (b * 5);
        rng_state = seed;

        // Count output differences (use full 8-word diff as key via 64-bit hash)
        std::map<uint64_t, int> counts;
        std::map<uint64_t, int> weight_of; // weight for each key

        for (int s = 0; s < samples; s++) {
            uint32_t msg[16], flipped[16];
            for (int m = 0; m < 16; m++) { msg[m] = rng_next(); flipped[m] = msg[m]; }
            flipped[0] ^= diff;

            uint32_t st1[8], st2[8];
            sha256_round1(msg, st1);
            sha256_round1(flipped, st2);

            uint64_t key = 0;
            int w = 0;
            for (int ww = 0; ww < 8; ww++) {
                uint32_t dw = st1[ww] ^ st2[ww];
                w += popcount32(dw);
                // Mix into key
                key = key * 31 + dw;
            }
            counts[key]++;
            weight_of[key] = w;
        }

        int mult = 0;
        uint64_t best_key = 0;
        for (auto& kv : counts) {
            if (kv.second > mult) { mult = kv.second; best_key = kv.first; }
        }

        total_diffs++;
        if (mult > 1) {
            biased_diffs++;
            int w = weight_of[best_key];
            weight_sum += w;
            if (w < min_w) min_w = w;
            if (w > max_w) max_w = w;
            hist[w]++;
        }
    } while (true);

    printf("weight=%d  total_diffs=%lld  biased=%lld (%.4f%%)\n",
           weight, total_diffs, biased_diffs, 100.0*biased_diffs/total_diffs);
    if (biased_diffs > 0) {
        printf("  mean_output_weight=%.2f  min=%d  max=%d\n",
               (double)weight_sum/biased_diffs, min_w, max_w);
        printf("  histogram:");
        for (auto& kv : hist) printf("  %d:%lld", kv.first, kv.second);
        printf("\n");
    }
    return 0;
}
