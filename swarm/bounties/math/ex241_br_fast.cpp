// Erdős Problem #241 (generalized r=4) — fast B_r search (C++, bitset version).
//
// Exact port of the Python ex241_b4k7_full.has_Br_of_size semantics:
//   - WLOG min element = 1 (translate so smallest element is 1; r-sums shift
//     by r*(min-1), distinctness preserved, max non-increasing). Fix a1 = 1.
//   - mset[m] = set of sums of exactly m elements (with replacement) from the
//     current set. When extending by x, the new r-sums are j*x + s for
//     j = 1..r, s in mset[r-j]; all must be new (no collision with existing
//     r-sums or among themselves).
//
// Representation: sums are <= r*N (<= 892 for N<=223, r=4). Each mset level is
// a std::bitset (O(1) membership, memcpy-cheap copy) plus a vector<int> of the
// present sums (for iteration during extension). This avoids the per-node heap
// allocations of unordered_set and is orders of magnitude faster than Python.
//
// Soundness: a k-element B_r set exists in [1,N] iff one exists containing 1
// (translation argument), so fixing a1 = 1 loses no solutions.
//
// Modes:
//   check N k r         -> does a k-element B_r set exist in [1,N]?
//   binsearch lo hi k r -> exact jump in (lo, hi] by binary search.
//
// Verified against Python results:
//   check 100 6 4 -> NONE       (k=6 jump is 101)
//   check 101 6 4 -> EXISTS {1,2,18,71,96,101}
//   check 177 7 4 -> NONE       (Python: no 7-set, 798.46s)
//   check 223 7 4 -> EXISTS     (witness exists)
//
// Compile: g++ -O2 -std=c++17 -o ex241_br_fast ex241_br_fast.cpp
// Run:     ./ex241_br_fast binsearch 177 223 7 4

#include <bits/stdc++.h>
using namespace std;

static const int MAXS = 4096;          // bitset size; requires r*N < MAXS
using BS = bitset<MAXS>;

struct Level {
    BS bits;
    vector<int> vals;                  // present sums (for iteration)
};

static vector<Level> mset_build(const vector<int> &current, int r) {
    vector<Level> mset(r + 1);
    mset[0].bits.set(0);
    mset[0].vals.push_back(0);
    for (int x : current) {
        for (int m = 1; m <= r; ++m) {
            // mset[m-1] already updated for this x (matches Python in-place build)
            const vector<int> src = mset[m - 1].vals; // snapshot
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
    vector<Level> nw = mset; // copy (bitsets memcpy, small vectors)
    for (int m = 1; m <= r; ++m) {
        const vector<int> src = nw[m - 1].vals; // includes x-augmented (matches Python)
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

static bool found_flag = false;
static vector<int> found_set;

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
        BS new_sums;
        bool ok = true;
        for (int j = 1; j <= r && ok; ++j) {
            int base = j * x;
            for (int s : mset[r - j].vals) {
                int v = base + s;
                if (sums.test(v) || new_sums.test(v)) { ok = false; break; }
                new_sums.set(v);
            }
        }
        if (!ok) continue;
        current.push_back(x);
        vector<Level> new_mset = mset_add(mset, x, r);
        BS new_all = sums | new_sums;
        backtrack(x + 1, current, new_mset, new_all, remaining - 1, N, r);
        current.pop_back();
        if (found_flag) return;
    }
}

static bool has_Br_of_size(int N, int k, int r, vector<int> &out_set) {
    // MAXS guard
    if ((long long)r * N >= MAXS) {
        cerr << "error: r*N >= MAXS (" << MAXS << "); increase MAXS\n";
        exit(3);
    }
    vector<int> current = {1};
    vector<Level> mset = mset_build(current, r);
    BS sums = mset[r].bits;
    found_flag = false;
    found_set.clear();
    backtrack(2, current, mset, sums, k - 1, N, r);
    if (found_flag) out_set = found_set;
    return found_flag;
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
        cerr << "usage: check N k r | binsearch lo hi k r\n";
        return 2;
    }
    string mode = argv[1];
    if (mode == "check") {
        int N = argc > 2 ? atoi(argv[2]) : 223;
        int k = argc > 3 ? atoi(argv[3]) : 7;
        int r = argc > 4 ? atoi(argv[4]) : 4;
        vector<int> out;
        double t0 = now_s();
        bool ex = has_Br_of_size(N, k, r, out);
        double dt = now_s() - t0;
        cout << "N=" << N << " k=" << k << " r=" << r << ": "
             << (ex ? "EXISTS " + set_str(out) : "NONE")
             << "  (" << fixed << setprecision(3) << dt << "s)" << "\n";
        cout.flush();
        return ex ? 0 : 1;
    } else if (mode == "binsearch") {
        int lo = argc > 2 ? atoi(argv[2]) : 177; // no set at lo
        int hi = argc > 3 ? atoi(argv[3]) : 223; // set exists at hi
        int k = argc > 4 ? atoi(argv[4]) : 7;
        int r = argc > 5 ? atoi(argv[5]) : 4;
        cout << "Erdos #241 B_" << r << " k=" << k << " binary search: jump in ("
             << lo << ", " << hi << "]\n";
        vector<int> witness;
        double t0 = now_s();
        {
            vector<int> out;
            bool ex = has_Br_of_size(hi, k, r, out);
            cout << "  check hi=" << hi << ": " << (ex ? "EXISTS " + set_str(out) : "NONE")
                 << "  (t=" << fixed << setprecision(2) << (now_s() - t0) << "s)\n";
            cout.flush();
            if (!ex) { cout << "ERROR: no set at hi; bracket invalid\n"; return 1; }
            witness = out;
        }
        while (hi - lo > 1) {
            int mid = (lo + hi) / 2;
            vector<int> out;
            double tm = now_s();
            bool ex = has_Br_of_size(mid, k, r, out);
            double dt = now_s() - tm;
            if (ex) {
                cout << "  N=" << mid << ": EXISTS " << set_str(out)
                     << "  (" << fixed << setprecision(2) << dt << "s)\n";
                hi = mid; witness = out;
            } else {
                cout << "  N=" << mid << ": NONE  (" << fixed << setprecision(2) << dt << "s)\n";
                lo = mid;
            }
            cout << "  bracket: jump in (" << lo << ", " << hi << "]\n";
            cout.flush();
        }
        cout << "RESULT: exact B_" << r << " k=" << k << " jump = N=" << hi << "\n";
        cout << "  no set in [1," << lo << "]; witness at " << hi << ": " << set_str(witness) << "\n";
        cout << "  total " << fixed << setprecision(2) << (now_s() - t0) << "s\n";
        cout.flush();
        return 0;
    }
    cerr << "unknown mode: " << mode << "\n";
    return 2;
}