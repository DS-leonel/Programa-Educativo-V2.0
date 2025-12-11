import sympy as sp
import numpy as np
import random 

## =========================================================
## 1. MÓDULO SYMpy: CÁLCULO ESTRUCTURADO (POO)
## =========================================================

class CalculadoraSimbolica:
    """
    Clase para manejar operaciones simbólicas avanzadas (SymPy).
    Cumple con: SymPy, Derivada Parcial, Integrales, Mostrar Pasos.
    """
    def __init__(self):
        # Definición centralizada de variables simbólicas
        self.x, self.y, self.z = sp.symbols('x y z')

    def generar_funcion_multivariable(self):
        """Genera dinámicamente una función apta para derivadas parciales."""
        # Generación de coeficientes aleatorios
        a = random.randint(2, 5) 
        b = random.randint(2, 4) 
        c = random.randint(1, 10) 
        
        # Estructura de la función: f(x, y) = a*x^b + c*y*z
        funcion = a * self.x**b + c * self.y * self.z
        return funcion

    def demostrar_derivada_parcial(self, funcion):
        """Calcula y presenta la Derivada Parcial con el paso simbólico."""
        
        derivada_x = sp.diff(funcion, self.x)
        
        print("\n   A. REQUISITO: Derivada Parcial respecto a 'x' (∂f/∂x)")
        print(f"      * Función: f(x, y, z) = {funcion}")
        print(f"      * **Paso Simbólico** (Base para 'Mostrar Pasos'): ∂/∂x ({funcion})")
        print(f"      * Resultado: {derivada_x}") # 

    def demostrar_integral_indefinida(self, funcion):
        """Calcula y presenta la Integral Indefinida."""
        
        # Integramos la función respecto a 'x'
        integral_ej = sp.integrate(funcion, self.x)
        
        print("\n   B. REQUISITO: Integral Indefinida")
        print(f"      * Función a integrar: ∫ {funcion} dx")
        print(f"      * Resultado: {integral_ej} + C")


## =========================================================
## 2. MÓDULO NUMPY: CATEGORÍAS Y CÁLCULO NUMÉRICO
## =========================================================

def modulo_algebra_numpy():
    """
    Función para demostrar ejercicios de otras categorías (Álgebra Lineal) 
    y el uso de NumPy.
    Cumple con: NumPy, Ejercicios Diferentes Categorías/Niveles.
    """
    print("\n=========================================================")
    print("--- 2. MODULO NUMPY: ÁLGEBRA LINEAL Y CÁLCULO NUMÉRICO ---")
    
    # Generación de matrices dinámicas para el ejercicio (usando NumPy)
    A = np.random.randint(1, 10, size=(3, 2)) # Matriz 3x2
    B = np.random.randint(1, 10, size=(2, 4)) # Matriz 2x4
    
    # Operación de Álgebra Lineal
    C = A @ B 
    
    print("\n[EJERCICIO DE CATEGORÍA] Multiplicación de Matrices:")
    print(f"   Demostración de NumPy para cálculos de Álgebra Lineal ({A.shape} x {B.shape})")
    print("   Matriz A:")
    print(A)
    print("   Matriz B:")
    print(B)
    print(f"\n   * Resultado (Matriz {C.shape[0]}x{C.shape[1]}):")
    print(C) # 

## =========================================================
## 3. FUNCIÓN PRINCIPAL DE EJECUCIÓN (Ambiente Dinámico)
## =========================================================

if __name__ == "__main__":
    print("\n*** ADELANTO ESTRUCTURADO PROGRAMA PYTHON V2.0 ***")
    print("Nivel: 4to Semestre - Enfoque en Modularidad y POO")
    print("=========================================================")
    
    # 1. Ejecución del Módulo SymPy (Cálculo Simbólico)
    print("\n[MÓDULO DE CÁLCULO] - SymPy")
    calc = CalculadoraSimbolica()
    
    funcion_generada = calc.generar_funcion_multivariable()
    
    # Demostraciones
    calc.demostrar_derivada_parcial(funcion_generada)
    calc.demostrar_integral_indefinida(funcion_generada)
    
    # 2. Ejecución del Módulo NumPy (Cálculo Numérico)
    modulo_algebra_numpy()
    
    print("\n=========================================================")
