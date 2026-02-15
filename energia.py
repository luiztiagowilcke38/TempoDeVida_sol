# energia.py
# Módulo 7: Geração Total de Energia
# Autor: Luiz Tiago Wilcke
# Descrição: Combina as taxas de produção de energia nuclear.

from nuclear_pp import calcular_pp
from nuclear_cno import calcular_cno

def calcular_epsilon_total(rho, T, X, Z):
    """
    Calcula a taxa total de geração de energia nuclear (epsilon).
    
    Args:
        rho (float): Densidade [g/cm^3]
        T (float): Temperatura [K]
        X (float): Fração de Hidrogênio
        Z (float): Fração de Metais
        
    Returns:
        epsilon (float): Energia gerada por unidade de massa [erg/g/s]
    """
    # Estimar Z_cno como aproximadamente metade de Z para estrelas tipo Sol
    Z_cno = Z / 2.0
    
    eps_pp = calcular_pp(rho, T, X)
    eps_cno = calcular_cno(rho, T, X, Z_cno)
    
    # Pode-se adicionar termo de queima de Hélio (Triple-Alpha) se T > 1e8 K
    eps_3alpha = 0.0
    if T > 8.0e7:
        # Implementação futura se necessário para fase Red Giant tardia
        pass
        
    return eps_pp + eps_cno + eps_3alpha
