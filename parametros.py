# parametros.py
# Módulo 2: Parâmetros Iniciais e de Configuração
# Autor: Luiz Tiago Wilcke
# Descrição: Define os parâmetros iniciais da estrela e configurações da simulação.

from constantes import M_sol

class ParametrosEstrela:
    def __init__(self, massa=1.0 * M_sol, X=0.70, Y=0.28, Z=0.02):
        """
        Inicializa os parâmetros da estrela.
        
        Args:
            massa (float): Massa inicial em gramas.
            X (float): Fração de massa de Hidrogênio.
            Y (float): Fração de massa de Hélio.
            Z (float): Fração de massa de Metais.
        """
        self.massa_inicial = massa
        self.X_inicial = X
        self.Y_inicial = Y
        self.Z_inicial = Z
        
        # Validação básica
        soma = X + Y + Z
        if abs(soma - 1.0) > 1e-4:
            print(f"AVISO: A soma das frações de massa não é 1.0 (soma={soma})")

class ConfiguracaoSimulacao:
    def __init__(self):
        """
        Define configurações numéricas para a simulação.
        """
        self.max_passos = 10000        # Número máximo de passos temporais
        self.precisao = 1e-5           # Tolerância para o integrador
        self.camadas = 1000            # Número de camadas espaciais (shells)
        self.dt_inicial = 1.0e6        # Passo de tempo inicial em anos
        self.modelo_nome = "Modelo_Padrao_Sol"

# Instância padrão para uma estrela tipo Sol
params_sol = ParametrosEstrela(massa=M_sol, X=0.70, Y=0.28, Z=0.02)
config_padrao = ConfiguracaoSimulacao()
