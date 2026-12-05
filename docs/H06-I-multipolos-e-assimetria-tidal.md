# H06-I — Fase 2: multipolos, centro de energia e assimetria tidal
Data: 2026-12-05. Versão documental 0.10.0. Benchmark clássico de campo fraco; sem simulação de produção ou aniquilação de pares.

## Conservação e resposta retardada
Com x⁰=ct e fundo Minkowski, no calibre de Lorenz, □ hbar_{μν}=−16πG T_{μν}/c⁴. Solução retardada sem ondas incidentes: hbar_{μν}(t,x)=(4G/c⁴)∫T_{μν}(t−|x−x'|/c,x')/|x−x'| d³x'. Exige ∂_μ T^{μν}=0 na ordem considerada. Incluir fontes, campo, radiação e objeto; não prescrever somente T00(t,x). O Riemann linearizado é invariante sob transformações de calibre infinitesimais do fundo plano. O tensor tidal em tetrada mede aceleração relativa de geodésicas; não é aceleração própria do objeto.

Para fonte isolada, compacta, com tensor simétrico e fluxos nulos na fronteira do volume total: E=∫T00 d³x, P^i=(1/c)∫T0i d³x, D^i=(1/c²)∫x^i T00 d³x; dot D=P e dot P=0. Centro de energia X_E=c²D/E move-se uniformemente no fundo plano. Não há proibição de redistribuição interna ou multipolos superiores variáveis. Se houver radiação escapando do subsistema, incluir fluxo e recuo. Não extrapolar conservação global para geometrias sem simetrias/condições assintóticas adequadas.

## Benchmark estático com assimetria de octupolo
Unidades adimensionais G=1, quatro posições ao longo de x: z=(-2,-1,1,2). Massas positivas m=(3,3,3,3)+a(1,-2,2,-1), |a|≤1. São fontes de poeira estáticas no fundo plano à ordem zero, conservadas nessa ordem; não uma estrutura física autoestável. Não se assume que os estados sejam ligados por evolução física calculada. No limite newtoniano estático e no eixo exterior r>2, defina Kstretch(x)=−∂²_xΦ=2Σ m_j/|x−z_j|³ (aceleração relativa longitudinal por separação; oposto à convenção de K de focalização dos benchmarks anteriores).
Momentos unidimensionais M_n=Σ m_j z_j^n. M0=12, M1=0, M2=30, M3=−12a. Por colinearidade, tensor quadrupolar completo também permanece fixo. A componente ímpar K_odd(r)=[Kstretch(+r)−Kstretch(−r)]/2 tem expansão 20 M3/r⁶+O(r⁻⁸)=−240a/r⁶+O(r⁻⁸). Ambos os lados apresentam alongamento longitudinal; diferença não implica sinais opostos de expansão. No exterior, Ricci nulo nessa aproximação e traço tidal zero; não confundir alongamento em um eixo com expansão volumétrica. A assimetria é física em relação ao centro de energia e diminui com a distância. Não é radiação gravitacional dipolar nem impulso.

## Execução reproduzível em 2026-12-05
python -m unittest -v h06_multipolos: 6 testes, OK. Apenas Python padrão. Hash Git do código executado e publicado: c5c2a8b6b19949bb5e72ee0ff8a3bc5d5cf36ba3.
Resultados de python h06_multipolos.py para a=1:
| r | K_frente | K_trás | (K_frente−K_trás)/(K_frente+K_trás) | K_odd*r⁶ |
|---:|---:|---:|---:|---:|
|3|5.34525|8.43825|−0.224398738|−1127.3985|
|5|0.336981023|0.3855044|−0.0671617393|−379.088888|
|10|0.0276621804|0.028196447|−0.00956462264|−267.133346|
|20|0.00311108373|0.00311878421|−0.00123605739|−246.415178|
|100|2.40357904e−5|2.40362709e−5|−9.99550156e−6|−240.252182|
Testes: positividade, momentos, reflexão, componente ímpar, limite assintótico e linearidade em a. Nenhuma escala física de dispositivo atribuída.

## Extensão dinâmica conservada (proposta matemática, ainda não simulada)
Em unidades c=1, para função suave compacta S(t,x,y,z), considere δT^{00}=∂²_x S, δT^{01}=δT^{10}=−∂_t∂_x S, δT^{11}=∂²_t S e demais componentes zero. Por comutatividade das derivadas, ∂_μδT^{μν}=0. A integral de δT00 e seu dipolo são nulos por integração por partes. O sinal de δT00 pode variar porque é perturbação relativa, não energia negativa absoluta. Não constitui teoria material: precisa de fundo positivo, equação de estado, causalidade e consistência física; conservação é necessária, não suficiente. Serve como fonte-teste abstrata da resposta retardada. Próximo benchmark: calcular Riemann retardado dessa fonte suave, incluindo fluxo/tensão, verificar traço/identidades, comparar com limite estático e identificar resposta residual. Só depois investigar obtenção de um tensor análogo a partir de QED renormalizada e setor de vácuo hipotético.

## Referências verificadas via busca em 2026-12-05
- Rätzel, Wilkens, Menzel, Gravitational properties of light — The gravitational field of a laser pulse: https://arxiv.org/abs/1511.01023
- Gravitational properties of light: The emission of counter-propagating laser pulses from an atom (2017): https://doi.org/10.1103/PhysRevD.95.084008
- The gravitational field of a laser beam beyond the short wavelength approximation (2018): https://doi.org/10.1088/1361-6382/aadc81
- David Tong, General Relativity, seção 5, When Gravity is Weak: https://davidtong.org/teaching/general-relativity/grhtml/S5

## Limites e questões abertas
Este cálculo valida a possibilidade matemática de assimetria tidal com monopolo/dipolo/quadrupolo fixos, não supressão da expansão cosmológica, energia negativa, impulso, geometria de dobra ou produção de pares. A fonte dinâmica proposta não foi integrada e não possui realização microscópica demonstrada. Preservar H06-G, H06-H e H06-I em aberto quanto a acoplamento adicional do vácuo, diferenças de estado quântico e geometria localizada controlável. Não confundir resultado clássico com confirmação do mecanismo quântico. Referências consultadas por resultados indexados e resumos, não auditoria integral.
