# H06 — Fase 3: curvatura de Weyl rotativa e focalização
Revisão documental 0.5.0, 2026-12-05. Benchmark clássico, não mecanismo de conversão quântica demonstrado.

## Questão
Investigar se modulação coerente da curvatura tidal pode modificar a expansão de uma congruência sem alteração média do tensor material local. Preservar separadamente a conjectura H06 de conversão controlada de vácuo e pares.

## Geometria e derivação
Em unidades geométricas, métrica de Brinkmann ds²=-2 du dv+dx²+dy²-Xᵀ K_perp(u) X du². Para K_perp simétrica e de traço nulo, Ricci=0, mas Riemann geralmente não nulo. É solução de onda plana de vácuo com Λ=0; não é bolha localizada, assintoticamente plana em direções transversais, nem solução com objeto e fonte quântica. Ao longo da geodésica central X=0, escolher du/dτ=1 nas unidades adotadas (ou absorver esse fator em k e Ω). No referencial paralelo, desvio geodésico transversal X''=-K_perp X; a terceira direção é livre. K_perp=k² R(Ωτ) diag(1,-1) Rᵀ(Ωτ), com R rotação plana; k e Ω em s^-1 se τ em segundos. O perfil tem média nula sobre período π/|Ω| quando Ω≠0, mas cisalhamento instantâneo não nulo. Para X=R Y, Y''+2Ω J Y'+(k² diag(1,-1)-Ω² I)Y=0, J=[[0,-1],[1,0]]. Determinante característico (λ²+Ω²)²-k⁴=0; λ²=-Ω²±k². Para Ω>k>0 modos transversais limitados; Ω=k marginal (modo zero e possível crescimento secular); 0≤Ω<k modo crescente. Não há confinamento longitudinal genérico. Não é descoberta inédita: relacionado à literatura de ondas circulares e aprisionamento de geodésicas.

## Congruência, volume e Raychaudhuri
Matriz de Jacobi A(s), s=kτ, q=Ω/k; A''=-K(s)A, K adimensional de traço zero; A(0)=I3, A'(0)=0. L=A'A^-1 enquanto invertível. θ=tr L, σ=L-θI/3 para congruência sem vorticidade (L simétrica antes da cáustica). θ'=-tr(L²)-tr K=-θ²/3-tr(σ²)≤0. Volume relativo pré-cáustica det A. Expansão inicial nula não significa expansão futura nula: det A=1-s⁴/6+O(s⁶) para q fixo, verificável por série de Taylor (tr K²=2 e tr K''=0). A cáustica é falha do mapa da congruência, não singularidade de curvatura nem previsão de colapso de corpo material. O volume relativo em coordenadas físicas deve ser interpretado no limite infinitesimal da tetrada central. Depois da cáustica, não usar θ da mesma congruência como campo suave. O benchmark de Raychaudhuri não supõe expansão cosmológica: Λ=0 e θ inicialmente zero. Não extrapolar para sistemas com vorticidade, aceleração, outras fontes, condições iniciais ou geometria. Estabilidade orbital individual não equivale a preservar uma bolha.

## Resultados reproduzíveis
Arquivo h06_weyl.py, Python com NumPy 2.3.5 e SciPy 1.17.0; integração solve_ivp e solução independente em referencial rotativo via expm. Executados localmente em 2026-12-05: python -m unittest -v h06_weyl (6 testes OK) e python h06_weyl.py.
| q | maior Re(λ/k) | det A(s=1) | primeira cáustica s |
|---:|---:|---:|---:|
|0.5|0.86602540|0.83917875|1.60551370|
|1.0|0.00000000|0.85439969|1.73857347|
|1.5|0.00000000|0.87637396|2.21509064|
|2.0|0.00000000|0.90111669|3.08616855|
|3.0|0.00000000|0.94474789|4.71438626|
Testes: simetria/traço/autovalores do tidal; polinômio característico; comparação analítica-numérica; Raychaudhuri e vorticidade; série de volume; convergência de cáustica q=1.5. Saída 6 testes em 0.189 s, OK. Valores adimensionais, não metas de engenharia. Eventos por troca de sinal: raízes tangenciais podem escapar; não prova universal de detecção. Parâmetros matemáticos sem fonte quântica ou escala física atribuída.

## Conexão com H06 e questão em aberto
A curvatura de Weyl pode focalizar geodésicas via cisalhamento mesmo quando Ricci local é zero. Isso não equivale a energia zero global, supressão de Λ, produção de pares, propulsão ou transferência de energia do vácuo. Uma onda plana ideal possui fronteiras não realistas; não pode ser tratada como fonte localizada criada pelo dispositivo.
Khusnutdinov (13/05/2026) encontra tensor renormalizado nulo para campos escalares e vetoriais sem massa na escolha considerada em onda plana, e discute divergências interpretativas com Bogolyubov para modos colineares sem massa. Para partículas massivas, simetria nula restringe produção no modelo citado. Resultado condicional, não teorema sobre todos os fundos não homogêneos, estados ou interações. Investigar separadamente observáveis de detectores, fluxo assintótico e tensor renormalizado; não equiparar contagem de partículas e energia negativa. A produção de pares e a modulação gravitacional podem ser modeladas como questões de acoplamento, não assumidas como um ciclo autossustentado.

## Próximas etapas
1. Introduzir pulsos finitos e comparar memória de deslocamento e velocidade, distinguindo efeito tidal e movimento do centro de massa.
2. Investigar congruência tridimensional com condições iniciais alternativas, cisalhamento e vorticidade; quantificar tensão tidal e evitar confundir estabilidade linear com integridade material.
3. Formular acoplamento de resposta linear entre correlações do tensor renormalizado e curvatura, especificar estado e funções-teste, testar conservação e limites observacionais; comparar fundo de Minkowski, onda plana e geometrias menos simétricas. A existência de acoplamento utilizável fica em aberto.
4. Só depois buscar solução localizada autoconsistente das restrições e evolução de Einstein; incluir objeto, energia total e condição de fronteira, investigar possibilidade de transporte sem supor propulsão sem reação.
Nenhuma hipótese não demonstrada é descartada por falta de prova; restrições registradas com premissas e alternativas.

## Referências verificadas em 2026-12-05
- Zhang, Elbistan, Horváthy, Particle motion in circularly polarized vacuum pp waves (arXiv 2021): https://arxiv.org/abs/2108.00838
- Chakraborty e Kar, Geodesic congruences in exact plane wave spacetimes and the memory effect (arXiv 2019, rev. 2020): https://arxiv.org/abs/1901.11236
- Zhao, Zhang, Horváthy, Conformally related vacuum gravitational waves and their symmetries (JHEP, 18/07/2024): https://doi.org/10.1007/JHEP07(2024)164
- Khusnutdinov, Quest for particles production in the plane gravitational wave spacetime (EPJP, 13/05/2026): https://doi.org/10.1140/epjp/s13360-026-07725-2
- Zhang et al., Velocity Memory Effect for Polarized Gravitational Waves (2018): https://arxiv.org/abs/1802.09061

Limitações: leitura de resumos e seções HTML pertinentes, não reprodução integral da literatura; onda plana ideal, sem objeto material, fonte quântica, expansão cosmológica ou simulação acoplada. Os resultados são reprodução/benchmark, não reivindicação de novidade científica.
