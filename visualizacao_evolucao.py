# visualizacao_evolucao.py
# Módulo 23: Visualização da Evolução Temporal
# Autor: Luiz Tiago Wilcke
# Descrição: Gera gráficos da evolução temporal e Diagrama HR.

import matplotlib.pyplot as plt
import numpy as np
from constantes import L_sol, R_sol

def plotar_evolucao_temporal(tempos, L_hist, R_hist, T_c_hist, X_c_hist, Teff_hist, prefixo="evolucao"):
    """
    Gera múltiplos gráficos de evolução.
    
    Args:
        tempos: Lista de tempos (anos).
        L_hist: Luminosidade (erg/s).
        R_hist: Raio (cm).
        T_c_hist: Temperatura central (K).
        X_c_hist: Fração de H central.
        Teff_hist: Temperatura efetiva (K).
    """
    tempos_gyr = np.array(tempos) / 1.0e9 # Bilhões de anos
    
    # 1. Luminosidade vs Tempo
    plt.figure(figsize=(8, 6))
    plt.plot(tempos_gyr, np.array(L_hist)/L_sol, 'y-', lw=2)
    plt.xlabel('Idade (Bilhões de Anos)')
    plt.ylabel('Luminosidade (L/L_sol)')
    plt.title('Evolução da Luminosidade')
    plt.grid(True)
    plt.savefig(f"{prefixo}_luminosidade.png")
    plt.close()
    
    # 2. Raio vs Tempo
    plt.figure(figsize=(8, 6))
    plt.plot(tempos_gyr, np.array(R_hist)/R_sol, 'b-', lw=2)
    plt.xlabel('Idade (Bilhões de Anos)')
    plt.ylabel('Raio (R/R_sol)')
    plt.title('Evolução do Raio')
    plt.grid(True)
    plt.savefig(f"{prefixo}_raio.png")
    plt.close()
    
    # 3. Temperatura Central vs Tempo
    plt.figure(figsize=(8, 6))
    plt.plot(tempos_gyr, np.array(T_c_hist)/1e6, 'r-', lw=2)
    plt.xlabel('Idade (Bilhões de Anos)')
    plt.ylabel('Temperatura Central (Milhões K)')
    plt.title('Aquecimento do Núcleo')
    plt.grid(True)
    plt.savefig(f"{prefixo}_temp_central.png")
    plt.close()
    
    # 4. Combustível Central (X) vs Tempo
    plt.figure(figsize=(8, 6))
    plt.plot(tempos_gyr, X_c_hist, 'g-', lw=2)
    plt.xlabel('Idade (Bilhões de Anos)')
    plt.ylabel('Fração de Hidrogênio Central (X)')
    plt.title('Esgotamento do Hidrogênio no Núcleo')
    plt.grid(True)
    plt.savefig(f"{prefixo}_combustivel.png")
    plt.close()
    
    # 5. Temperatura Efetiva vs Tempo (Gráfico 10)
    plt.figure(figsize=(8, 6))
    plt.plot(tempos_gyr, Teff_hist, 'm-', lw=2)
    plt.xlabel('Idade (Bilhões de Anos)')
    plt.ylabel('Temperatura Efetiva (K)')
    plt.title('Evolução da Temperatura Superficial')
    plt.grid(True)
    plt.savefig(f"{prefixo}_teff.png")
    plt.close()

def plotar_diagrama_hr(L_hist, Teff_hist, nome_arquivo="diagrama_hr.png"):
    """
    Plota o Diagrama Hertzsprung-Russell evolutivo.
    """
    plt.figure(figsize=(8, 8))
    
    # Log-Log plot, eixo T invertido
    log_L = np.log10(np.array(L_hist) / L_sol)
    log_Teff = np.log10(Teff_hist)
    
    plt.plot(log_Teff, log_L, 'k-', lw=2, label='Trajetória Evolutiva')
    plt.scatter(log_Teff[0], log_L[0], c='green', marker='o', label='Início de ZAMS')
    plt.scatter(log_Teff[-1], log_L[-1], c='red', marker='x', label='Fim da Sequência Principal')
    plt.scatter(np.log10(5772), 0, c='yellow', edgecolors='orange', s=100, label='Sol Atual')
    
    plt.gca().invert_xaxis() # Convenção astronômica: T decresce para a direita
    plt.xlabel('log(T_eff) [K]')
    plt.ylabel('log(L/L_sol)')
    plt.title('Diagrama Hertzsprung-Russell Evolutivo')
    plt.legend()
    plt.grid(True, which="both", ls="--")
    plt.savefig(nome_arquivo)
    plt.close()
