// Erdős Problem #241 (generalized B_r) — parallel chunk search (C++, bitset).
//
// Same prefix-free bitset backtracker as ex241_b*_k6_fast.cpp, but the a2 loop
// is split by stride across workers so several processes can cover [1,N] at
// once (one per core). Worker w of W handles a2 = 2+w, 2+w+W, 2+w+2W, ...
// (a1 = 1 fixed by the translation WLOG). Each worker exits 0 iff it found a
// witness in its chunk, 1 iff its chunk is exhausted (NONE for that chunk).
// A node counter (candidate elements tested) is printed for cross-checking
// against ex241_brfast2.cpp (in-place version; identical tree required).
//
// Modes:
//   check N k r                 -> does a k-element B_r set exist in [1,N] (a1=1)?
//   chunk N k r worker nworkers -> same, restricted to one a2-stride chunk
//
// Compile: g++ -O2 -std=c++17 -o ex241_brchunk ex241_brchunk.cpp
// Run:     ./ex241_brchunk chunk 500 6 8 0 4

#include <bits/stdc++.h>
using namespace std;

static const int MAXS = 16384;         // requires r*N < MAXS
using BS = bitset<MAXS>;

struct Level {
    BS bits;
    vector<int> vals;
};

static vector<Level> mset_build(const vector<int> &current, int r) {
    vector<Level> mset(r + 1);
    mset[0].bits.set(0);
    mset[0].vals.push_back(0);
    for (int x : current) {
        for (int m = 1; m <= r; ++m) {
            const vector<int> src = mset[m - 1].vals;
            for (int s : src) {
                int v = x + s;
                if (!mset[m].bits.test(v)) {
                    mset[m].bits.set(v);
                    mset[m].vals.push_back(v);
                }
            }
        }
    }
    return mset;
}

static vector<Level> mset_add(const vector<Level> &mset, int x, int r) {
    vector<Level> nw = mset;
    for (int m = 1; m <= r; ++m) {
        const vector<int> src = nw[m - 1].vals;
        for (int s : src) {
            int v = x + s;
            if (!nw[m].bits.test(v)) {
                nw[m].bits.set(v);
                nw[m].vals.push_back(v);
            }
        }
    }
    return nw;
}

// Check whether adding x to current (with multisum levels mset, r-sums sums)
// keeps all r-sums distinct. On success out_new_sums gets the new r-sums.
static bool try_add(const vector<Level> &mset, const BS &sums, int x, int r,
                    BS &out_new_sums) {
    BS new_sums;
    for (int j = 1; j <= r; ++j) {
        int base = j * x;
        for (int s : mset[r - j].vals) {
            int v = base + s;
            if (sums.test(v) || new_sums.test(v)) return false;
            new_sums.set(v);
        }
    }
    out_new_sums = new_sums;
    return true;
}

static bool found_flag = false;
static vector<int> found_set;
static long long nodes = 0;  // candidate elements tested (try_add calls)

static void backtrack(int start, vector<int> &current,
                      const vector<Level> &mset, const BS &sums,
                      int remaining, int N, int r) {
    if (found_flag) return;
    if (remaining == 0) {
        found_flag = true;
        found_set = current;
        return;
    }
    if (N - start + 1 < remaining) return;
    for (int x = start; x <= N; ++x) {
        ++nodes;
        BS new_sums;
        if (!try_add(mset, sums, x, r, new_sums)) continue;
        current.push_back(x);
        vector<Level> new_mset = mset_add(mset, x, r);
        BS new_all = sums | new_sums;
        backtrack(x + 1, current, new_mset, new_all, remaining - 1, N, r);
        current.pop_back();
        if (found_flag) return;
    }
}

// Search with a1 = 1 and a2 restricted to {2+worker, 2+worker+nworkers, ...}.
// worker==0 && nworkers==1 reproduces the plain full search.
static bool has_Br_chunk(int N, int k, int r, int worker, int nworkers,
                         vector<int> &out_set) {
    if ((long long)r * N >= MAXS) {
        cerr << "error: r*N >= MAXS (" << MAXS << "); increase MAXS\n";
        exit(3);
    }
    vector<int> base = {1};
    vector<Level> base_mset = mset_build(base, r);
    BS base_sums = base_mset[r].bits;
    found_flag = false;
    found_set.clear();
    nodes = 0;
    for (int a2 = 2 + worker; a2 <= N; a2 += nworkers) {
        if (N - a2 + 1 < k - 1) break;  // not enough room for remaining k-2 picks
        ++nodes;
        BS new_sums;
        if (!try_add(base_mset, base_sums, a2, r, new_sums)) continue;
        vector<int> current = base;
        current.push_back(a2);
        vector<Level> new_mset = mset_add(base_mset, a2, r);
        BS new_all = base_sums | new_sums;
        backtrack(a2 + 1, current, new_mset, new_all, k - 2, N, r);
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
