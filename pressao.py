# pressao.py
# Módulo 11: Equação de Equilíbrio Hidrostático
# Autor: Luiz Tiago Wilcke
# Descrição: Define a derivada da pressão em relação ao raio (dP/dr).

from constantes import G

def diferencial_pressao(r, rho, M_r):
    """
    Calcula dP/dr = - (G * M_r * rho) / r^2
    """
    if r <= 0: return 0.0
    
    return - (G * M_r * rho) / (r**2)
