#escribe tu código aquí
import pandas as pd
import numpy as np
df = pd.read_csv("menu.csv")

print(df.info())
print(df.isnull().sum())
print(df["Category"].value_counts())


print(df["Serving Size"].value_counts())


def limpiar_serving_size(valor):
  
    valor = str(valor).lower()
     # Caso alimentos en gramos
    if "g)" in valor:
        gramos = valor.split("(")[-1].replace("g)", "")
        return  int(gramos)   
        
    # Caso bebidas (tazas)
    if "cup" in valor or "ml" in valor or "oz" in valor:# Nota: no se valido que los 4 valores con 'oz' fueran bebidas
        return "cup"
        
    return valor #np.nan

df["Serving Size"] = df["Serving Size"].apply(limpiar_serving_size)
print(df["Serving Size"].value_counts())

alimentos = df[df["Serving Size"] != "cup"].copy()

print("DATAFRAME ALIMENTOS   ########################################################################")
print(alimentos["Serving Size"].value_counts())
print("SUMA",alimentos["Serving Size"].sum())

print(alimentos.info())

bebidas = df[df["Serving Size"] == "cup"].copy()
print(bebidas["Serving Size"].value_counts())
print(bebidas.info())

print(df["Calories"].value_counts())
print(df["Calories"].info())


print(bebidas[bebidas["Calories"]==bebidas["Calories"].min()][["Item","Serving Size","Calories"]])

racion = alimentos[(alimentos["Serving Size"] >= 400) & (alimentos["Serving Size"] <= 500)].copy()
print(racion["Serving Size"].value_counts())

print (racion.groupby ('Serving Size')['Calories'].sum())

print(alimentos[(alimentos["Serving Size"] >= 400) & (alimentos["Serving Size"] <= 500)][["Item","Serving Size","Calories"]])
print(alimentos[(alimentos["Serving Size"] >= 400) & (alimentos["Calories"] <= 1500)][["Item","Serving Size","Calories"]])

# --- Gráficas para presentación ---
import matplotlib.pyplot as plt

# Gráfica 1: Cantidad de productos por categoría
conteo_categorias = df["Category"].value_counts()
print("\n--- Números Gráfica 1: Productos por categoría (Category) ---")
for categoria, cantidad in conteo_categorias.items():
    print(f"{categoria}: {cantidad}")

plt.figure(figsize=(10, 5))
conteo_categorias.sort_values(ascending=True).plot(kind="barh")
plt.title("Coffee & Tea concentra la mayor cantidad de productos del menú")
plt.xlabel("Cantidad de productos")
plt.ylabel("Categoría")
plt.savefig("grafica1.png", dpi=150, bbox_inches="tight")
plt.close()

# Gráfica 2: Promedio de calorías por categoría
promedio_calorias_cat = df.groupby("Category")["Calories"].mean().sort_values(ascending=False)
print("\n--- Números Gráfica 2: Promedio de calorías por categoría (Category vs Calories) ---")
for categoria, prom_cal in promedio_calorias_cat.items():
    print(f"{categoria}: {prom_cal:.2f}")

plt.figure(figsize=(10, 5))
promedio_calorias_cat.sort_values(ascending=True).plot(kind="barh")
plt.title("Chicken & Fish y Smoothies & Shakes lideran el promedio de calorías")
plt.xlabel("Promedio de calorías")
plt.ylabel("Categoría")
plt.savefig("grafica2.png", dpi=150, bbox_inches="tight")
plt.close()

# Gráfica 3: Tamaño de porción (g) vs. calorías en alimentos
print("\n--- Números Gráfica 3: Tamaño de porción (Serving Size) vs Calorías (Calories) en alimentos ---")
for _, fila in alimentos[["Item", "Serving Size", "Calories"]].iterrows():
    print(f"{fila['Item']} | {fila['Serving Size']} g | {fila['Calories']} cal")

plt.figure(figsize=(9, 5))
plt.scatter(alimentos["Serving Size"], alimentos["Calories"], alpha=0.7)
plt.title("A mayor tamaño de porción en gramos, las calorías tienden a ser más altas")
plt.xlabel("Tamaño de porción (g)")
plt.ylabel("Calorías")
plt.savefig("grafica3.png", dpi=150, bbox_inches="tight")
plt.close()
