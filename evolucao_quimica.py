# evolucao_quimica.py
# Módulo 15: Evolução Química
# Autor: Luiz Tiago Wilcke
# Descrição: Atualiza a composição química (transformação de H em He) devido às reações nucleares.

from constantes import mp

def atualizar_composicao(X_old, Y_old, Z_old, epsilon, rho, dt):
    """
    Calcula os novos X, Y, Z após um intervalo de tempo dt.
    
    dX/dt = - (epsilon / Q)
    Onde Q é a energia gerada por grama de hidrogênio transmutado.
    Q_pp ~ 6.3e18 erg/g (Aproximadamente, E=mc^2 * 0.007)
    
    Args:
        X_old, Y_old, Z_old: Composições atuais.
        epsilon (float): Taxa de geração de energia [erg/g/s].
        rho (float): Densidade (não usada diretamente na eq simplificada, mas pode ser útil).
        dt (float): Passo de tempo [s].
        
    Returns:
        X_new, Y_new, Z_new
    """
    # Energia liberada por grama de H convertido em He ~ 6.3e18 erg/g
    # 4H -> He + 2e+ + 2nu + 26.7 MeV
    # 26.7 MeV = 4.28e-5 erg
    # 4 protons = 6.69e-24 g
    # Q = 4.28e-5 / 6.69e-24 ~ 6.4e18 erg/g
    Q = 6.4e18
    
    dX = - (epsilon / Q) * dt
    
    X_new = X_old + dX
    Y_new = Y_old - dX # Conservação de massa: o que sai de H vai para He (aprox)
    Z_new = Z_old      # Metais constantes (para estrelas sequência principal de baixa massa)
    
    # Proteção
    if X_new < 0: X_new = 0.0
    if Y_new > 1.0 - Z_new: Y_new = 1.0 - Z_new
    
    return X_new, Y_new, Z_new
