# eos.py
# Módulo 3: Equação de Estado (Equation of State)
# Autor: Luiz Tiago Wilcke
# Descrição: Calcula a densidade e outras variáveis termodinâmicas dadas P e T.
# Considera: Gás Ideal + Pressão de Radiação.
# Nota: Degenerescência eletrônica simplificada apenas para alerta.

import math
from constantes import kb, mp, a, c

def calcular_densidade(P, T, X, Y, Z):
    """
    Calcula a densidade (rho) baseada na pressão (P) e temperatura (T).
    Assume gás ideal + radiação.
    
    Args:
        P (float): Pressão total [dina/cm^2]
        T (float): Temperatura [K]
        X (float): Fração de H
        Y (float): Fração de He
        Z (float): Fração de Metais
    
    Returns:
        rho (float): Densidade [g/cm^3]
    """
    # Peso molecular médio (mu)
    # mu approx 1 / (2X + 0.75Y + 0.5Z) para gás totalmente ionizado
    mu = 1.0 / (2.0 * X + 0.75 * Y + 0.5 * Z)
    
    # Pressão de Radiação: P_rad = a * T^4 / 3
    P_rad = (a * T**4) / 3.0
    
    # Pressão de Gás: P_gas = P - P_rad
    P_gas = P - P_rad
    
    if P_gas <= 0:
        # Situação fisicamente instável ou dominada por radiação extrema (retorno seguro)
        return 1e-10
    
    # Eq. Gás Ideal: P_gas = (rho * k_B * T) / (mu * m_p)
    # => rho = (P_gas * mu * m_p) / (k_B * T)
    rho = (P_gas * mu * mp) / (kb * T)
    
    return rho

def calcular_pressao(rho, T, X, Y, Z):
    """
    Calcula a pressão total dada a densidade e temperatura.
    
    Args:
        rho (float): Densidade [g/cm^3]
        T (float): Temperatura [K]
        X, Y, Z (float): Composições
        
    Returns:
        P (float): Pressão total [dina/cm^2]
    """
    mu = 1.0 / (2.0 * X + 0.75 * Y + 0.5 * Z)
    
    # P_gas
    P_gas = (rho * kb * T) / (mu * mp)
    
    # P_rad
    P_rad = (a * T**4) / 3.0
    
    return P_gas + P_rad

def flag_degenerescencia(rho, T):
    """
    Verifica se a degenerescência eletrônica é significativa.
    Critério aproximado: P_degen > P_gas_ideal
    """
    # Constante aproximada para degenerescência não-relativística
    K1 = 1.0036e13 
    # Aproximação mu_e = 2 / (1 + X)
    # P_degen = K1 * (rho / mu_e)^(5/3)
    
    # Simples verificação qualitativa
    limite = 1e-8 # Valor arbitrário para retorno booleano neste modelo simples
    return False # Implementação simplificada para este estágio
