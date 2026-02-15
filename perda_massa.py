# perda_massa.py
# Módulo 19: Perda de Massa Estelar
# Autor: Luiz Tiago Wilcke
# Descrição: Calcula a taxa de perda de massa (Vento Estelar).

from constantes import G, M_sol, R_sol, L_sol

def calcular_perda_massa_reimers(L, R, M, eta=0.5):
    """
    Fórmula de Reimers para perda de massa em gigantes vermelhas.
    dM/dt = -4e-13 * eta * (L/L_sol) * (R/R_sol) / (M/M_sol)  [M_sol / ano]
    
    Args:
        L: Luminosidade [erg/s]
        R: Raio [cm]
        M: Massa [g]
        eta: Fator de eficiência (0.5 a 1.0 típicos)
        
    Returns:
        dM_dt: Taxa de perda em g/s
    """
    l_ratio = L / L_sol
    r_ratio = R / R_sol
    m_ratio = M / M_sol
    
    dm_dt_sol_yr = -4.0e-13 * eta * (l_ratio * r_ratio) / m_ratio
    
    # Converter M_sol/ano para g/s
    # 1 M_sol ~ 2e33 g
    # 1 ano ~ 3.15e7 s
    # fator = 2e33 / 3.15e7 ~ 6.3e25
    
    fator_conversao = M_sol / 3.15576e7
    
    return dm_dt_sol_yr * fator_conversao
