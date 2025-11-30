import numpy as np

# ====== PARAMETRY ======
R = 5000        # rezystancja R w omach
R_wy = 50     # rezystancja R_wy w omach
C = 22e-9        # pojemność C w faradach

# Podane ręcznie wartości częstotliwości:
f_values = np.array([500, 1000, 2000, 4000, 6000, 10000])

# ====== A ======
def funkcja_a(f, R, R_wy, C):
    numerator = R 
    denominator = np.sqrt(9 * R_wy**2 + R**2 + 1/(4 * np.pi**2 * f**2 * C**2))
    return numerator / denominator

# ====== Phi ======
def funkcja_phi(f, R, R_wy, C):
    numerator = -1 * np.degrees(np.arctan(1 / (2 * np.pi * f * C * (R + R_wy))))
    return numerator

# ====== Re ======
def funkcja_re(f, R, R_wy, C):
    numerator = 4 * np.pi**2 * f**2 * R * C**2 * (R + R_wy)
    denominator = 1 + 4 * np.pi**2 * f**2 * C**2 * (R + R_wy)**2
    return numerator / denominator

# ====== Im ======
def funkcja_im(f, R, R_wy, C):
    numerator = 2 * np.pi * f * R * C
    denominator = 1 + 4 * np.pi**2 * f**2 * C**2 * (R + R_wy)**2
    return numerator / denominator

# ====== OBLICZENIA ======
y_values_a = funkcja_a(f_values, R, R_wy, C)
y_values_phi = funkcja_phi(f_values, R, R_wy, C)
y_values_re = funkcja_re(f_values, R, R_wy, C)
y_values_im = funkcja_im(f_values, R, R_wy, C)
# ====== WYNIKI ======
for f, A, Phi, re, im in zip(f_values, y_values_a, y_values_phi, y_values_re, y_values_im):
    print(f"f = {f} Hz -> A = {A:.2f}, Phi[st.] = {Phi:.2f}, Re = {re:.2f}, Im = {im:.2f}")
