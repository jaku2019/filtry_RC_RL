import numpy as np

# ====== PARAMETRY ======
R = 50        # rezystancja R w omach
L = 0.01        # pojemność L w henrach

# Podane ręcznie wartości częstotliwości:
f_values = np.array([500, 1000, 2000, 4000, 6000, 10000])


# ====== A ======
def funkcja_a(f, R, L):
    numerator = 2 * R 
    denominator = np.sqrt(9 * R**2 + 4 * np.pi **2 * f**2 * L**2)
    return numerator / denominator

# ====== Phi ======
def funkcja_phi(f, R, L):
    numerator = -1 * np.degrees(np.arctan((2 * np.pi * f * L) / (3 * R)))
    return numerator

# ====== Re ======
def funkcja_re(f, R, L):
    numerator = 6 * R ** 2
    denominator = 9 * R**2 + 4 * np.pi**2 * f**2 * L**2
    return numerator / denominator

# ====== Im ======
def funkcja_im(f, R, L):
    numerator = -4 * np.pi * f * R * L
    denominator = 9 * R**2 + 4 * np.pi**2 * f**2 * L**2
    return numerator / denominator

# ====== OBLICZENIA ======
y_values_a = funkcja_a(f_values, R, L)
y_values_phi = funkcja_phi(f_values, R, L)
y_values_re = funkcja_re(f_values, R, L)
y_values_im = funkcja_im(f_values, R, L)
# ====== WYNIKI ======
for f, A, Phi, re, im in zip(f_values, y_values_a, y_values_phi, y_values_re, y_values_im):
    print(f"f = {f} Hz -> A = {A:.2f}, Phi[st.] = {Phi:.2f}, Re = {re:.2f}, Im = {im:.2f}")
