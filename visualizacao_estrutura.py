# visualizacao_estrutura.py
# Módulo 22: Visualização da Estrutura Interna
# Autor: Luiz Tiago Wilcke
# Descrição: Gera gráficos dos perfis internos (P, T, rho, L vs r/R).

import matplotlib.pyplot as plt
import numpy as np

def plotar_perfis_internos(r_vals, P_vals, T_vals, M_vals, L_vals, rho_vals, nome_arquivo="perfil_interno.png"):
    """
    Gera 4 subplots com os perfis de Pressão, Temperatura, Massa e Luminosidade.
    """
    # Normalizar raio
    R_surface = r_vals[-1]
    r_norm = np.array(r_vals) / R_surface
    
    fig, axs = plt.subplots(2, 2, figsize=(12, 10))
    fig.suptitle('Estrutura Interna Estelar (Modelo Luiz Tiago Wilcke)', fontsize=16)
    
    # Pressão
    axs[0, 0].plot(r_norm, P_vals, 'b-', label='Pressão')
    axs[0, 0].set_xlabel('r / R*')
    axs[0, 0].set_ylabel('Pressão (dina/cm²)')
    axs[0, 0].set_title('Perfil de Pressão')
    axs[0, 0].grid(True)
    
    # Temperatura
    axs[0, 1].plot(r_norm, T_vals, 'r-', label='Temperatura')
    axs[0, 1].set_xlabel('r / R*')
    axs[0, 1].set_ylabel('Temperatura (K)')
    axs[0, 1].set_title('Perfil de Temperatura')
    axs[0, 1].grid(True)
    
    # Massa e Luminosidade (Normalizados pelo total)
    M_total = M_vals[-1]
    L_total = L_vals[-1]
    
    axs[1, 0].plot(r_norm, np.array(M_vals)/M_total, 'g-', label='Massa (m/M*)')
    axs[1, 0].plot(r_norm, np.array(L_vals)/L_total, 'y--', label='Luminosidade (l/L*)')
    axs[1, 0].set_xlabel('r / R*')
    axs[1, 0].set_ylabel('Fração Cumulativa')
    axs[1, 0].set_title('Distribuição de Massa e Energia')
    axs[1, 0].legend()
    axs[1, 0].grid(True)
    
    # Densidade (Log)
    axs[1, 1].plot(r_norm, np.log10(rho_vals), 'k-', label='Log(Densidade)')
    axs[1, 1].set_xlabel('r / R*')
    axs[1, 1].set_ylabel('log(rho) [g/cm³]')
    axs[1, 1].set_title('Perfil de Densidade')
    axs[1, 1].grid(True)
    
    plt.tight_layout()
    plt.savefig(nome_arquivo)
    plt.close()
