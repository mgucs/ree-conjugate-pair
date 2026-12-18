import numpy as np

z = 0.001 * np.exp(1j * np.pi / 12)
w = np.exp(2j * np.pi / 3)
ell = np.array([z, 1, -1]) / np.sqrt(2 + abs(z)**2)

def tensor(coeff):
    T = np.zeros((3, 3, 3), complex)
    for j, d in np.ndindex(3, 3):
        T[j, (j+d)%3, (j-d)%3] = coeff[d] / np.sqrt(3)
    return T

def W(u, v):
    phases = [w**((v*(j+2*u))%3) for j in range(3)]
    return np.roll(np.diag(phases), u, axis=0)

T = tensor(ell)
A = T.reshape(3, 9)
rho = A.T @ A.conj()
P = 3 * rho
tol = 1e-14
assert np.linalg.norm(P @ P - P) < tol
expected = np.array([0.0]*6 + [1/3]*3)
assert np.max(abs(np.linalg.eigvalsh(rho) - expected)) < tol
for i in range(3):
    A = np.moveaxis(T, i, 0).reshape(3, 9)
    assert np.linalg.norm(A @ A.conj().T - np.eye(3)/3) < tol

U = np.array([[w**(a*j-j*j) for j in range(3)]
              for a in range(3)]) / np.sqrt(3)
assert np.linalg.norm(U @ W(1,2) - np.diag([1,w,w**2]) @ U) < tol
rotated = np.einsum("aj,bk,cl,jkl->abc", U, U, U, T)
coeff = np.array([z, z+1-w**2, z-1+w**2]) / np.sqrt(3*(2+abs(z)**2))
assert np.linalg.norm(rotated - tensor(coeff)) < tol
assert np.linalg.norm(abs(coeff)**2 - [0,0.5,0.5], 1) < 0.0015

for u, v in [(0,1), (1,0), (1,1), (1,2)]:
    gamma = ell.conj() @ W(u, 2*v) @ ell
    pair = np.trace(rho @ np.kron(W(u,v), W(-u,-v)))
    assert abs(pair - gamma) < tol
    print((u, v), format(abs(gamma)**2, ".12f"))
