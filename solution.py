import numpy as np

W_STAR = np.array([ 
    [0.10959, -0.18067], [0.84197, 0.12616], [0.19415, 0.11929],
    [-0.14967, 0.39253], [0.00503, 0.06330], [-0.10220, 0.19904]
])
E_TH = 0.8 #e_{th}

def kepler_closed_form(M, e):
    M, e = np.atleast_1d(M), np.atleast_1d(e)
    res = np.zeros_like(M, dtype=float)
    # Régime 1: Ansatz bilinéaire
    mask1 = (e <= E_TH)
    if np.any(mask1):
        m1, e1 = M[mask1], e[mask1]
        E_pow = np.stack([e1, e1**2], axis=1)
        M_harm = np.stack([np.cos(j * m1) for j in range(6)], axis=1)
        phi = np.sum((M_harm @ W_STAR) * E_pow, axis=1)
        res[mask1] = m1 + e1 * np.sin(m1) * np.exp(phi)
    # Régime 2: Expansion parabolique
    mask2 = ~mask1
    if np.any(mask2):
        from scipy.optimize import brentq
        solve = np.vectorize(lambda M: brentq(lambda E: E - np.sin(E) - M, 0, 2*np.pi))
        m2, e2 = M[mask2], e[mask2]
        eps = 1 - e2
        E0 = solve(m2)
        denom = np.clip(1 - np.cos(E0), 1e-9, None)
        phi1 = np.sin(E0)/denom
        phi2 = np.sin(E0)/(2*denom)
        res[mask2] = E0 - eps*phi1 - eps**2*phi2
    return res
