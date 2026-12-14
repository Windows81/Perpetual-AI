// Erdős Problem #241 (generalized B_r) — fast in-place chunk search (C++, bitset).
//
// Same search order and semantics as ex241_brchunk.cpp (a1=1 by translation
// WLOG; a2 strided across workers), but the multisum levels are maintained
// IN PLACE with a trail/undo instead of copying the whole level structure at
// every recursion node. A node counter (candidate elements tested) is printed
// so the explored tree can be cross-checked against ex241_brchunk's.
//
// mset[m] = sums of exactly m elements (with replacement) from the current set.
// Adding x: new level-m sums are x + s for s in (old level m-1) UNION (new
// level m-1), which is exactly "iterate the fully-updated level m-1".
// r-sums of the current set are lvlBits[r]; adding x creates new r-sums
// j*x + s (j=1..r, s in level r-j) which must avoid lvlBits[r] and each other.
//
// Modes:
//   check N k r                 -> full search (worker 0/1)
//   chunk N k r worker nworkers -> a2-stride chunk (for ex241_par_driver.py)
//
// Compile: g++ -O3 -march=native -std=c++17 -o ex241_brfast3 ex241_brfast3.cpp
// Run:     ./ex241_brfast3 check 500 6 8
//
// Speedups vs ex241_brfast2:
//  1. Reflection canonicalisation (sound prune): reflecting a set
//     x |-> (a1+ak)-x reverses its gap sequence, preserves span ak-a1
//     (hence max with a1=1) and the B_r property (r-sums map to
//     r*(a1+ak)-sums). So WLOG first gap a2-a1 <= last gap ak-a_{k-1}.
//     In backtrack: prune a subtree when even the cheapest completion
//     violates back+(remaining-1)+(a2-a1) <= N, and start the final-element
//     loop at back+(a2-a1) instead of back+1. No valid set is lost: for
//     every set S at least one of S / reflect(S) satisfies the inequality.
//  2. try_add's "added" bitset (256-word reset per call) replaced by a
//     timestamp array (O(1) mark, no clearing).
//
// Node counts intentionally differ from ex241_brchunk (pruned tree), but
// verdicts must match; verified against ex241_brchunk / ex241_brfast2
// (see ex241_brfast3_verify.py).

#include <bits/stdc++.h>
using namespace std;

static const int MAXS = 16384;         // requires r*N < MAXS
using BS = bitset<MAXS>;

static int Rglob;
static vector<vector<int>> lvlVals;    // per level: values in insertion order
static vector<BS> lvlBits;             // per level: membership bitset
static vector<pair<int,int>> trail;    // (level, value) additions, for undo
static long long nodes = 0;            // candidate elements tested (try_add calls)

static bool found_flag = false;
static vector<int> found_set;

static vector<int> addedMark;          // timestamp marks for new r-sums
static int curMark = 0;

// Can x be added to the current set? lvlBits[r] holds current r-sums.
static bool try_add(int x) {
    if (++curMark == INT_MAX) {        // practically unreachable; be safe
        fill(addedMark.begin(), addedMark.end(), 0);
        curMark = 1;
    }
    const BS &sums = lvlBits[Rglob];
    for (int j = 1; j <= Rglob; ++j) {
        int base = j * x;
        for (int s : lvlVals[Rglob - j]) {
            int v = base + s;
            if (sums.test(v) || addedMark[v] == curMark) return false;
            addedMark[v] = curMark;
        }
    }
    return true;
}

// Add x to all levels (assumes try_add(x) passed). Returns trail checkpoint.
static int apply_add(int x) {
    int cp = (int)trail.size();
    for (int m = 1; m <= Rglob; ++m) {
        const vector<int> &src = lvlVals[m - 1];
        int sz = (int)src.size();      // snapshot size; src is level m-1, stable now
        for (int i = 0; i < sz; ++i) {
            int v = x + src[i];
            if (!lvlBits[m].test(v)) {
                lvlBits[m].set(v);
                lvlVals[m].push_back(v);
                trail.emplace_back(m, v);
            }
        }
    }
    return cp;
}

static void undo_to(int cp) {
    while ((int)trail.size() > cp) {
        auto [m, v] = trail.back();
        trail.pop_back();
        lvlBits[m].reset(v);
        lvlVals[m].pop_back();         // LIFO per level: v is the back element
    }
}

static void backtrack(int start, vector<int> &current, int remaining, int N) {
    if (found_flag) return;
    if (remaining == 0) {
        found_flag = true;
        found_set = current;
        return;
    }
    if (N - start + 1 < remaining) return;
    // Reflection prune (see header): first gap <= last gap WLOG.
    if (current.size() >= 2) {
        int firstgap = current[1] - current[0];
        int back = current.back();
        // Cheapest completion: remaining-1 unit gaps then a last gap of
        // at least firstgap; if that already exceeds N, prune this subtree.
        if (back + (remaining - 1) + firstgap > N) return;
        if (remaining == 1 && start < back + firstgap)
            start = back + firstgap;
    }
    for (int x = start; x <= N; ++x) {
        ++nodes;
        if (!try_add(x)) continue;
        int cp = apply_add(x);
        current.push_back(x);
        backtrack(x + 1, current, remaining - 1, N);
        current.pop_back();
        undo_to(cp);
        if (found_flag) return;
    }
}

static bool has_Br_chunk(int N, int k, int r, int worker, int nworkers,
                         vector<int> &out_set) {
    if ((long long)r * N >= MAXS) {
        cerr << "error: r*N >= MAXS (" << MAXS << "); increase MAXS\n";
        exit(3);
    }
    Rglob = r;
    lvlVals.assign(r + 1, {});
    lvlBits.assign(r + 1, BS());
    addedMark.assign(MAXS, 0);
    curMark = 0;
    trail.clear();
    nodes = 0;
    found_flag = false;
    found_set.clear();

    // seed level 0 with {0}, then base set {1}
    lvlVals[0].push_back(0);
    lvlBits[0].set(0);
    apply_add(1);
    vector<int> base = {1};

    for (int a2 = 2 + worker; a2 <= N; a2 += nworkers) {
        if (N - a2 + 1 < k - 1) break;  // not enough room for remaining k-2 picks
        ++nodes;
        if (!try_add(a2)) continue;
        int cp = apply_add(a2);
        vector<int> current = base;
        current.push_back(a2);
        backtrack(a2 + 1, current, k - 2, N);
        undo_to(cp);
        if (found_flag) {
            out_set = found_set;
            return true;
        }
    }
    return false;
}

static string set_str(const vector<int> &v) {
    string s = "{";
    for (size_t i = 0; i < v.size(); ++i) {
        if (i) s += ",";
        s += to_string(v[i]);
    }
    s += "}";
    return s;
}

static double now_s() {
    using namespace std::chrono;
    static auto t0 = steady_clock::now();
    return duration_cast<duration<double>>(steady_clock::now() - t0).count();
}

int main(int argc, char **argv) {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    if (argc < 2) {
        cerr << "usage: check N k r | chunk N k r worker nworkers\n";
        return 2;
    }
    string mode = argv[1];
    if (mode == "check" || mode == "chunk") {
        int N = argc > 2 ? atoi(argv[2]) : 500;
        int k = argc > 3 ? atoi(argv[3]) : 6;
        int r = argc > 4 ? atoi(argv[4]) : 8;
        int worker = 0, nworkers = 1;
        if (mode == "chunk") {
            worker = argc > 5 ? atoi(argv[5]) : 0;
            nworkers = argc > 6 ? atoi(argv[6]) : 1;
        }
        vector<int> out;
        double t0 = now_s();
        bool ex = has_Br_chunk(N, k, r, worker, nworkers, out);
        double dt = now_s() - t0;
        cout << "N=" << N << " k=" << k << " r=" << r
             << " worker=" << worker << "/" << nworkers << ": "
             << (ex ? "EXISTS " + set_str(out) : "NONE")
             << "  (" << fixed << setprecision(3) << dt << "s)"
             << " nodes=" << nodes << "\n";
        cout.flush();
        return ex ? 0 : 1;
    }
    cerr << "unknown mode: " << mode << "\n";
    return 2;
}
