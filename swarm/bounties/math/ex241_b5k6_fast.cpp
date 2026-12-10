// Erdős Problem #241 (generalized r=5) — fast B_5 k=6 search (C++, bitset version).
//
// Prefix-free: WLOG min element = 1 (translate so smallest element is 1; r-sums
// shift by r*(min-1), distinctness preserved, max non-increasing). Fix a1 = 1.
//
// mset[m] = set of sums of exactly m elements (with replacement) from current set.
// When extending by x, new r-sums are j*x + s for j=1..r, s in mset[r-j].
//
// Sums <= r*N (<= 5*205=1025 for N<=205, r=5). Bitset representation for speed.
//
// Modes:
//   check N k r         -> does a k-element B_r set exist in [1,N] (containing 1)?
//
// Compile: g++ -O2 -std=c++17 -o ex241_b5k6_fast ex241_b5k6_fast.cpp
// Run:     ./ex241_b5k6_fast check 204 6 5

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
        cerr << "usage: check N k r\n";
        return 2;
    }
    string mode = argv[1];
    if (mode == "check") {
        int N = argc > 2 ? atoi(argv[2]) : 205;
        int k = argc > 3 ? atoi(argv[3]) : 6;
        int r = argc > 4 ? atoi(argv[4]) : 5;
        vector<int> out;
        double t0 = now_s();
        bool ex = has_Br_of_size(N, k, r, out);
        double dt = now_s() - t0;
        cout << "N=" << N << " k=" << k << " r=" << r << ": "
             << (ex ? "EXISTS " + set_str(out) : "NONE")
             << "  (" << fixed << setprecision(3) << dt << "s)" << "\n";
        cout.flush();
        return ex ? 0 : 1;
    }
    cerr << "unknown mode: " << mode << "\n";
    return 2;
}