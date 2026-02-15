# analise_estatistica.py
# Módulo 21: Análise Estatística e de Incertezas
# Autor: Luiz Tiago Wilcke
# Descrição: Estima incertezas no tempo de vida baseadas em incertezas nos parâmetros de entrada.

import numpy as np
from modelo_novo_vida import lei_de_wilcke
from constantes import M_sol

def calcular_incertezas_vida(M=M_sol, Z=0.02, dM=0.05*M_sol, dZ=0.005):
    """
    Calcula a propagação de incerteza no tempo de vida (Lei de Wilcke).
    
    Args:
        M: Massa
        Z: Metalicidade
        dM: Incerteza na massa
        dZ: Incerteza na metalicidade
        
    Returns:
        t_vida_medio, sigma_t
    """
    # Método de Monte Carlo simples para propagação
    N = 1000
    
    massas = np.random.normal(M, dM, N)
    metalicidades = np.random.normal(Z, dZ, N)
    
    tempos = []
    for m_i, z_i in zip(massas, metalicidades):
        if m_i <= 0 or z_i <= 0: continue
        t = lei_de_wilcke(m_i, z_i)
        tempos.append(t)
        
    tempos = np.array(tempos)
    
    media = np.mean(tempos)
    desvio = np.std(tempos)
    
    return media, desvio
