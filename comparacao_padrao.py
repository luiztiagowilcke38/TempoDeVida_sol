# comparacao_padrao.py
# Módulo 20: Comparação com Modelo Padrão
# Autor: Luiz Tiago Wilcke
# Descrição: Compara os resultados da simulação com o Modelo Solar Padrão (SSM).

from constantes import L_sol, R_sol, T_eff_sol, M_sol

def comparar_com_sol_atual(L_calc, R_calc, Teff_calc, idade_ano):
    """
    Compara os parâmetros calculados com os do Sol atual (4.6 Ganos).
    """
    
    # Valores de referência para o Sol em t=4.6e9 anos
    # L ~ 1.0 L_sol, R ~ 1.0 R_sol, Teff ~ 5772 K
    
    erro_L = (L_calc - L_sol) / L_sol * 100.0
    erro_R = (R_calc - R_sol) / R_sol * 100.0
    erro_T = (Teff_calc - T_eff_sol) / T_eff_sol * 100.0
    
    return {
        'Erro_Luminosidade (%)': erro_L,
        'Erro_Raio (%)': erro_R,
        'Erro_Temperatura (%)': erro_T
    }
