# massa.py
# Módulo 10: Equação de Conservação de Massa
# Autor: Luiz Tiago Wilcke
# Descrição: Define a derivada da massa em relação ao raio (dM/dr).

import math

def diferencial_massa(r, rho):
    """
    Calcula dM/dr = 4 * pi * r^2 * rho
    """
    return 4.0 * math.pi * (r**2) * rho
