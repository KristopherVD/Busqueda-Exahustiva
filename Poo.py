import numpy as np
import matplotlib.pyplot as plt

class OptimizadorUnidimensional:

    def __init__(self, funcion, inicio, fin, precision=0.001):
        self.funcion = funcion
        self.inicio = inicio
        self.fin = fin
        self.precision = precision

    def buscar_minimo(self):
        x = self.inicio

        mejor_x = x
        mejor_valor = self.funcion(x)

        while x <= self.fin:
            valor_actual = self.funcion(x)

            if valor_actual < mejor_valor:
                mejor_valor = valor_actual
                mejor_x = x

            x += self.precision

        return mejor_x, mejor_valor

    def graficar(self, titulo):
        x = np.arange(self.inicio, self.fin, self.precision)
        y = self.funcion(x)

        mejor_x, mejor_valor = self.buscar_minimo()

        plt.plot(x, y, color="blue", label="Función")
        plt.scatter(mejor_x, mejor_valor, color="orange", s=80, label="Mínimo")

        plt.xlabel("x")
        plt.ylabel("f(x)")
        plt.title(titulo)
        plt.legend()
        plt.show()


# ===============================
# FUNCIONES DE PRUEBA
# ===============================

f1 = lambda x: x**2 - 4*x + 4
f2 = lambda x: x + np.sin(x)
f3 = lambda x: x**4 - 14*x**3 + 60*x**2 - 70*x


# ===============================
# EJECUCIÓN
# ===============================

optimizador1 = OptimizadorUnidimensional(f1, 0, 5)
optimizador2 = OptimizadorUnidimensional(f2, 0, 10)
optimizador3 = OptimizadorUnidimensional(f3, 0, 5)

resultado1 = optimizador1.buscar_minimo()
resultado2 = optimizador2.buscar_minimo()
resultado3 = optimizador3.buscar_minimo()

print("RESULTADOS\n")

print("Función 1:")
print("x mínimo =", resultado1[0])
print("f(x) =", resultado1[1])
print()

print("Función 2:")
print("x mínimo =", resultado2[0])
print("f(x) =", resultado2[1])
print()

print("Función 3:")
print("x mínimo =", resultado3[0])
print("f(x) =", resultado3[1])
print()

# ===============================
# GRÁFICAS
# ===============================

optimizador1.graficar("f(x) = x^2 - 4x + 4")
optimizador2.graficar("f(x) = x + sen(x)")
optimizador3.graficar("f(x) = x^4 - 14x^3 + 60x^2 - 70x")