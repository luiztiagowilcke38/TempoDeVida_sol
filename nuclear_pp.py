# nuclear_pp.py
# Módulo 5: Reações Nucleares - Cadeia Proton-Proton
# Autor: Luiz Tiago Wilcke
# Descrição: Calcula a taxa de geração de energia pela cadeia PP.

from constantes import Na

def calcular_pp(rho, T, X):
    """
    Calcula epsilon_pp (erg / g / s).
    
    Fórmula aproximada:
    epsilon_pp ~ epsilon_0 * rho * X^2 * (T/10^6)^4
    
    Valores mais precisos (Hansen et al.):
    epsilon_pp = 2.38e6 * rho * X^2 * T6^(-2/3) * exp(-33.80 * T6^(-1/3))
    
    Onde T6 = T / 10^6
    """
    T6 = T / 1.0e6
    if T6 <= 0.001: return 0.0 # Evita divisão por zero ou T muito baixo
    
    # Constante de escala para CGS
    # 2.38e6 base 
    # Fator de blindagem eletrônica (screening) f_pp ~ 1 para o Sol (simplificado)
    
    # psi_pp considera a ramificação ppI, ppII, ppIII
    # Para T < 1.5e7 (Sol), ppI domina.
    psi_pp = 1.0 
    
    c_pp = 2.38e6
    
    # Termo exponencial principal
    term_exp = -33.80 * (T6**(-1.0/3.0))
    
    epsilon_pp = c_pp * rho * (X**2) * (T6**(-2.0/3.0)) * math.exp(term_exp) * psi_pp
    
    return epsilon_pp
    
import math
