# luminosidade.py
# Módulo 12: Equação de Transporte de Energia (Luminosidade)
# Autor: Luiz Tiago Wilcke
# Descrição: Define a derivada da luminosidade em relação ao raio (dL/dr).

import math
from energia import calcular_epsilon_total

def diferencial_luminosidade(r, rho, epsilon):
    """
    Calcula dL/dr = 4 * pi * r^2 * rho * epsilon
    """
    return 4.0 * math.pi * (r**2) * rho * epsilon
