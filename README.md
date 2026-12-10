# Análisis nutricional del menú de McDonald's con Pandas

## Base de datos
Información nutricional del menú de McDonald's (`menu.csv`, fuente: Kaggle)[cite: 1]. Contiene **260 filas y 24 columnas** sin valores nulos, distribuidas en 9 categorías de alimentos y bebidas (como *Coffee & Tea*, *Breakfast*, *Smoothies & Shakes*, entre otras).

## Hipótesis
Las raciones de alimentos con un peso entre **400 g y 500 g** no superan las **1,500 calorías** por porción, mientras que existen bebidas con **0 calorías**.

## Cómo la resolví
- Limpié y estandaricé la columna `Serving Size` con una función personalizada (`apply`) para extraer el peso en gramos de los alimentos y clasificar las bebidas como `"cup"`[cite: 1]
- Separé el dataset en dos DataFrames: **alimentos** (118 registros) y **bebidas** (142 registros)[cite: 1]
- Filtré las bebidas con menor aporte calórico (`min()`) y los alimentos con porciones de entre 400 g y 500 g, agrupando por tamaño de porción (`groupby`) para analizar sus calorías[cite: 1]

## Resultado
Se cumplió:
- **Alimentos de 400 g a 500 g:** Se encontraron **6 productos** (4 desayunos *Big Breakfast with Hotcakes* y 2 postres *McFlurry*), todos dentro del rango de **810 a 1,150 calorías** (ninguno supera las 1,500 calorías).
- **Bebidas con 0 calorías:** Se identificaron **16 bebidas** con 0 calorías (como *Diet Coke*, *Diet Dr Pepper*, *Iced Tea*, *Coffee* y *Dasani Water Bottle*).

Hecho por Ana en Algorithmics.
