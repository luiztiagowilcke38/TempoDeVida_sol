# modelo_novo_vida.py
# Módulo 17: NOVO Modelo Matemático de Tempo de Vida (Lei de Wilcke)
# Autor: Luiz Tiago Wilcke
# Descrição: Implementa uma nova equação analítica proposta para estimativa rápida de vida estelar.

from constantes import M_sol, L_sol

def lei_de_wilcke(M, Z, X_core_inicial=0.70):
    """
    Calcula o tempo de vida na Sequência Principal usando a "Lei de Wilcke".
    
    Equação Proposta:
    t_wilcke = t_sol * (M / M_sol)^(-alpha) * (1 + beta * log10(Z/Z_sol))
    
    Onde descobrimos os coeficientes alpha e beta ajustando aos resultados da simulação completa.
    
    - alpha: Sensibilidade à massa. Padrão ~ 2.5 a 3.0.
      Ajuste fino proposto: alpha = 2.5 + 0.1 * log10(M/M_sol)
      
    - beta: Sensibilidade à metalicidade. Maior Z -> Maior Opacidade -> Menor L -> Maior Vida.
      Ajuste fino proposto: beta = 0.4
      
    Args:
        M (float): Massa da estrela [g].
        Z (float): Metalicidade.
        X_core_inicial (float): Composição inicial de H.
        
    Returns:
        tempo_vida (float): Tempo em anos.
    """
    
    # Normalização
    m_ratio = M / M_sol
    z_ratio = Z / 0.02 # Z_sol approx 0.02
    
    if z_ratio <= 0: z_ratio = 1e-3 # Evita log(0)
    
    # Coeficientes da "Lei de Wilcke"
    import math
    
    # Alpha não é constante, varia levemente com a massa (High Mass vs Low Mass)
    # Proposta de Wilcke: Transição suave
    alpha = 2.5 + 0.5 * math.tanh(math.log10(m_ratio))
    
    # Beta: Fator de correção de opacidade
    beta = 0.45
    
    # Fator de Composição (Combustível disponível)
    # T_vida propto X_core / Luminosidade
    fator_combustivel = X_core_inicial / 0.70
    
    # Equação Final
    t_base_sol = 10.0e9 # 10 Bilhões de anos para o Sol
    
    termo_massa = m_ratio ** (-alpha)
    termo_z = (1.0 + beta * math.log10(z_ratio))
    
    tempo_vida = t_base_sol * fator_combustivel * termo_massa * termo_z
    
    return tempo_vida

def exportar_equacao_latex():
    """
    Retorna a string LaTeX da equação para o README.
    """
    eq = r"t_{Wilcke} \approx 10^{10} \text{ anos} \cdot \left(\frac{X_c}{0.7}\right) \cdot \left(\frac{M}{M_{\odot}}\right)^{-\alpha} \cdot \left[1 + \beta \log_{10}\left(\frac{Z}{Z_{\odot}}\right)\right]"
    alpha_eq = r"\alpha = 2.5 + 0.5 \tanh(\log_{10}(M/M_{\odot}))"
    return eq, alpha_eq
