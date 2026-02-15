# gradientes.py
# Módulo 9: Gradientes Estelares
# Autor: Luiz Tiago Wilcke
# Descrição: Calcula os gradientes adiabático e radiativo.

from constantes import G, a, c, sigma_sb
from opacidade import calcular_opacidade
import math

def calcular_convec(P, T):
    """
    Retorna o gradiente adiabático (nabla_ad) assumindo gás ideal monoatômico.
    nabla_ad = (dlnT/dlnP) quando entropia é constante.
    Valor clássico = 0.4 (gamma-1)/gamma onde gamma=5/3.
    """
    return 0.4

def calcular_nabla_rad(P, T, M_r, L_r, kappa):
    """
    Calcula o gradiente radiativo (nabla_rad).
    nabla_rad = (3 * kappa * L_r * P) / (16 * pi * a * c * G * M_r * T^4)
    
    Args:
        P (float): Pressão local.
        T (float): Temperatura local.
        M_r (float): Massa contida no raio r.
        L_r (float): Luminosidade através do raio r.
        kappa (float): Opacidade.
    
    Returns:
        nabla_rad (float): O gradiente radiativo ideal.
    """
    if M_r <= 0: return 0.0 # No centro, evita divisão por zero
    
    pi = math.pi
    
    numerador = 3.0 * kappa * L_r * P
    denominador = 16.0 * pi * a * c * G * M_r * (T**4)
    
    return numerador / denominador
