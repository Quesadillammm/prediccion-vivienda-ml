import joblib
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# predecir precios de viviendas segun la  superficie en m2

# datos de entrenamiento X y Y
x = np.array([[70],[80],[90],[100],[110],[120],[130],[140],[150]])

y = np.array([420000000, 800000000, 900000000, 1500000000, 1800000000, 2100000000, 2400000000, 2700000000, 3000000000])

# prediccion de prueba
model = LinearRegression()
model.fit(x, y)

# #predicciones de prueba
# y_pred = model.predict(x)

# #imprimir los coeficientes del modelo
# print("Coeficiente de regresión:", model.coef_[0])
# print("Término independiente:", model.intercept_)

# #graficar datos reales
# plt.scatter(x, y, color='red', label='Datos reales')

# # graficar la linea de regresion
# plt.plot(x, y_pred, color='blue', label='Línea de regresión')

# #mostrar la grafica
# plt.show()
# Guardar(Serializar) el moodelo entrenado en un archivo
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model/linear_model.joblib"
MODEL_PATH.parent.mkdir(exist_ok=True)

joblib.dump(model, MODEL_PATH)