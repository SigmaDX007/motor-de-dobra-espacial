# H06 — Fase 4: pulsos finitos, memória e vorticidade
Data: 2026-12-05. Versão documental 0.6.0. Benchmark clássico de resposta geométrica, sem mecanismo quântico de geração demonstrado.

## Modelo
Tempo adimensional s=τ/T, T>0 duração do pulso; matriz tidal física em s^-2 igual a K(s)/T². Na tetrada central de uma onda plana de Brinkmann, use K(s)=ε B'(s), com B(s)=sin²(πs)[cos(4πs)D+sin(4πs)S] em 0<s<1 e zero fora, D=diag(1,-1), S=[[0,1],[1,0]]. K simétrica, de traço nulo, contínua nas fronteiras. Onda plana de vácuo com Λ=0, não localizada transversalmente; terceira direção livre. ∫K=0, ∫B=0, B²=sin⁴(πs)I. Não atribuir escala de engenharia ou fonte quântica ao parâmetro ε.
A''=-KA, A(0)=I, A'(0)=ωJ, J=[[0,-1],[1,0]]. ω é vorticidade inicial adimensional da congruência no plano transversal, não rotação imposta ao espaço-tempo. Volume relativo em 3D coincide com det A nesta configuração longitudinal livre. Em s>1, A(s)=A(1)+(s-1)A'(1). Memória de velocidade é A'(1)-A'(0); deslocamento residual comparado à trajetória livre depende do instante de referência. A'(1) não é curvatura residual.

## Resultado analítico: memória de segunda ordem
Para ω=0, expanda A=I+ε A1+ε² A2+...; A1'=-B, A1(1)=A1'(1)=0. Integração por partes de A2''=-B'A1 dá A2'(1)=-∫ B²=-3I/8. Logo A'(1)=-(3/8)ε² I+O(ε³) e tr A'(1)/ε²→-3/4. Mais geralmente, para primitiva simétrica B que se anula nas extremidades, a contribuição de segunda ordem é negativa semidefinida, mesmo se B não comutar consigo mesma em tempos distintos. Não implica contração permanente, supressão de Λ ou propulsão. Uma congruência inicialmente paralela pode continuar convergindo em região plana posterior, eventualmente atingindo cáustica.
Para ensemble toy de pulsos com amplitude aleatória pequena de média zero, o termo de segunda ordem da média da velocidade final é -(3/8)E[ε²]I. Essa é uma previsão condicional do modelo prescrito, não cálculo do núcleo quântico nem da métrica média. A não linearidade do observável geodésico já basta para uma média não trivial; não confundir com curvatura média diferente de zero.

## Vorticidade inicial
W=AᵀA'-A'ᵀA=2ωJ é conservado, pois K é simétrica. Enquanto A é invertível, L=A'A^-1; L-Lᵀ=A^-ᵀ W A^-1. Assim, condições iniciais com vorticidade alteram a dinâmica de focalização. Raychaudhuri contém contribuição positiva da vorticidade. No trecho plano, raízes positivas de det(A_f+t V_f)=det A_f+t tr(adj(A_f)V_f)+t²det V_f identificam cáusticas posteriores. Ausência de raízes reais positivas no modelo não garante ausência de cáustica durante o pulso ou estabilidade material. A amostragem de 501 instantes durante o pulso não é prova de positividade contínua. O controle livre ω≠0 já se expande: det(I+sωJ)=1+s²ω², portanto comparar sempre com essa referência.

## Testes executados
Python/NumPy 2.3.5/SciPy 1.17.0. Código h06_pulsos.py, execução local em 2026-12-05: python -m unittest -v h06_pulsos (6 testes, 0.200s, OK); python h06_pulsos.py.
| ε | det A(1) | tr V/ε² | tempo após o pulso até primeira raiz positiva |
|---:|---:|---:|---:|
|0.01|0.999962500|-0.749998845|26641.473235|
|0.05|0.999062728|-0.749971121|1061.278988|
|0.10|0.996253640|-0.749884472|263.754461|
|0.20|0.985058205|-0.749537683|64.991711|
Para ε=0.20:
| ω | det A mínimo amostrado durante pulso | raiz positiva no trecho plano |
|---:|---:|---:|
|0|0.985058205|64.991711|
|0.005|0.985083046|nenhuma detectada|
|0.020|0.985455663|nenhuma detectada|
|0.100|0.994994651|nenhuma detectada|
Testes: derivada do perfil e simetria/traço, integrais por quadratura, controle livre, coeficiente de segunda ordem, conservação do Wronskiano, convergência e raiz do determinante. Raízes calculadas numericamente; tolerância de parte imaginária 1e-9. Não extrapolar a outros pulsos ou condições iniciais.

## Ligação à hipótese original
A H06 continua aberta quanto à conversão controlada de setor dinâmico do vácuo em pares e recombinação, e à possibilidade de controlar a geometria ao redor de um objeto. O resultado acima fornece um observável matemático para separar um ciclo de fonte de um ciclo de resposta. Não se trata de energia extraída do vácuo nem de demonstração de memória quântica.
Próxima etapa: definir observável de desvio geodésico suavizado em uma tetrada, escrever resposta causal de curvatura a flutuações do tensor energia-momento a partir da Einstein-Langevin, distinguir contribuição média de variância e comparar com modelo clássico de ruído. O núcleo deve ser positivo após suavização, respeitar identidades de conservação, incluir dissipação/resposta e estado quântico especificado. Examinar também tensões tidais e movimento relativo, não apenas volume. Uma solução localizada com objeto e fonte autoconsistente permanece em aberto.

## Referências consultadas em 2026-12-05 (resumos/páginas editoriais)
- Zhang et al., The memory effect for plane gravitational waves (2017): https://www.sciencedirect.com/science/article/pii/S0370269317306068
- Displacement versus velocity memory effects from a gravitational plane wave (2024): https://doi.org/10.1088/1475-7516/2024/08/004
- Gravitational wave memory and its effects on particles and fields (2025): https://doi.org/10.1103/PhysRevD.111.024034
- Memory and supertranslations on plane wave spacetimes: an on-shell perspective (2026): https://doi.org/10.1007/JHEP02(2026)230
- Hu e Verdaguer, Stochastic Gravity: Theory and Applications (2008): https://doi.org/10.12942/lrr-2008-3
- Hu, Roura e Verdaguer, Induced quantum metric fluctuations and the validity of semiclassical gravity (2004): https://doi.org/10.1103/PhysRevD.70.044002

Limitações: não foi reproduzida integralmente a literatura, não foi calculada uma fonte quântica física e não se reivindica novidade científica. O benchmark não é solução de dobra, não descreve corpo rígido, não inclui expansão cosmológica nem demonstra produção de pares. Hipóteses não demonstradas são mantidas em aberto com seus respectivos requisitos.
