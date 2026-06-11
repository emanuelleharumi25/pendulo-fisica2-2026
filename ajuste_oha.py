import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

df = pd.read_csv("dados_pendulo.csv")

t = df["tempo_s"].values
x = df["x"].values

# centraliza o movimento
x = x - np.mean(x)

def modelo(t, A, b, w, phi):
    return A*np.exp(-b*t)*np.cos(w*t + phi)

# chutes iniciais
A0 = np.max(np.abs(x))
b0 = 0.005
w0 = 3.0
phi0 = 0

p0 = [A0, b0, w0, phi0]

param, cov = curve_fit(
    modelo,
    t,
    x,
    p0=p0,
    maxfev=50000
)

A, b, w, phi = param

Q = w/(2*b)

print()
print("===== RESULTADOS =====")
print(f"A = {A:.4f}")
print(f"b = {b:.6f}")
print(f"ω = {w:.6f}")
print(f"φ = {phi:.6f}")
print(f"Q = {Q:.4f}")

plt.figure(figsize=(10,5))

plt.scatter(
    t,
    x,
    s=2,
    label="Dados"
)

plt.plot(
    t,
    modelo(t,A,b,w,phi),
    'r',
    linewidth=2,
    label="Ajuste"
)

plt.xlabel("Tempo (s)")
plt.ylabel("x (pixels)")
plt.title("Ajuste do Oscilador Harmônico Amortecido")
plt.grid()
plt.legend()

plt.savefig(
    "ajuste_oha.png",
    dpi=300
)

plt.show()
