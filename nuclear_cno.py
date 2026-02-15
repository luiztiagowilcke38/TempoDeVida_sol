# nuclear_cno.py
# Módulo 6: Reações Nucleares - Ciclo CNO
# Autor: Luiz Tiago Wilcke
# Descrição: Calcula a taxa de geração de energia pelo ciclo CNO.

import math

def calcular_cno(rho, T, X, Z_cno):
    """
    Calcula epsilon_cno (erg / g / s).
    
    Fórmula aproximada (Hansen et al.):
    epsilon_cno = 8.67e27 * rho * X * Z_cno * T6^(-2/3) * exp(-152.28 * T6^(-1/3))
    
    Onde T6 = T / 10^6
    Z_cno: abundância de carbono, nitrogênio e oxigênio (aprox Z/2)
    """
    T6 = T / 1.0e6
    if T6 <= 0.001: return 0.0
    
    c_cno = 8.67e27
    
    term_exp = -152.28 * (T6**(-1.0/3.0))
    
    epsilon_cno = c_cno * rho * X * Z_cno * (T6**(-2.0/3.0)) * math.exp(term_exp)
    
    return epsilon_cno
