# constantes.py
# Módulo 1: Constantes Físicas e Astronômicas
# Autor: Luiz Tiago Wilcke
# Descrição: Define todas as constantes físicas necessárias no sistema CGS (Centímetro-Grama-Segundo).

# Constantes Físicas (CGS)
G = 6.67430e-8          # Constante Gravitacional [cm^3 g^-1 s^-2]
c = 2.99792458e10       # Velocidade da luz [cm s^-1]
h = 6.62607015e-27      # Constante de Planck [erg s]
kb = 1.380649e-16       # Constante de Boltzmann [erg K^-1]
sigma_sb = 5.670374e-5  # Constante de Stefan-Boltzmann [erg cm^-2 s^-1 K^-4]
Na = 6.02214076e23      # Número de Avogadro [mol^-1]
mp = 1.6726219e-24      # Massa do próton [g]
me = 9.10938356e-28     # Massa do elétron [g]
a = 4.0 * sigma_sb / c  # Constante de densidade de radiação [erg cm^-3 K^-4]

# Constantes Solares (Valores de Referência)
M_sol = 1.9884e33       # Massa Solar [g]
R_sol = 6.957e10        # Raio Solar [cm]
L_sol = 3.828e33        # Luminosidade Solar [erg s^-1]
T_eff_sol = 5772.0      # Temperatura Efetiva Solar [K]
idade_sol = 4.6e9       # Idade atual aproximada do Sol [anos]

# Conversões de Tempo
ano_seg = 3.15576e7     # Um ano em segundos (Ano Juliano)

# Lista de constantes exportadas para verificação
__all__ = [
    'G', 'c', 'h', 'kb', 'sigma_sb', 'Na', 'mp', 'me', 'a',
    'M_sol', 'R_sol', 'L_sol', 'T_eff_sol', 'idade_sol',
    'ano_seg'
]
