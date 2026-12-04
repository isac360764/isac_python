import math

lecturas = []
print("Ingrese 15 lecturas de temperatura:")
for i in range(15):
    lecturas.append(float(input(f"Lectura {i + 1}: ").strip()))

promedio = sum(lecturas) / len(lecturas)
varianza = sum((valor - promedio) ** 2 for valor in lecturas) / len(lecturas)
desviacion = math.sqrt(varianza)
limite = 2.5 * desviacion
anomalias = []
if desviacion != 0:
    anomalias = [(i + 1, valor) for i, valor in enumerate(lecturas)
                 if abs(valor - promedio) > limite]

print(f"Promedio: {promedio:.2f} C")
print(f"Desviación estándar poblacional: {desviacion:.2f}")
print("Anomalías (instante, lectura):")
for instante, lectura in anomalias:
    if desviacion != 0:
        print(f"Instante {instante}: {lectura:.2f} C")
