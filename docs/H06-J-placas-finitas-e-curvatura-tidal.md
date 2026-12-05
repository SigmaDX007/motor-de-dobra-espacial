# H06-J — Fase 2: placas finitas e curvatura tidal
Data: 2026-12-05. Versão documental proposta 0.12.0.

## Objetivo
Generalizar o benchmark planar anterior para uma fonte compacta e distinguir curvatura anisotrópica, expansão de congruência e assimetria frente–trás. Preservar em aberto o possível acoplamento quântico entre formação/aniquilação de pares e geometria.

## Equações e conservação
No limite estático da gravidade linearizada, x^0=ct, assinatura (-,+,+,+), h00=-2Phi/c², a equação de Poisson é ∇²Phi=4πG(T00+Σ_i Tii)/c². Para a fonte isolada e estacionária no fundo plano, ∂_j Tij=0; integrando ∂_k(x^i T^{kj}) e assumindo termo de superfície nulo, segue ∫Tij d³x=0 (teorema de Laue). Portanto, a fonte ativa integrada é E_total/c² a esta ordem; as tensões locais continuam relevantes. O tensor Maxwell para campo normal às placas tem componentes ortonormais diag(u,u,u,-u). A fonte ativa do campo isolado é 2u, mas não se pode omitir tensões das fontes e suportes. Para um campo eletromagnético finito não confinado, incluir sua cauda e verificar condições de contorno.

## Benchmark finito de referência (não uma solução Maxwell)
Considere duas lâminas circulares de raio R em z=±a (densidade superficial de massa sigma≥0) e uma fonte cilíndrica uniforme entre elas, de densidade de massa rho≥0. Interprete rho e sigma como fontes totais idealizadas de energia em unidades de massa, com tensões totais nulas na ordem zero. Isso é uma fonte estática de poeira prescrita, conservada no fundo plano a essa ordem, não um capacitor real, não modela explicitamente suportes, campo elétrico, fringing ou equilíbrio material gravitacional. A aproximação de gravidade fraca exige potencial pequeno em relação a c²; números abaixo são adimensionais e não parâmetros de dispositivo.

Potencial no eixo, com f(s)=sqrt(R²+s²)-|s|:
Phi(z)=-2πG[rho ∫_{-a}^{a} f(z-z')dz'+sigma(f(z-a)+f(z+a))].
A primitiva de f é [s sqrt(R²+s²)+R² asinh(s/R)-s|s|]/2.
No centro, definimos K_ij=∂i∂j Phi (aceleração relativa = -K X); d=sqrt(R²+a²).
Kzz=4πG[rho(1-a/d)-sigma R²/d³].
Kxx=Kyy=2πG[rho a/d+sigma R²/d³].
tr K=4πG rho, de acordo com Poisson. K positivo significa focalização inicial para geodésicas inicialmente paralelas; K negativo alongamento. Os termos de lâmina podem produzir alongamento normal e focalização tangencial mesmo sem energia negativa. Não confundir alongamento em um eixo com expansão volumétrica, e não inferir transporte do objeto. As simetrias x→−x e z→−z implicam igualdade de observáveis escalares em pontos refletidos da configuração estática. Um boost uniforme não cria uma nova curvatura intrínseca. Para comparar observadores, usar tetradas e mesmo evento ou eventos definidos relacionalmente.

## Resultados computacionais
Código h06_placas_finitas.py, Python padrão, executado em 2026-12-05. G=1, R=1, a=0.2, rho=1. K normalizado por 4π:
| sigma | Kxx=Kyy | Kzz |
|---:|---:|---:|
|0|0.09805807|0.80388386|
|0.25|0.21591632|0.56816736|
|0.5|0.33377458|0.33245085|
|1|0.56949108|-0.13898217|
|2|1.04092410|-1.08184820|
As somas dos três autovalores permanecem iguais a 1 dentro do arredondamento. Massa total M=2πR²(a rho+sigma) no modelo. O potencial exterior não é exatamente Minkowski; tende ao monopolo -GM/r no limite distante.
Teste: python -m unittest -v h06_placas_finitas. Resultado real: Ran 6 tests in 0.000s; OK. Testes: traço, derivada segunda por diferenças finitas do potencial exato no eixo, reflexão, placas isoladas, cilindro isolado, limite monopolar. Hash blob do código local testado e conferido no GitHub: d637871634f19e0b9509f6d2252752061f4bdc9e.

## Próximas perguntas em aberto
1. Resolver o problema eletrostático de fronteira das placas finitas (campo externo, tensões de Maxwell e fontes mecânicas), calcular T total conservado e integrar a resposta gravitacional, em vez de prescrever densidade total sem tensões.
2. Separar correções de polarização quântica renormalizada, efeitos de fronteira e dinâmica de partículas de correções clássicas; comparar estados e observáveis sem dupla contagem.
3. Investigar uma distribuição dinâmica assimétrica e conservação do momento, sem interpretar aceleração de coordenadas como propulsão. A conversão hipotética de energia escura e formação de bolha de Alcubierre permanecem em aberto.
4. Testar condições de energia, causalidade e estabilidade da solução completa. Não otimizar criação, contenção ou utilização de antimatéria; foco em fontes efetivas e geometria.

## Fontes
- Ng, Choo e Lim, Model for an electrostatic capacitor in Einstein-Maxwell theory (2023), https://arxiv.org/abs/2302.03192
- Crowell, Stress-energy tensor of the electromagnetic field, discussão das tensões mecânicas em capacitor: https://phys.libretexts.org/Bookshelves/Relativity/Special_Relativity_%28Crowell%29/10%3A_Electromagnetism/10.06%3A__Stress-energy_tensor_of_the_electromagnetic_field
Consultadas via resultados indexados nesta etapa, não auditoria integral.

Limites: resultado matemático clássico de densidade total prescrita, sem equações de Maxwell de borda, tensões locais dos suportes, QED, aceleração real ou solução autoconsistente não linear. Nenhuma demonstração de motor de dobra. A hipótese original não é descartada por ausência de comprovação.
