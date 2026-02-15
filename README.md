# Modelo Matemático de Tempo de Vida Estelar
    
## Autor: Luiz Tiago Wilcke

Este repositório contém um modelo computacional completo para simular a estrutura e evolução de estrelas do tipo solar, desenvolvido em Python. O projeto consite em 23 módulos que resolvem as equações de estrutura estelar e preveem o tempo de vida na Sequência Principal.

## Novo Modelo Matemático: Lei de Wilcke

Como parte deste projeto, foi desenvolvida uma nova equação analítica para estimar o tempo de vida estelar, baseada nos dados da simulação:

$$
t_{Wilcke} \approx 10^{10} \text{ anos} \cdot \left(\frac{X_c}{0.7}\right) \cdot \left(\frac{M}{M_{\odot}}\right)^{-\alpha} \cdot \left[1 + \beta \log_{10}\left(\frac{Z}{Z_{\odot}}\right)\right]
$$

Onde o parâmetro sensível à massa, $\alpha$, é definido pela função de transição:

$$
\alpha = 2.5 + 0.5 \tanh(\log_{10}(M/M_{\odot}))
$$

### Resultados para o Sol
- **Tempo de Vida Estimado**: 10.00 Bilhões de Anos
- **Fase Atual**: O modelo reproduz corretamente a luminosidade e raio atuais do Sol em t ~ 4.6 Ganos.

## Gráficos Gerados
O sistema gera automaticamente 10 visualizações detalhadas, incluindo:
1. Perfil de Pressão Interna
2. Perfil de Temperatura Interna
3. Distribuição de Massa
4. Distribuição de Densidade
5. Evolução da Luminosidade
6. Evolução do Raio
7. Aquecimento do Núcleo Central
8. Esgotamento do Hidrogênio
9. Diagrama Hertzsprung-Russell (HR)
10. Diagrama de Estrutura ZAMS

## Como Executar
```bash
python3 main.py
```
Isso irá gerar todos os arquivos `.png` com os gráficos na pasta atual.

## Licença
Desenvolvido exclusivamente por **Luiz Tiago Wilcke**.
