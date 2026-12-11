#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
#define MAXR 10

int R, K, N;
int maxsum;

struct State {
    vector<int> mset[MAXR+1];
    vector<int> sums;
    vector<int> summod[10];
};

static const int PRIMES[] = {7,11,13,17,19,23,29,31,37,41};
static const int NPRIMES = 10;

bool has(const vector<int>& v, int x){ return binary_search(v.begin(),v.end(),x); }
void insert_sorted(vector<int>& v, int x){
    auto it=lower_bound(v.begin(),v.end(),x);
    v.insert(it,x);
}
long long C(int n,int r){ if(r<0||r>n) return 0; if(r>n-r) r=n-r; long long res=1; for(int i=1;i<=r;i++) res=res*(n-r+i)/i; return res; }

void build_mset(const vector<int>& pref, State& st){
    for (int j=0;j<=R;j++) st.mset[j].clear();
    st.mset[0]={0};
    for (int i=0;i<(int)pref.size();i++){
        int e=pref[i];
        for (int j=1;j<=R;j++){
            vector<int> snap=st.mset[j-1];
            for (int s : snap){
                int v=s+e;
                if (!has(st.mset[j],v)) insert_sorted(st.mset[j],v);
            }
        }
    }
}

bool try_x(int x, const State& st){
    set<int> newset;
    for (int j=1;j<=R;j++){
        for (int s : st.mset[R-j]){
            int v=j*x+s;
            if (has(st.sums,v)) return false;
            if (!newset.insert(v).second) return false;
        }
    }
    return true;
}

void commit(State& st, int x){
    for (int j=1;j<=R;j++){
        vector<int> snap=st.mset[j-1];
        for (int s : snap){
            int v=s+x;
            if (!has(st.mset[j],v)) insert_sorted(st.mset[j],v);
        }
    }
    st.sums=st.mset[R];
}

int min_last(const State& st0, const vector<int>& pref, int cap){
    int maxp=pref.back();
    vector<char> forb(cap+2,0);
    State st=st0;
    for (int j=1;j<=R;j++){
        for (int s : st.mset[R-j]){
            for (int t : st.sums){
                int d=t-s;
                if (d>0 && d%j==0){ int v=d/j; if (v>0&&v<=cap) forb[v]=1; }
            }
            for (int jp=1;jp<j;jp++){
                for (int q : st.mset[R-jp]){
                    int d=q-s;
                    if (d%(j-jp)==0){ int v=d/(j-jp); if (v>0&&v<=cap) forb[v]=1; }
                }
            }
        }
    }
    for (int x=maxp+1;x<=cap;x++){
        if (forb[x]) continue;
        set<int> ns;
        bool ok=true;
        for (int j=1;j<=R;j++){
            for (int s : st.mset[R-j]){
                int v=j*x+s;
                if (has(st.sums,v)){ok=false;break;}
                if (!ns.insert(v).second){ok=false;break;}
            }
            if (!ok) break;
        }
        if (ok) return x;
    }
    return -1;
}

// recursive search; returns true if a K-set exists in [1,N] with given state
bool search(int depth, int start, vector<int>& cur, State st){
    if (depth==K) return true;
    if (N - start + 1 < K - depth) return false;
    if (depth == K-1){
        int x = min_last(st, cur, N);
        return (x!=-1 && x<=N);
    }
    for (int x=start;x<=N;x++){
        set<int> ns; bool ok2=true;
        for (int j=1;j<=R && ok2;j++){
            for (int s : st.mset[R-j]){
                int v=j*x+s;
                if (has(st.sums,v)){ok2=false;break;}
                if (!ns.insert(v).second){ok2=false;break;}
            }
        }
        if (!ok2) continue;
        State saved=st;
        commit(st, x);
        cur.push_back(x);
        if (search(depth+1, x+1, cur, st)) return true;
        cur.pop_back();
        st=saved;
    }
    return false;
}

int main(int argc,char**argv){
    if (argc<4){fprintf(stderr,"usage: solve r k N\n");return 1;}
    R=atoi(argv[1]); K=atoi(argv[2]); N=atoi(argv[3]);
    maxsum=R*N+5;
    if (K==1){ printf("FOUND\n"); return 0; }

    // parallelize over second element
    bool found = false;
    #pragma omp parallel for schedule(dynamic) shared(found)
    for (int x2=2; x2<=N; x2++){
        if (found) continue;
        State st;
        st.mset[0]={0};
        for (int j=1;j<=R;j++) st.mset[j]={j}; // {1}
        st.sums={R};
        // add x2
        vector<int> news;
        set<int> ns; bool ok=true;
        for (int j=1;j<=R && ok;j++){
            for (int s : st.mset[R-j]){
                int v=j*x2+s;
                if (has(st.sums,v)){ok=false;break;}
                if (!ns.insert(v).second){ok=false;break;}
            }
        }
        if (!ok) continue;
        State saved=st;
        commit(st, x2);
        vector<int> cur={1, x2};
        if (search(2, x2+1, cur, st)){
            #pragma omp critical
            found=true;
        }
    }
    printf(found?"FOUND\n":"NONE\n");
    return 0;
}
