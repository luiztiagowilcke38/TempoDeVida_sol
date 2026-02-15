# passo_tempo.py
# Módulo 16: Controle de Passo de Tempo (Time Step)
# Autor: Luiz Tiago Wilcke
# Descrição: Calcula o passo de tempo ideal (dt) para evolução.

def calcular_dt(X_centro, epsilon_centro, X_limit_change=0.05):
    """
    Calcula dt tal que a variação de X no centro não exceda X_limit_change.
    
    dX/dt ~ - epsilon / Q
    dt = X_limit_change / |dX/dt| = X_limit_change * Q / epsilon
    """
    if epsilon_centro <= 0: return 1.0e14 # Valor default grande ( ~3 milhoes de anos)
    
    Q = 6.4e18
    
    dt = X_limit_change * Q / epsilon_centro
    
    # Limites de segurança (min 1000 anos, max 100 milhões de anos)
    seg_ano = 3.15e7
    min_dt = 1000.0 * seg_ano
    max_dt = 1.0e8 * seg_ano
    
    if dt < min_dt: dt = min_dt
    if dt > max_dt: dt = max_dt
    
    return dt
