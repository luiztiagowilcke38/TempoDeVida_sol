# opacidade.py
# Módulo 4: Opacidade Estelar (Opacity)
# Autor: Luiz Tiago Wilcke
# Descrição: Calcula a opacidade média de Rosseland considerando Espalhamento Eletrônico, Livre-Livre e H-.

import math

def calcular_opacidade(rho, T, X, Y, Z):
    """
    Calcula a opacidade (kappa) em cm^2/g.
    Combina:
    1. Espalhamento Eletrônico (kappa_es)
    2. Livre-Livre (Kramer's opacity) (kappa_ff)
    3. H- (Íon Hidrogênio Negativo) (kappa_h_minus)
    
    Usa a aproximação harmônica inversa para combinação.
    """
    # 1. Espalhamento Eletrônico (Electron Scattering)
    # Independente de T, depende de X
    kappa_es = 0.2 * (1 + X)
    
    # 2. Livre-Livre (Kramer's Opacity)
    # kappa_ff = K0 * rho * T^-3.5
    # K0 approx 4e22 * (1+X) * (Z+X) (fórmula simplificada)
    # Usando valor típico para K0 ~ 4e25 para fins de escala CGS
    # K_ff ~ 3.68e22 * (g_ff) * (1-Z) * (1+X) ...
    # Simplificação padrão Schwarzschild:
    kappa_ff = 3.68e22 * (1 + X) * (Z + 0.001) * rho * (T**-3.5)
    
    # 3. H- Opacity (Importante para temperaturas baixas < ~6000K)
    # Aproximação empírica simples: kappa_h ~ 2.5e-31 * (Z/0.02) * rho^0.5 * T^9
    # Esta forma varia muito na literatura, usaremos uma aproximação de 'low temperature'
    
    if T < 10000:
        kappa_h = 2.5e-31 * (Z/0.02) * (rho**0.5) * (T**9.0)
    else:
        kappa_h = 0.0
        
    # Combinação
    # Para altas temperaturas, domina ES ou FF. Para baixas, H-.
    # A soma direta é uma aproximação razoável para a média de Rosseland em regimes distintos
    # Mas a média harmônica inversa é melhor para transições. 
    # Aqui usaremos soma ponderada simples para garantir estabilidade numérica.
    
    kappa_total = kappa_es + kappa_ff + kappa_h
    
    # Limite mínimo físico
    if kappa_total < kappa_es:
        kappa_total = kappa_es
        
    return kappa_total
