# temperatura.py
# Módulo 13: Equação do Gradiente de Temperatura
# Autor: Luiz Tiago Wilcke
# Descrição: Define a derivada da temperatura em relação ao raio (dT/dr).

from constantes import G, M_sol
from gradientes import calcular_nabla_rad, calcular_convec
from transporte import criterio_schwarzschild

def diferencial_temperatura(r, P, T, M_r, L_r, rho, kappa):
    """
    Calcula dT/dr.
    
    1. Calcula nabla_rad.
    2. Calcula nabla_ad.
    3. Verifica estabilidade (Schwarzschild).
    4. Seleciona nabla entao calcula dT/dr.
    
    dT/dr = - (G * M_r * rho * T) / (P * r^2) * nabla
    Ou alternativamente usando a definição de nabla (dlnT/dlnP):
    dT/dr = (T/P) * nabla * (dP/dr)
    """
    if r <= 0: return 0.0
    
    # Calcular gradientes
    nabla_rad = calcular_nabla_rad(P, T, M_r, L_r, kappa)
    nabla_ad = calcular_convec(P, T)
    
    # Critério de Schwarzschild
    estavel, nabla_eff = criterio_schwarzschild(nabla_rad, nabla_ad)
    
    # dP/dr local (recalculando para uso na equação)
    dP_dr = - (G * M_r * rho) / (r**2)
    
    # dT/dr = (T/P) * nabla_eff * dP/dr
    dT_dr = (T / P) * nabla_eff * dP_dr
    
    return dT_dr
