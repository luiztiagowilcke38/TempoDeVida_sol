# transporte.py
# Módulo 8: Transporte de Energia
# Autor: Luiz Tiago Wilcke
# Descrição: Determina o modo de transporte de energia (Radiação vs Convecção) usando o critério de Schwarzschild.

def gradiente_adiabatico():
    """
    Retorna o gradiente adiabático (nabla_ad) para um gás ideal monoatômico.
    nabla_ad = (d ln T / d ln P)_ad
    Para gás ideal, gamma = 5/3, entao nabla_ad = (gamma - 1)/gamma = 0.4
    Com radiação, isso diminui, mas 0.4 é o limite superior.
    """
    return 0.4

def criterio_schwarzschild(nabla_rad, nabla_ad):
    """
    Verifica se a região é instável à convecção.
    
    Args:
        nabla_rad (float): Gradiente radiativo calculado.
        nabla_ad (float): Gradiente adiabático do material.
        
    Returns:
        estavel (bool): True se estável (transporte radiativo), False se instável (convecção).
        nabla_eff (float): O gradiente efetivo a ser usado na equação de transporte.
    """
    if nabla_rad < nabla_ad:
        # Estável - Transporte Radiativo domina
        return True, nabla_rad
    else:
        # Instável - Convecção ocorre
        # Em regiões convectivas eficientes (como no Sol), nabla_eff ~ nabla_ad
        return False, nabla_ad
