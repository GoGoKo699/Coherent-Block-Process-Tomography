#!/usr/bin/env python3
"""Deterministic finite-dimensional consistency checks for the proof."""
from __future__ import annotations

import itertools
import json
import math
import sys
from pathlib import Path

import numpy as np

SEED = 20261221
TOL = 2e-9
rng = np.random.default_rng(SEED)
results = {}


def note(key, value):
    results[key] = value


def require(ok, message):
    if not bool(ok):
        raise AssertionError(message)


def opnorm(x):
    return float(np.linalg.norm(x, ord=2))


def maxabs(x):
    return float(np.max(np.abs(x)))


def hermitian(x):
    return (x + x.conj().T) / 2


def kron_all(*factors):
    result = np.array([[1.0]])
    for mat in factors:
        result = np.kron(result, mat)
    return result


def random_complex(shape):
    return rng.normal(size=shape) + 1j * rng.normal(size=shape)


def density(d, rank=None):
    x = random_complex((d, d if rank is None else rank))
    y = x @ x.conj().T
    return y / np.trace(y)


def sqrt_psd(x, inverse=False):
    values, vectors = np.linalg.eigh(hermitian(x))
    require(np.min(values) >= -TOL, "matrix not positive")
    values = np.maximum(0.0, values)
    if inverse:
        require(np.min(values) > 0, "need positive definite matrix")
        values = 1 / np.sqrt(values)
    else:
        values = np.sqrt(values)
    return (vectors * values) @ vectors.conj().T


def pt(x, dims, keep):
    """Partial trace keeping named factors in the requested order."""
    keep = tuple(keep)
    omitted = tuple(i for i in range(len(dims)) if i not in keep)
    order = keep + omitted
    n = len(dims)
    d_keep = math.prod(dims[i] for i in keep)
    d_trace = math.prod(dims[i] for i in omitted)
    y = x.reshape(tuple(dims) * 2).transpose(order + tuple(i+n for i in order))
    return np.trace(y.reshape(d_keep, d_trace, d_keep, d_trace), axis1=1, axis2=3)


def permute_factors(x, dims, order):
    n = len(dims)
    return x.reshape(tuple(dims)*2).transpose(tuple(order)+tuple(i+n for i in order)).reshape(x.shape)


def grouped_to_slots(x, a, b, t):
    order = list(itertools.chain.from_iterable((i, t+i) for i in range(t)))
    return permute_factors(x, [a]*t+[b]*t, order)


def tangent_part(x, a, b):
    return hermitian(x) - np.kron(pt(hermitian(x), [a, b], [0]), np.eye(b)/b)


def bounded_choi(a, b):
    D = a*b
    e = tangent_part(random_complex((D, D)), a, b)
    J = np.eye(D)/D + 0.4*e/(D*opnorm(e))
    require(maxabs(pt(J, [a,b], [0])-np.eye(a)/a) < TOL, "wrong Choi marginal")
    require(np.min(np.linalg.eigvalsh(J)) >= 0.5/D, "spectral floor")
    require(np.max(np.linalg.eigvalsh(J)) <= 2/D, "spectral ceiling")
    return J


def hs_basis(d):
    basis = [np.eye(d)/math.sqrt(d)]
    for i in range(d):
        for j in range(i+1, d):
            X = np.zeros((d,d), complex)
            X[i,j] = X[j,i] = 1/math.sqrt(2)
            basis.append(X)
            X = np.zeros((d,d), complex)
            X[i,j], X[j,i] = -1j/math.sqrt(2), 1j/math.sqrt(2)
            basis.append(X)
    for s in range(1, d):
        v = np.zeros(d)
        v[:s] = 1
        v[s] = -s
        basis.append(np.diag(v)/math.sqrt(s*(s+1)))
    return basis


def random_povm(d, outcomes=5):
    effects = []
    for _ in range(outcomes):
        x = random_complex((d,d))
        effects.append(x @ x.conj().T)
    q = sqrt_psd(sum(effects), inverse=True)
    return [q @ e @ q for e in effects]


def permutation(d, t, p):
    # A matrix sending each computational basis tuple to its permuted tuple.
    U = np.zeros((d**t, d**t))
    for col, tup in enumerate(itertools.product(range(d), repeat=t)):
        row = np.ravel_multi_index(tuple(tup[i] for i in p), (d,)*t)
        U[row,col] = 1
    return U


def cycles(p):
    seen = set()
    lengths = []
    for i in range(len(p)):
        if i in seen:
            continue
        j, c = i, 0
        while j not in seen:
            seen.add(j)
            c += 1
            j = p[j]
        lengths.append(c)
    return tuple(sorted(lengths, reverse=True))


# Character tables of S_t for t <= 4, in stated conjugacy-class order.
# The dimension of the Specht module is the first character value.
CHARACTERS = {
    1: ([(1,)], [((1,), (1,))]),
    2: ([(1,1), (2,)], [((2,), (1,1)), ((1,1), (1,-1))]),
    3: ([(1,1,1), (2,1), (3,)], [
        ((3,), (1,1,1)), ((2,1), (2,0,-1)), ((1,1,1), (1,-1,1))]),
    4: ([(1,1,1,1), (2,1,1), (2,2), (3,1), (4,)], [
        ((4,), (1,1,1,1,1)), ((3,1), (3,1,-1,0,-1)),
        ((2,2), (2,0,2,-1,0)), ((2,1,1), (3,-1,-1,0,1)),
        ((1,1,1,1), (1,-1,1,1,-1))]),
}


def schur_projectors(d, t):
    class_order, characters = CHARACTERS[t]
    sums = dict((c,np.zeros((d**t,d**t))) for c in class_order)
    for p in itertools.permutations(range(t)):
        sums[cycles(p)] += permutation(d,t,p)
    return {lam: char[0]/math.factorial(t)*sum(coef*sums[c] for c,coef in zip(class_order,char))
            for lam,char in characters}


def subset_symmetrizer(d, t, S):
    S = tuple(S)
    Q = np.zeros((d**t,d**t))
    for seq in itertools.permutations(S):
        p = list(range(t))
        for i,j in zip(S,seq):
            p[i]=j
        Q += permutation(d,t,p)
    return Q/math.factorial(len(S))


def test_schur_exact():
    min_eig, max_res, max_weight_err = 0.0, 0.0, 0.0
    cases, order_tests = 0, 0
    for d,t in [(2,2),(2,3),(2,4),(3,3),(3,4),(4,2),(4,3)]:
        P = schur_projectors(d,t)
        I = np.eye(d**t)
        max_res = max(max_res, maxabs(sum(P.values())-I))
        counts = np.diag([sum(i==0 for i in word) for word in itertools.product(range(d),repeat=t)])
        for lam,p in P.items():
            max_res = max(max_res,maxabs(p@p-p))
            require(np.min(np.linalg.eigvalsh(p)) >= -TOL, "Schur projector not PSD")
            if np.trace(p) > 0.5:
                max_eigen = np.max(np.linalg.eigvalsh(p@counts@p))
                max_weight_err = max(max_weight_err,abs(float(max_eigen)-lam[0]))
            for k,q in P.items():
                if k != lam:
                    max_res = max(max_res,maxabs(p@q))
        for L in range(1,t+1):
            lhs = sum(p for lam,p in P.items() if lam[0]>=L)
            rhs = sum(subset_symmetrizer(d,t,S) for S in itertools.combinations(range(t),L))
            mine = float(np.min(np.linalg.eigvalsh(hermitian(rhs-lhs))))
            min_eig = min(min_eig,mine)
            order_tests += 1
        cases += 1
    require(max_res<TOL and max_weight_err<TOL and min_eig>=-TOL, "Schur tests failed")
    note("schur_projectors", {"cases":cases, "subset_order_tests":order_tests,
         "max_projector_identity_residual":max_res, "max_highest_weight_residual":max_weight_err,
         "min_eigenvalue_rhs_minus_lhs":min_eig})


def test_testers():
    max_norm_error=max_complete_error=max_score_error=max_R_trace_error=max_R_reduce=0.0
    max_fi_ratio=max_schur_G_ratio=max_tail_ratio=max_sym_ratio=max_physical=0.0
    checks=0
    cases=list()
    for a,b,t,rank in [(2,2,2,1),(2,2,3,2),(2,3,2,4),(1,3,3,1)]:
        D=a*b
        J=bounded_choi(a,b)
        # Generic pure and mixed joint states; the pure tester input is
        # entangled across slots and mixed states are purified by a reference.
        tau=density(a**t,rank=rank).T
        kraus=[]
        root=sqrt_psd(J)
        for j in range(b):
            ket=np.eye(b)[:,j:j+1]
            kraus.append(math.sqrt(a)*root@np.kron(np.eye(a),ket))
        max_R_trace_error=max(max_R_trace_error,maxabs(sum(K.conj().T@K for K in kraus)-np.eye(a)))
        complete=grouped_to_slots(np.kron(tau,np.eye(b**t)),a,b,t)
        root_complete=grouped_to_slots(np.kron(sqrt_psd(tau),np.eye(b**t)),a,b,t)
        Ms=random_povm(D**t)
        T=[root_complete @ M @ root_complete for M in Ms]
        max_complete_error=max(max_complete_error,maxabs(sum(T)-complete))
        Jt=kron_all(*([J]*t))
        jtroot=kron_all(*([root]*t))
        ps=np.array([a**t*np.trace(e@Jt).real for e in T])
        require(np.min(ps)>0,"non-positive outcome probability")
        max_norm_error=max(max_norm_error,abs(float(np.sum(ps))-1))
        # Reconstruct and apply ordinary channel Kraus matrices to the
        # explicit pure reference/input state instead of using the tester.
        channel_kraus=[math.sqrt(a)*root[:,j].reshape(a,b).T for j in range(D)]
        Vinput=sqrt_psd(tau)
        psi=Vinput.reshape(a**(2*t),1)
        output=np.zeros((D**t,D**t),complex)
        for multi in itertools.product(channel_kraus,repeat=t):
            K=kron_all(*multi)
            ket=np.kron(np.eye(a**t),K)@psi
            output+=ket@ket.conj().T
        output=grouped_to_slots(output,a,b,t)
        physical=np.array([np.trace(M@output).real for M in Ms])
        max_physical=max(max_physical,maxabs(physical-ps))

        omegas=[jtroot@e@jtroot/(p/a**t) for p,e in zip(ps,T)]
        Omega=sum(p*o for p,o in zip(ps,omegas))
        explicit_omega=np.zeros_like(Omega)
        for multi in itertools.product(kraus,repeat=t):
            K=kron_all(*multi)
            explicit_omega += K@tau@K.conj().T
        max_R_reduce=max(max_R_reduce,maxabs(Omega-explicit_omega))
        for L in range(1,t+1):
            for S in itertools.combinations(range(t),L):
                taus=pt(tau,[a]*t,S)
                reduced=np.zeros((D**L,D**L),complex)
                for multi in itertools.product(kraus,repeat=L):
                    K=kron_all(*multi)
                    reduced += K@taus@K.conj().T
                max_R_reduce=max(max_R_reduce,maxabs(pt(Omega,[D]*t,S)-reduced))
                Q=subset_symmetrizer(D,L,range(L))
                lhs=float(np.trace(Q@reduced).real)
                rhs=2**L*math.comb(b+L-1,L)/b**L
                max_sym_ratio=max(max_sym_ratio,lhs/rhs)
        G=[sum(pt(o,[D]*t,[i]) for i in range(t)) for o in omegas]
        F=[np.kron(A,B) for A in hs_basis(a) for B in hs_basis(b)[1:]]
        invroot=sqrt_psd(J,inverse=True)
        analytic=np.array([[np.trace(f@invroot@g@invroot).real for f in F] for g in G])
        h=2e-6
        for j,f in enumerate(F):
            jp,jm=J+h*f,J-h*f
            plus=np.array([a**t*np.trace(e@kron_all(*([jp]*t))).real for e in T])
            minus=np.array([a**t*np.trace(e@kron_all(*([jm]*t))).real for e in T])
            fd=(np.log(plus)-np.log(minus))/(2*h)
            max_score_error=max(max_score_error,maxabs(fd-analytic[:,j]))
            checks+=len(T)
        fi=float(np.sum(ps[:,None]*analytic**2))
        gnorm2=np.array([np.trace(g@g).real for g in G])
        bound=4*D*D*np.dot(ps,gnorm2)
        max_fi_ratio=max(max_fi_ratio,fi/bound)
        P=schur_projectors(D,t)
        for o,num in zip(omegas,gnorm2):
            den=t*sum(lam[0]*np.trace(p@o).real for lam,p in P.items())
            max_schur_G_ratio=max(max_schur_G_ratio,num/den)
        for L in range(1,t+1):
            lhs=sum(float(np.trace(p@Omega).real) for lam,p in P.items() if lam[0]>=L)
            rhs=math.comb(t,L)*2**L*math.comb(b+L-1,L)/b**L
            max_tail_ratio=max(max_tail_ratio,lhs/rhs)
        cases.append([a,b,t,rank])
    require(max(max_norm_error,max_complete_error,max_R_trace_error,max_R_reduce,max_physical)<TOL,"tester/reduction identity")
    require(max_score_error<1e-6,"local score finite difference")
    require(max(max_fi_ratio,max_schur_G_ratio,max_tail_ratio,max_sym_ratio)<=1+TOL,"information/tail inequality")
    note("parallel_testers", {"cases_a_b_t_tau_rank":cases, "coordinate_outcome_finite_differences":checks,
         "max_probability_normalization_error":max_norm_error,
         "max_direct_channel_probability_residual":max_physical,
         "max_tester_completeness_residual":max_complete_error,
         "max_score_finite_difference_error":max_score_error,
         "max_R_J_trace_preservation_residual":max_R_trace_error,
         "max_R_J_tensor_and_subset_residual":max_R_reduce,
         "max_fisher_to_floor_bound_ratio":max_fi_ratio,
         "max_G_squared_to_schur_bound_ratio":max_schur_G_ratio,
         "max_subset_symmetrizer_to_bound_ratio":max_sym_ratio,
         "max_schur_tail_to_bound_ratio":max_tail_ratio})


def swap(d):
    return permutation(d,2,(1,0))


def moment_map(moment,z,d):
    # M[(i,l),(j,m)] enters C(Z)[i,m] = sum_{j,l} M[(i,l),(j,m)] Z[j,l].
    return np.einsum("iljm,jl->im",moment.reshape(d,d,d,d),z)


def map_choi(fun,d):
    X=np.zeros((d*d,d*d),complex)
    for i in range(d):
        for j in range(d):
            e=np.zeros((d,d),complex)
            e[i,j]=1
            X[i*d:(i+1)*d,j*d:(j+1)*d]=fun(e)
    return X


def apply_first_map(fun,X,d,anc):
    X=X.reshape(d,anc,d,anc)
    Y=np.zeros_like(X,dtype=complex)
    for i in range(anc):
        for j in range(anc):
            Y[:,i,:,j]=fun(X[:,i,:,j])
    return Y.reshape(d*anc,d*anc)


def reshape_operator(H,a,b):
    # Rows (input A, output B, copied B'), column A.
    omega=np.eye(b).reshape(b*b,1)
    return np.kron(H,np.eye(b))@np.kron(np.eye(a),omega)


def test_covariance():
    max_moment=max_reshape=max_cov1=max_cov2=max_W1=max_W2=max_dir=max_Wdir=max_dir_trace=0.0
    max_diamond_ratio=0.0
    max_dir_norm_ratio=0.0
    min_cp=0.0
    random_witnesses=0
    for a,b in [(1,3),(2,2),(2,3),(3,2)]:
        D=a*b
        J=bounded_choi(a,b)
        # A genuine finite, zero-mean Hermitian random variable: uniform ±H_i.
        hs=[hermitian(random_complex((D,D))) for _ in range(3)]
        M=sum(np.kron(H,H) for H in hs)/len(hs)
        V=lambda Z:sum(H@Z@H for H in hs)/len(hs)
        Z=random_complex((D,D))
        Q=density(D)
        max_moment=max(max_moment,maxabs(moment_map(M,Z,D)-V(Z)),
                maxabs(moment_map(np.kron(J,Q)@swap(D),Z,D)-J*np.trace(Q@Z)),
                maxabs(moment_map(np.kron(J,J),Z,D)-J@Z@J))
        for fun in (V,lambda z:J*np.trace(Q@z),lambda z:J@z@J):
            min_cp=min(min_cp,float(np.min(np.linalg.eigvalsh(hermitian(map_choi(fun,D))))))
        R=[reshape_operator(H,a,b) for H in hs]
        for H,RH in zip(hs,R):
            max_reshape=max(max_reshape,maxabs(RH.conj().T@RH-pt(H@H,[a,b],[0])))
            bound=a*math.sqrt(b)*opnorm(RH)
            for _ in range(16):
                rho=density(a)
                P=np.kron(sqrt_psd(rho),np.eye(b))
                value=a*np.linalg.norm(P@H@P,ord="nuc")
                max_diamond_ratio=max(max_diamond_ratio,float(value/bound))
                random_witnesses+=1
        for H in [np.eye(D)]:
            rho=density(a)
            P=np.kron(sqrt_psd(rho),np.eye(b))
            value=a*np.linalg.norm(P@H@P,ord="nuc")
            bound=a*math.sqrt(b)*opnorm(reshape_operator(H,a,b))
            require(abs(value-bound)<TOL,"diamond bound saturation for identity Choi operator")
        C1=sum(r.conj().T@r for r in R)/len(R)
        C2=sum(r@r.conj().T for r in R)/len(R)
        omega=np.eye(b).reshape(b*b,1)
        kernel=np.kron(np.eye(a),omega@omega.conj().T)
        max_cov1=max(max_cov1,maxabs(C1-pt(V(np.eye(D)),[a,b],[0])))
        max_cov2=max(max_cov2,maxabs(C2-apply_first_map(V,kernel,D,b)))
        k=b*b
        ell=1.5 # only a synthetic nonnegative coefficient for the algebra check
        W=lambda z:(J*np.trace(z)+np.eye(D)*np.trace(J@z))/k+(ell/k**2)*np.eye(D)*np.trace(z)
        WC1=pt(W(np.eye(D)),[a,b],[0])
        W1=(2*b/k+D*b*ell/k**2)*np.eye(a)
        WC2=apply_first_map(W,kernel,D,b)
        W2=(a*np.kron(J,np.eye(b))+np.kron(np.eye(D),pt(J,[a,b],[1]).T))/k+a*ell/k**2*np.eye(D*b)
        max_W1=max(max_W1,maxabs(WC1-W1))
        max_W2=max(max_W2,maxabs(WC2-W2))
        for _ in range(5):
            v=random_complex((a,1))
            v=v/np.linalg.norm(v)
            vv=v@v.conj().T
            kv=np.kron(vv,omega@omega.conj().T)
            direction_cov=sum((r@v)@(r@v).conj().T for r in R)/len(R)
            max_dir=max(max_dir,maxabs(direction_cov-apply_first_map(V,kv,D,b)))
            Jv=np.kron(v.conj().T,np.eye(b))@J@np.kron(v,np.eye(b))
            Wdir=(np.kron(J,np.eye(b))+np.kron(np.eye(D),Jv.T))/k+ell/k**2*np.eye(D*b)
            max_Wdir=max(max_Wdir,maxabs(Wdir-apply_first_map(W,kv,D,b)))
            max_dir_trace=max(max_dir_trace,abs(float(np.trace(Wdir).real)-(2*b/k+D*b*ell/k**2)))
            max_dir_norm_ratio=max(max_dir_norm_ratio,k*opnorm(Wdir)/(1.0+1.0/a+ell/k))
        
        min_cp=min(min_cp,float(np.min(np.linalg.eigvalsh(hermitian(map_choi(W,D))))))
    require(max(max_moment,max_reshape,max_cov1,max_cov2,max_W1,max_W2,max_dir,max_Wdir,max_dir_trace)<TOL,"covariance/reshape residual")
    require(min_cp>=-TOL and max_diamond_ratio<=1+TOL and max_dir_norm_ratio<=1+TOL,"CP/diamond inequality")
    note("covariance_and_diamond", {"cases":4,"max_moment_map_residual":max_moment,
          "max_reshape_gram_residual":max_reshape,"max_first_covariance_residual":max_cov1,
          "max_second_covariance_residual":max_cov2,"max_W_first_covariance_residual":max_W1,
          "max_W_second_covariance_residual":max_W2,"max_directional_covariance_residual":max_dir,
          "max_W_directional_covariance_residual":max_Wdir,"max_W_directional_trace_residual":max_dir_trace,
          "max_W_directional_norm_to_bound_ratio":max_dir_norm_ratio,"min_sampled_CP_choi_eigenvalue":min_cp,
          "random_variational_witnesses":random_witnesses,
          "max_witness_to_diamond_bound_ratio":max_diamond_ratio,
          "identity_Choi_operator_saturation_checked":True})


def test_query_rates():
    cases=0
    max_net_to_variance=0.0
    for a in (1,2,3,4,8,16):
        for b in (2,3,4,8,16):
            D=a*b
            for k in range(1,b*b+1):
                for eps in (.05,.5,1.0):
                    target=eps/(2*a*math.sqrt(b))
                    trace_bound=D*b/k**1.5
                    direction_norm_bound=1/k
                    # Net size <= 9**(2a), so log cardinality is O(a).
                    # A robust Euclidean mean requires m controlled by
                    # trace_cov / target² + direction_norm * a / target².
                    term1=trace_bound/target**2
                    term2=direction_norm_bound*a/target**2
                    require(abs(term1/(4*D**3/(k**1.5*eps**2))-1)<TOL,"variance scaling")
                    max_net_to_variance=max(max_net_to_variance,term2/term1)
                    cases+=1
    require(max_net_to_variance<=1+TOL,"net confidence term domination")
    note("rate_scaling",{"all_rectangular_regime_grid_cases":cases,
          "max_net_confidence_to_trace_variance_ratio":max_net_to_variance})


def main():
    test_schur_exact()
    test_testers()
    test_covariance()
    test_query_rates()
    payload={"status":"passed","seed":SEED,"absolute_tolerance":TOL,"finite_difference_tolerance":1e-6,
             "numpy_version":np.__version__,"python_version":".".join(map(str,sys.version_info[:3])),
             "checks":results}
    result=json.dumps(payload,indent=2,sort_keys=True,allow_nan=False)
    print(result)
    if "--write" in sys.argv:
        Path(__file__).with_name("results.json").write_text(result+"\n")


if __name__=="__main__":
    main()
