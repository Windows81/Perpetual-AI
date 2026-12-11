import numpy as np
from scipy.optimize import minimize

R = 3000
r = np.arange(1, R+1, dtype=float)
lam = np.pi * r

def moments_even(maxm=8):
    J = {}
    ep = np.exp(1j*lam*0.5); em = np.exp(-1j*lam*0.5)
    J[0] = (ep-em)/(1j*lam)
    for m in range(1, maxm+1):
        bnd = ((0.5**m)*ep - ((-0.5)**m)*em)/(1j*lam)
        J[m] = bnd - (m/(1j*lam))*J[m-1]
    return {m: J[m].real for m in J}

M = moments_even(8)
I0,I2,I4,I6,I8 = M[0],M[2],M[4],M[6],M[8]

def S_of(coeffs):
    ph = coeffs[0]*I0 + coeffs[2]*I2 + coeffs[4]*I4 + coeffs[6]*I6 + coeffs[8]*I8
    return np.sum(np.abs(ph)**(4/3)), ph

def gamma_of(coeffs):
    S,_ = S_of(coeffs)
    return 2*S**(-3), S

g,S = gamma_of({0:2.5,2:0.0,4:-40.0,6:0.0,8:0.0})
print(f"Green p: gamma_num(R={R}) = {g:.10f}  1/gamma = {1/g:.6f}  S={S:.8f}")

_, ph = S_of({0:2.5,2:0.0,4:-40.0,6:0.0,8:0.0})
for rr in [1,2,3,4,5,10]:
    if rr%2==0:
        formula = 40/(np.pi**2*rr**2) - 960/(np.pi**4*rr**4)
    else:
        formula = 240/(np.pi**3*rr**3) - 1920/(np.pi**5*rr**5)
    print(f" r={rr} numeric |phat|={abs(ph[rr-1]):.8f}  eq26={abs(formula):.8f}")

Amat = np.array([[1.0,1/12],[1.0,1/4]])
Ainv = np.linalg.inv(Amat)
def coeffs_from_free(x):
    a4,a6,a8 = x
    rhs = np.array([2 - a4/80 - a6/448 - a8/2304, -a4/16 - a6/64 - a8/256])
    a0,a2 = Ainv@rhs
    return {0:a0,2:a2,4:a4,6:a6,8:a8}

def neg_gamma(x):
    gg,_ = gamma_of(coeffs_from_free(x))
    return -gg

x0 = np.array([-40.0,0.0,0.0])
res = minimize(neg_gamma, x0, method='Nelder-Mead', options={'maxiter':4000,'xatol':1e-6,'fatol':1e-12})
print("\nNelder-Mead from Green:", res.message, "iters", res.nit)
cf = coeffs_from_free(res.x)
gg,SS = gamma_of(cf)
print("coeffs:", {k:round(float(v),6) for k,v in cf.items()})
print(f"gamma_opt_family = {gg:.10f}  1/gamma={1/gg:.6f}  S={SS:.8f}")
print(f"implied B3 const (4/(1+gamma))^(1/3) = {(4/(1+gg))**(1/3):.6f}   vs Green {(7/2)**(1/3):.6f}")

rng = np.random.default_rng(0)
best = (gg, res.x.copy())
for trial in range(12):
    xs = np.array([rng.normal(-40,30), rng.normal(0,120), rng.normal(0,300)])
    rr2 = minimize(neg_gamma, xs, method='Nelder-Mead', options={'maxiter':3000})
    g2,_ = gamma_of(coeffs_from_free(rr2.x))
    print(f" start{trial}: gamma={g2:.8f} x={np.round(rr2.x,3)}")
    if g2>best[0]: best=(g2, rr2.x.copy())
print("BEST gamma in family:", best[0], "x=", best[1], "coeffs=", coeffs_from_free(best[1]))

def coeffs_free2(x):
    a2,a4,a6,a8 = x
    a0 = 2 - a2/12 - a4/80 - a6/448 - a8/2304
    return {0:a0,2:a2,4:a4,6:a6,8:a8}
def neg_g2(x):
    gg,_ = gamma_of(coeffs_free2(x)); return -gg
res2 = minimize(neg_g2, np.array([0.0,-40.0,0.0,0.0]), method='Nelder-Mead', options={'maxiter':4000})
g3,_ = gamma_of(coeffs_free2(res2.x))
print("\nNo endpoint constraint, from Green: gamma=", g3, "coeffs=", {k:round(float(v),4) for k,v in coeffs_free2(res2.x).items()})
