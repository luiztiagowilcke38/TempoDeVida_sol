# integracao_espacial.py
# Módulo 14: Integrador Espacial (Shooting Method)
# Autor: Luiz Tiago Wilcke
# Descrição: Resolve as equações diferenciais de estrutura estelar do centro até a superfície.

import math
import numpy as np
from scipy.optimize import minimize, brentq

# Importa derivadas
from pressao import diferencial_pressao
from massa import diferencial_massa
from luminosidade import diferencial_luminosidade
from temperatura import diferencial_temperatura

# Importa física
from eos import calcular_densidade, calcular_pressao
from opacidade import calcular_opacidade
from energia import calcular_epsilon_total
from constantes import M_sol, R_sol, L_sol, G, a, c, sigma_sb

def derivadas(r, vars, X, Y, Z):
    """
    Retorna as derivadas [dP/dr, dM/dr, dL/dr, dT/dr].
    vars = [P, M_r, L_r, T]
    """
    P, M_r, L_r, T = vars
    
    # Proteção para valores físicos inválidos durante iteração
    if P <= 0 or T <= 0: return [0, 0, 0, 0]
    
    rho = calcular_densidade(P, T, X, Y, Z)
    kappa = calcular_opacidade(rho, T, X, Y, Z)
    epsilon = calcular_epsilon_total(rho, T, X, Z)
    
    dP = diferencial_pressao(r, rho, M_r)
    dM = diferencial_massa(r, rho)
    dL = diferencial_luminosidade(r, rho, epsilon)
    dT = diferencial_temperatura(r, P, T, M_r, L_r, rho, kappa)
    
    return [dP, dM, dL, dT]

def runge_kutta_step(r, vars, dr, X, Y, Z):
    """
    Passo de integração RK4.
    """
    k1 = derivadas(r, vars, X, Y, Z)
    
    vars_k2 = [v + k * dr/2.0 for v, k in zip(vars, k1)]
    k2 = derivadas(r + dr/2.0, vars_k2, X, Y, Z)
    
    vars_k3 = [v + k * dr/2.0 for v, k in zip(vars, k2)]
    k3 = derivadas(r + dr/2.0, vars_k3, X, Y, Z)
    
    vars_k4 = [v + k * dr for v, k in zip(vars, k3)]
    k4 = derivadas(r + dr, vars_k4, X, Y, Z)
    
    new_vars = [v + (k1_i + 2*k2_i + 2*k3_i + k4_i) * dr / 6.0 
                for v, k1_i, k2_i, k3_i, k4_i in zip(vars, k1, k2, k3, k4)]
    
    return new_vars

def integrar_estrela(Pc, Tc, X_grid, Y_grid, Z_grid, R_max, dr_init):
    """
    Integra do centro (r=0) até a superfície.
    Como r=0 é singular, começamos de r_small com aproximações de série.
    
    X_grid, Y_grid, Z_grid: Arrays de composição mapeados por massa (simulação evolutiva)
    Para simplificar aqui (shooting inicial), usamos X,Y,Z constantes centrais.
    """
    # Condições de contorno centrais aproximadas em r = r0 (pequeno)
    r0 = R_max * 1e-4
    rhoc = calcular_densidade(Pc, Tc, X_grid[0], Y_grid[0], Z_grid[0])
    epsilon_c = calcular_epsilon_total(rhoc, Tc, X_grid[0], Z_grid[0])
    
    # Séries de Taylor para r pequeno
    P0 = Pc - (2.0/3.0) * math.pi * G * rhoc**2 * r0**2
    T0 = Tc # Aproximação (idealmente T diminui levemente, mas dT/dr ~ 0 no centro)
    M0 = (4.0/3.0) * math.pi * rhoc * r0**3
    L0 = (4.0/3.0) * math.pi * rhoc * epsilon_c * r0**3
    
    vars = [P0, M0, L0, T0]
    r = r0
    
    history_r = [r]
    history_vars = [vars]
    
    dr = dr_init
    
    while r < R_max and vars[0] > 1e-4 and vars[1] < 2.0 * M_sol: # Limites de segurança
        
        # Ajuste de passo adaptativo simples
        # Se as variáveis mudam muito, diminui dr.
        
        # Pega composição local (simplificado: assume homogêneo para Zero Age, 
        # mas na evolução precisaremos interpolar na massa)
        # Por enquanto, assumimos homogêneo:
        X, Y, Z = X_grid[0], Y_grid[0], Z_grid[0]
        
        vars = runge_kutta_step(r, vars, dr, X, Y, Z)
        r += dr
        
        history_r.append(r)
        history_vars.append(vars)
        
        if vars[0] < P0 * 1e-8: # Pressão caiu muito, estamos na superfície
            break
            
    return history_r, history_vars

def resolver_modelo(M_target, X, Y, Z):
    """
    Usa um método de shooting para encontrar Pc e Tc que resultam em M_surface = M_target
    e condição de contorno de superfície P -> 0, T -> Teff.
    
    Simplificação para o projeto:
    Ajustamos apenas para obter M_total correto e deixamos R e L serem resultados.
    Isso é um "ponto único" de disparo, não um ajuste completo Henyey.
    """
    
    def residuo(params):
        logPc, logTc = params
        Pc = 10**logPc
        Tc = 10**logTc
        
        # Grid homogêneo
        Xg = [X]
        Yg = [Y]
        Zg = [Z]
        
        # Integra
        rs, vs = integrar_estrela(Pc, Tc, Xg, Yg, Zg, R_max=5.0*R_sol, dr_init=R_sol/1000.0)
        
        M_final = vs[-1][1]
        L_final = vs[-1][2]
        
        # Erro na massa
        err = (M_final - M_target)**2
        return err

    # Chute inicial (Valores Solares)
    x0 = [np.log10(2.4e17), np.log10(1.5e7)] 
    
    # Otimização (pode ser lento, limitamos iterações se necessário)
    res = minimize(residuo, x0, method='Nelder-Mead', tol=1e-2, options={'maxiter': 50})
    
    best_Pc = 10**res.x[0]
    best_Tc = 10**res.x[1]
    
    # Roda modelo final
    rs, vs = integrar_estrela(best_Pc, best_Tc, [X], [Y], [Z], R_max=5.0*R_sol, dr_init=R_sol/2000.0)
    return rs, vs
