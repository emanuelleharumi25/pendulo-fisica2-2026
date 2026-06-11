import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("dados_pendulo.csv")

t = df["tempo_s"]
x = df["x"]
y = df["y"]

#centralizar x e y para comparar oscilações
x_c = x - x.mean()
y_c = y - y.mean()

var_x = x.max() - x.min()
var_y = y.max() - y.min()

print("Análise das variações:")
print(f"x mínimo = {x.min():.2f}")
print(f"x máximo = {x.max():.2f}")
print(f"Variação total em x = {var_x:.2f} pixels")
print()
print(f"y mínimo = {y.min():.2f}")
print(f"y máximo = {y.max():.2f}")
print(f"Variação total em y = {var_y:.2f} pixels")
print()
print(f"Razão var_y/var_x = {var_y/var_x:.4f}")
print(f"Porcentagem = {(var_y/var_x)*100:.2f}%")

plt.figure()
plt.plot(t, x_c)
plt.xlabel("Tempo (s)")
plt.ylabel("x centralizado (pixels)")
plt.title("Movimento horizontal do pêndulo")
plt.grid()
plt.savefig("grafico_x_t.png", dpi=300)
plt.show()

plt.figure()
plt.plot(t, y_c)
plt.xlabel("Tempo (s)")
plt.ylabel("y centralizado (pixels)")
plt.title("Variação vertical do pêndulo")
plt.grid()
plt.savefig("grafico_y_t.png", dpi=300)
plt.show()
