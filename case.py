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
