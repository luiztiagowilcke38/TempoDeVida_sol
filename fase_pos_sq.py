# fase_pos_sq.py
# Módulo 18: Evolução Pós-Sequência Principal
# Autor: Luiz Tiago Wilcke
# Descrição: Estima o tempo de vida na fase de Gigante Vermelha (RGB) e Ramo Assintótico (AGB).

def estimar_tempo_rgb(M, t_ms):
    """
    Estima o tempo na fase Red Giant Branch (RGB).
    Tipicamente 10% do tempo de sequência principal para estrelas tipo Sol.
    """
    return 0.12 * t_ms

def estimar_tempo_agb(M, t_ms):
    """
    Estima o tempo na fase Asymptotic Giant Branch (He burning shell).
    """
    return 0.02 * t_ms

def calcular_vida_total(M, t_ms):
    """
    Soma os tempos das fases principais.
    """
    t_rgb = estimar_tempo_rgb(M, t_ms)
    t_agb = estimar_tempo_agb(M, t_ms)
    
    return t_ms + t_rgb + t_agb
