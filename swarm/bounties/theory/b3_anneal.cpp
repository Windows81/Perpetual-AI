// B3 swap-annealer: minimise E_X(A)/|A|^4 over B3 sets A subset [1,N], |A|=k fixed.
// Embedding matches b3_lowfreq_test.py: Z_{2N+v}, v=round(N^{16/17}), positions a (phase exp(2 pi i r a/M)).
// Objective: Obj_X = 2 * sum_{r=1..X} |Ahat(r)|^4 / k^4  (the +-r terms are equal for real A).
// Moves: remove random element, find `pool` random valid re-additions (B3-preserving),
//        take the best; accept by simulated annealing; restart-to-best + kicks on stagnation.
// Starts: random-greedy (shuffled scan), guided-greedy (choose valid addition minimising
//        partial sum |hat|^4), ascending-greedy, or mixed per thread.
// This is a heuristic search / measurement. It proves nothing about asymptotics.
// Usage: b3_anneal N k Xobj seconds seed nthreads startMode pool maxTrials T0 T1
//   startMode: 0 random-greedy, 1 guided-greedy, 2 ascending, 3 mixed (guided/random by thread)
// Output: best set (sorted, 1-based values) and E_X/k^4 for X=1..20 on stdout.
#include <bits/stdc++.h>
using namespace std;

static int N_, K_, XOBJ_, XMAX_ = 20;
static double MG_;
static vector<int> SEEDSET; // for startMode 4
static vector<double> COSP, SINP; // [r*(N+1)+a], r=1..XMAX_
static inline double cph(int r,int a){ return COSP[(size_t)r*(N_+1)+a]; }
static inline double sph(int r,int a){ return SINP[(size_t)r*(N_+1)+a]; }

struct State {
    vector<int> A;                 // unsorted elements
    vector<int> idx;               // value -> position in A or -1
    unordered_set<int> sums;       // triple sums of A (all distinct iff B3)
    vector<double> hr, hi;         // hats r=1..XMAX_
    double obj = 1e300;
    State(){ idx.assign(N_+1,-1); hr.assign(XMAX_+1,0); hi.assign(XMAX_+1,0); sums.reserve(8192); }

    double objective_from_hats(const vector<double>& r_, const vector<double>& i_) const {
        double s=0; double k4 = pow((double)K_,4);
        for(int r=1;r<=XOBJ_;r++){ double m2=r_[r]*r_[r]+i_[r]*i_[r]; s += m2*m2; }
        return 2*s/k4;
    }
    // generate triple sums involving x w.r.t. base elements B; early-exit on collision with sums.
    bool genInvolving(const vector<int>& B, int x, vector<int>& buf) const {
        buf.clear();
        auto pushcheck = [&](int s)->bool{
            if(sums.find(s)!=sums.end()) return false;
            buf.push_back(s); return true;
        };
        if(!pushcheck(3*x)) return false;
        for(int a: B){ if(!pushcheck(2*x+a)) return false; }
        int m=B.size();
        for(int i=0;i<m;i++) for(int j=i;j<m;j++){ if(!pushcheck(x+B[i]+B[j])) return false; }
        vector<int> srt=buf; sort(srt.begin(),srt.end());
        for(size_t i=1;i<srt.size();i++) if(srt[i]==srt[i-1]) return false;
        return true;
    }
    void genInvolvingNoCheck(const vector<int>& B, int x, vector<int>& buf) const {
        buf.clear();
        buf.push_back(3*x);
        for(int a: B) buf.push_back(2*x+a);
        int m=B.size();
        for(int i=0;i<m;i++) for(int j=i;j<m;j++) buf.push_back(x+B[i]+B[j]);
    }
    bool validAddition(const vector<int>& B, int x, vector<int>& buf) const {
        if(x<1||x>N_||idx[x]>=0) return false;
        return genInvolving(B,x,buf);
    }
    void applyAdd(int x, const vector<int>& buf){
        for(int s: buf) sums.insert(s);
        idx[x]=(int)A.size(); A.push_back(x);
        for(int r=1;r<=XMAX_;r++){ hr[r]+=cph(r,x); hi[r]+=sph(r,x); }
    }
    // remove element at position p; returns the erased triple sums (for restore)
    vector<int> applyRemoveAt(int p){
        int out=A[p];
        vector<int> rest=A; rest.erase(rest.begin()+p);
        vector<int> buf; genInvolvingNoCheck(rest,out,buf);
        for(int s: buf) sums.erase(s);
        A.swap(rest);
        idx[out]=-1;
        for(int i=0;i<(int)A.size();i++) idx[A[i]]=i;
        for(int r=1;r<=XMAX_;r++){ hr[r]-=cph(r,out); hi[r]-=sph(r,out); }
        return buf;
    }
    void restoreAdd(int x, const vector<int>& buf){ applyAdd(x,buf); }
    void loadSet(const vector<int>& elems){
        A.clear(); sums.clear(); fill(idx.begin(),idx.end(),-1);
        fill(hr.begin(),hr.end(),0); fill(hi.begin(),hi.end(),0);
        vector<int> buf;
        for(int x: elems){
            genInvolvingNoCheck(A,x,buf);
            applyAdd(x,buf);
        }
        obj = objective_from_hats(hr,hi);
    }
};

static bool randomGreedyStart(State& st, mt19937_64& rng, int mode){
    vector<int> perm(N_); iota(perm.begin(),perm.end(),1);
    if(mode==0){ shuffle(perm.begin(),perm.end(),rng); }
    // mode 2: ascending order as-is
    vector<int> buf;
    for(int x: perm){
        if((int)st.A.size()>=K_) break;
        if(st.validAddition(st.A,x,buf)) st.applyAdd(x,buf);
    }
    return (int)st.A.size()==K_;
}

static bool guidedStart(State& st, mt19937_64& rng, int trialsPerStep){
    vector<int> buf;
    uniform_int_distribution<int> uni(1,N_);
    for(int step=0; step<K_; step++){
        int bestX=-1; vector<int> bestBuf; double bestVal=1e300;
        for(int t=0;t<trialsPerStep;t++){
            int x=uni(rng);
            if(st.idx[x]>=0) continue;
            if(!st.validAddition(st.A,x,buf)) continue;
            double val=0;
            for(int r=1;r<=XOBJ_;r++){
                double nr=st.hr[r]+cph(r,x), ni=st.hi[r]+sph(r,x);
                double m2=nr*nr+ni*ni; val+=m2*m2;
            }
            if(val<bestVal){ bestVal=val; bestX=x; bestBuf=buf; }
        }
        if(bestX<0){
            vector<int> perm(N_); iota(perm.begin(),perm.end(),1); shuffle(perm.begin(),perm.end(),rng);
            for(int x: perm){
                if(st.idx[x]>=0) continue;
                if(st.validAddition(st.A,x,buf)){ bestX=x; bestBuf=buf; break; }
            }
            if(bestX<0) return false;
        }
        st.applyAdd(bestX,bestBuf);
    }
    return true;
}

struct Result {
    double bestObj=1e300; vector<int> bestSet;
    double startObj=1e300; int iters=0; bool ok=false; int threadId=0;
};

static Result runChain(int tid, double seconds, uint64_t seed, int startMode,
                       int pool, int maxTrials, double T0, double T1){
    Result res; res.threadId=tid;
    mt19937_64 rng(seed + 1000003ULL*tid);
    int mode = startMode;
    if(mode==3) mode = (tid%2==0?1:0);
    State st;
    bool ok=false;
    if(mode==4){
        st.loadSet(SEEDSET);
        ok = ((int)st.A.size()==K_);
        fprintf(stderr,"thread %d seeded: size=%d K=%d\\n", tid, (int)st.A.size(), K_);
    } else {
        for(int attempt=0; attempt<20 && !ok; attempt++){
            st = State();
            if(mode==1) ok = guidedStart(st,rng,300);
            else ok = randomGreedyStart(st,rng,mode);
            if(!ok && mode==1){ mode=0; }
        }
    }
    if(!ok) return res;
    st.obj = st.objective_from_hats(st.hr,st.hi);
    res.startObj = st.obj; res.bestObj = st.obj; res.bestSet = st.A; sort(res.bestSet.begin(),res.bestSet.end());
    res.ok=true;
    auto tstart = chrono::steady_clock::now();
    uniform_int_distribution<int> upos(0,K_-1), uni(1,N_);
    uniform_real_distribution<double> u01(0,1);
    vector<int> buf, bufOut;
    int iter=0; int sinceBest=0;
    const int RESTART_AFTER = 15000;
    while(true){
        if((iter & 1023)==0){
            double el = chrono::duration<double>(chrono::steady_clock::now()-tstart).count();
            if(el>=seconds) break;
        }
        iter++;
        double el = chrono::duration<double>(chrono::steady_clock::now()-tstart).count();
        double frac = min(1.0, el/max(1e-9,seconds));
        double T = T0 * pow(max(1e-12,T1/T0), frac);
        double curObj = st.obj;
        int p = upos(rng);
        int outVal = st.A[p];
        bufOut = st.applyRemoveAt(p); // st now has K_-1 elements
        struct Cand{int x; double obj; vector<int> buf;};
        vector<Cand> cands; cands.reserve(pool);
        int trials=0;
        while((int)cands.size()<pool && trials<maxTrials){
            trials++;
            int x=uni(rng);
            if(x<1||x>N_||st.idx[x]>=0) continue;
            if(!st.validAddition(st.A,x,buf)) continue;
            double s=0; double k4=pow((double)K_,4);
            for(int r=1;r<=XOBJ_;r++){
                double nr=st.hr[r]+cph(r,x), ni=st.hi[r]+sph(r,x);
                double m2=nr*nr+ni*ni; s+=m2*m2;
            }
            cands.push_back({x, 2*s/k4, buf});
        }
        if(cands.empty()){
            st.restoreAdd(outVal, bufOut);
            sinceBest++;
            continue;
        }
        sort(cands.begin(), cands.end(), [](const Cand& a, const Cand& b){return a.obj<b.obj;});
        double bestCandObj=cands[0].obj;
        double delta=bestCandObj-curObj;
        bool accept=false; int chosen=0;
        if(delta<=0){ accept=true; chosen=0; }
        else if(u01(rng) < exp(-delta/max(1e-12,T))){ accept=true; chosen=0; }
        else if(u01(rng) < 0.02){ accept=true; chosen=(int)(rng()%cands.size()); }
        if(accept){
            st.applyAdd(cands[chosen].x, cands[chosen].buf);
            st.obj = cands[chosen].obj;
            if(st.obj < res.bestObj - 1e-12){
                res.bestObj=st.obj; res.bestSet=st.A; sort(res.bestSet.begin(),res.bestSet.end()); sinceBest=0;
            } else sinceBest++;
        } else {
            st.restoreAdd(outVal, bufOut);
            sinceBest++;
        }
        if(sinceBest>RESTART_AFTER){
            st.loadSet(res.bestSet);
            for(int kick=0;kick<5;kick++){
                int pp=upos(rng); int outv=st.A[pp];
                vector<int> ob=st.applyRemoveAt(pp);
                bool done=false;
                for(int t2=0;t2<400 && !done;t2++){
                    int x=uni(rng); if(st.idx[x]>=0) continue;
                    if(st.validAddition(st.A,x,buf)){ st.applyAdd(x,buf); done=true; }
                }
                if(!done){ st.restoreAdd(outv,ob); }
                else st.obj=st.objective_from_hats(st.hr,st.hi);
            }
            sinceBest=0;
        }
    }
    res.iters=iter;
    return res;
}

int main(int argc,char**argv){
    if(argc<12){ fprintf(stderr,"usage: %s N k Xobj seconds seed nthreads startMode pool maxTrials T0 T1\n",argv[0]); return 1; }
    N_=atoi(argv[1]); K_=atoi(argv[2]); XOBJ_=atoi(argv[3]);
    double seconds=atof(argv[4]); uint64_t seed=strtoull(argv[5],nullptr,10);
    int nthreads=atoi(argv[6]); int startMode=atoi(argv[7]);
    int pool=atoi(argv[8]); int maxTrials=atoi(argv[9]);
    double T0=atof(argv[10]), T1=atof(argv[11]);
    if(argc>=13){
        ifstream in(argv[12]); int vv; while(in>>vv) SEEDSET.push_back(vv);
        fprintf(stderr,"seedfile %s: %zu elements\n",argv[12],SEEDSET.size());
    }
    double v=pow((double)N_,16.0/17.0); long long vl=llround(v);
    MG_=2.0*N_+vl;
    COSP.assign((size_t)(XMAX_+1)*(N_+1),0); SINP.assign((size_t)(XMAX_+1)*(N_+1),0);
    const double PI=acos(-1.0);
    for(int r=1;r<=XMAX_;r++) for(int a=1;a<=N_;a++){
        double ang=2*PI*r*a/MG_;
        COSP[(size_t)r*(N_+1)+a]=cos(ang); SINP[(size_t)r*(N_+1)+a]=sin(ang);
    }
    fprintf(stderr,"N=%d k=%d Xobj=%d v=%lld Mg=%.0f threads=%d mode=%d pool=%d maxTrials=%d T0=%g T1=%g secs=%g seed=%llu\n",
        N_,K_,XOBJ_,vl,MG_,nthreads,startMode,pool,maxTrials,T0,T1,seconds,(unsigned long long)seed);
    vector<Result> results(nthreads);
    vector<thread> ths;
    for(int t=0;t<nthreads;t++){
        ths.emplace_back([&,t](){ results[t]=runChain(t,seconds,seed,startMode,pool,maxTrials,T0,T1); });
    }
    for(auto&th: ths) th.join();
    Result* best=nullptr;
    for(int t=0;t<nthreads;t++){
        fprintf(stderr,"thread %d ok=%d startObj=%.6f bestObj=%.6f iters=%d\n",t,(int)results[t].ok,results[t].startObj,results[t].bestObj,results[t].iters);
        if(results[t].ok && (!best || results[t].bestObj<best->bestObj)) best=&results[t];
    }
    if(!best){ fprintf(stderr,"no chain succeeded\n"); return 2; }
    State st; st.loadSet(best->bestSet);
    printf("BEST_OBJ_X%d %.10f\n",XOBJ_,best->bestObj);
    printf("B3_CHECK sums=%zu expected=%d valid=%d\n", st.sums.size(), K_*(K_+1)*(K_+2)/6, (int)(st.sums.size()==(size_t)(K_*(K_+1)*(K_+2)/6)));
    double k4=pow((double)K_,4);
    for(int X=1;X<=20;X++){
        double s=0; for(int r=1;r<=X;r++){ double m2=st.hr[r]*st.hr[r]+st.hi[r]*st.hi[r]; s+=m2*m2; }
        printf("E%d %.10f\n",X,2*s/k4);
    }
    for(int r=1;r<=10;r++){
        double m=hypot(st.hr[r],st.hi[r])/K_;
        printf("hat%d %.6f\n",r,m);
    }
    printf("SET");
    for(int x: best->bestSet) printf(" %d",x);
    printf("\n");
    return 0;
}
