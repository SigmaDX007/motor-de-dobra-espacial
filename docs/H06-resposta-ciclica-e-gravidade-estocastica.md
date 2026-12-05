# H06 — Extensão: resposta gravitacional cíclica e flutuações
Data: 2026-12-05. Revisão 0.2 da hipótese H06; versão documental 0.4.0.

## Princípio epistemológico
Não demonstrado não é sinônimo de falso. Classificar afirmações como estabelecidas, condicionais, conjecturais ou em aberto. Registrar a hipótese exata, o domínio de validade e as premissas de cada restrição. Resultados negativos em um modelo eliminam aquele mecanismo sob aquelas premissas, não necessariamente suas extensões. Modelos candidatos devem gerar previsões discriminantes e permanecer sujeitos a evidência contrária. Preservar perguntas em aberto, inclusive as que ainda não possuem teste conhecido.

## H06.1 — Separar quatro noções de vácuo
(a) Estado fundamental de um Hamiltoniano fixo; (b) estado não estacionário ou excitado dos campos; (c) setor dinâmico hipotético responsável por energia escura; (d) estado metastável de um potencial efetivo. Não identificar automaticamente os quatro. Para um ciclo unitário U em sistema fechado cujo Hamiltoniano retorna a H, estado fundamental |0> com H|0>=E0|0>, Delta E=<0|U†HU|0>-E0>=0 por princípio variacional. Isso restringe extração líquida no modelo, não a redistribuição local nem estados não estacionários ou interações adicionais. Pares reais têm energia positiva e sua aniquilação não restaura necessariamente o estado quântico inicial; radiação e correlações devem ser incluídas. Estados metastáveis são estudados na literatura de decaimento do vácuo, mas não há demonstração de uma transição local reversível controlável. Não propor indução física de decaimento.

## H06.2 — Acoplamento covariante
Em unidades naturais, considere ação efetiva genérica S=int sqrt(-g)[R/(16πG) - (∇φ)^2/2 - V(φ) + L_m(g,χ;φ)] d^4x, onde φ é setor dinâmico desconhecido e χ representa demais campos. Não especificar parâmetros ou identificar φ com energia escura observada. A equação escalar é Box φ - V'(φ) = -∂L_m/∂φ quando L_m não depende de derivadas de φ. Na solução, ∇_μ T_φ^{μν}=-(∂L_m/∂φ)∇^νφ, compensado pelo setor restante. Este formalismo permite investigar a troca de energia sem violar a identidade de Bianchi; não estabelece interação com pares reais.
Para setor de vácuo puro T_v^{μν}=-Vg^{μν}, ∇_μT_v^{μν}=-∇^νV. A literatura sobre vácuo interagente trata prescrições covariantes desse tipo. Um campo escalar canônico, incluindo seu gradiente, satisfaz T_φ(k,k)=(k·∇φ)^2>=0, independente do sinal de V. Uma redução de V, portanto, não equivale a uma violação da NEC. Modelos não canônicos, estados quânticos e setores desconhecidos ficam em aberto, sujeitos a estabilidade e validade.

## H06.3 — Gravidade estocástica
Defina t_ab=T_ab-<T_ab> e N_abcd(x,x')=1/2 <{t_ab(x),t_cd(x')}>. Em resposta linear ao redor de uma solução semiclassica, equação de Einstein-Langevin esquemática L[h]=κ ξ, com <ξ>=0 e <ξξ>=N; L inclui resposta causal renormalizada e termos gravitacionais apropriados. Correlações induzidas da métrica: <h h>_ind=κ² G_ret N G_ret^T, omitindo integrais e índices. Variância não implica mudança da média linear; retroação não linear, observáveis relacionais, ruído e dissipação devem ser estudados conjuntamente. Núcleo deve ser tratado como distribuição e suavizado com funções-teste; não interpretar resultados pontuais como energia extraível. Pergunta aberta: existe estado admissível que produza correlações direcionais e curvatura média controlável com custo total consistente? Não demonstrado.

## H06.4 — Benchmark geométrico de ciclos (resultado matemático)
A equação de desvio geodésico numa direção própria de uma tetrada paralelamente transportada é X''(τ)=-K(τ)X(τ), definindo K=R_{hat i hat 0 hat i hat 0} em convenção de curvatura correspondente; tempo próprio, K em s^-2 quando escalado pela velocidade da luz. Hipótese matemática: alternar K=+k² (focalização) e K=-k² (desfocalização), intervalos iguais Δτ. Curvatura prescrita, não solução de Einstein nem mecanismo material. Defina x=kΔτ, k>0 e estado (X,X'/k). As matrizes fundamentais são F=[[cos x,sin x],[-sin x,cos x]] e D=[[cosh x,sinh x],[sinh x,cosh x]]. M=D F; det M=1 e tr M=2 cos x cosh x. Média de K em um ciclo é zero, mas M geralmente não é a identidade. Para |tr M|<2 os autovalores são unimodulares complexos e o movimento é limitado nos ciclos; para |tr M|>2 existe modo exponencial crescente e decrescente; igualdade é marginal e requer inspeção de Jordan. Para x pequeno, tr M=2-x^4/3+O(x^8); fase por ciclo μ≈x²/√3, frequência efetiva μ/(2Δτ)≈k²Δτ/(2√3). Isso é estabilidade oscilatória em modelo unidimensional, não contração permanente, supressão de Hubble, propulsão ou amplificação de energia. É um exemplo de resposta geométrica dependente da história temporal, mesmo com média de K nula.

### Cálculo reproduzível
Python padrão, executado localmente em 2026-12-05:
```python
import math
for x in [.1,.25,.5,1,1.5,2,2.5]:
    t=2*math.cos(x)*math.cosh(x)
    if abs(t)<=2:
        regime='bounded'; omega=math.acos(t/2)/(2*x)
    else:
        regime='unstable'; omega=math.acosh(abs(t)/2)/(2*x)
    print(f'{x:.2f} {t:.12f} {regime} {omega:.9f}')
for x in [.1,.5,1,2]:
    c,s,ch,sh=math.cos(x),math.sin(x),math.cosh(x),math.sinh(x)
    a,b,d,e=ch*c-sh*s,ch*s+sh*c,sh*c-ch*s,sh*s+ch*c
    assert abs(a*e-b*d-1)<1e-12
    assert abs(a+e-2*c*ch)<1e-12
print('4 determinant and 4 trace checks passed')
```
Saída:
```
0.10 1.999966666675 bounded 0.028867550
0.25 1.998697928777 bounded 0.072172364
0.50 1.979169766800 bounded 0.144452387
1.00 1.667460050262 bounded 0.292483756
1.50 0.332805746717 bounded 0.467871926
2.00 -3.131251670631 unstable 0.254736822
2.50 -9.825689130636 unstable 0.454895521
4 determinant and 4 trace checks passed
```
A última coluna é μ/(2x) para regime limitado, ou expoente por unidade de tempo em unidades de k para instabilidade. Os pontos amostrados evitam fronteiras marginais. Cálculo de matriz, não simulação de QED ou GR acoplada.

## H06.5 — Geometria espacial e critérios
Distinguir expansão θ=∇_μu^μ de uma congruência de curvatura tidal R_{i0j0}, de cisalhamento, de aceleração própria do objeto e de expansão cosmológica. Raychaudhuri contém termos quadráticos e não permite substituir a história pela média da fonte sem justificativa. Usar desvio geodésico e observáveis invariantes, não apenas coordenadas. O tensor anisotrópico em tetrada possui ε, pressões p_i e fluxos; para diagonal sem fluxos NEC equivale a ε+p_i≥0 para cada i. A combinação ε+sum p_i entra na focalização temporal local, mas não determina a parte de Weyl nem a geometria completa. Um modelo completo precisa resolver restrições e evolução de Einstein, conservação, condições de fronteira, energia e momento total, estabilidade, efeitos tidais e causalidade. Ciclos prescritos não constituem fonte física; controle de expansão não implica deslocamento do centro de massa isolado.

## Questões em aberto / próximos testes
- H06-A: interação entre setor escuro dinâmico e excitações reais: aberto; exigir ação covariante e limites observacionais, sem identificação arbitrária de Λ com reservatório.
- H06-B: modulação quântica de tensor renormalizado e suas correlações: aberto; calcular funções de dois pontos suavizadas, resposta causal e custo energético total, comparar QEI apenas no domínio aplicável.
- H06-C: resposta média não linear da curvatura a ciclos com média nula: demonstrada resposta não trivial no benchmark prescrito; fonte autoconsistente e efeito macroscópico permanecem abertos. Generalizar desvio geodésico para três dimensões e analisar observáveis invariantes.
- H06-D: compatibilidade com métrica de dobra: aberto em classes não estudadas; modelo clássico simples de conversão em pares não fornece NEC negativa. Comparar tensor requerido com soluções de matéria independentes.
- H06-E: reversibilidade e controle: aberto; incluir entropia, radiação, energia externa e conservação; não assumir ciclo fechado só porque número de partículas retorna ao valor inicial.
- H06-F: transições de vácuo: literatura teórica existe; nenhum mecanismo seguro, localizado e reversível demonstrado. Apenas estudo conceitual, não indução física.

## Referências (páginas editoriais e resumos consultados em 2026-12-05)
- Wands, De-Santiago, Wang (2012), Inhomogeneous vacuum energy: https://doi.org/10.1088/0264-9381/29/14/145017
- Hu, Verdaguer (2008), Stochastic Gravity: Theory and Applications: https://doi.org/10.12942/lrr-2008-3
- Hu, Roura, Verdaguer (2004), Induced quantum metric fluctuations and the validity of semiclassical gravity: https://arxiv.org/abs/gr-qc/0402029
- Fewster (2012), Lectures on quantum energy inequalities: https://arxiv.org/abs/1208.5399
- Fewster, Kontou (2019), Quantum strong energy inequalities: https://doi.org/10.1103/PhysRevD.99.045001
- Coleman, De Luccia (1980), Gravitational effects on and of vacuum decay: https://doi.org/10.1103/PhysRevD.21.3305
- Ford, Roman (2007), Energy density-flux correlations in an unusual quantum state and in the vacuum: https://doi.org/10.1103/PhysRevD.76.064012
- Hu et al., Semiclassical equations for weakly inhomogeneous cosmologies (1994): https://doi.org/10.1103/PhysRevD.49.1861 (consultar autoria na fonte).
- Revisão sobre retroação semiclassica (2025): https://doi.org/10.1007/s10714-025-03352-x

Limitações: literatura consultada via resumos e páginas editoriais, sem auditoria integral. Benchmark escalar com K prescrito, sem tensor material calculado. Nenhuma prova de viabilidade de dispositivo, transferência de energia escura ou geometria de dobra.
