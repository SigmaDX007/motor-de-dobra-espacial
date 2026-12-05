# H06-J — Capacitor relativístico em movimento tangencial
Data: 2026-12-05. Versão documental 0.11.0. Reprodução de uma solução conhecida, não descoberta inédita.

## Hipótese
Duas placas carregadas, com campo normal às superfícies e movimento paralelo a elas, podem transportar uma região curva. Investigar a diferença entre região curva comóvel, geometria localizada com fronteiras físicas e motor de dobra. Manter em aberto a contribuição adicional da QED e de um setor dinâmico de vácuo.

## Referência primária
Ian Khai-Shuen Ng, Wei Zheng Choo e Yen-Kheng Lim, Model for an electrostatic capacitor in Einstein-Maxwell theory (2023), https://arxiv.org/abs/2302.03192. Texto HTML consultado em 2026-12-05, seções 2–5. O modelo de Veseleý–Žofka tem placas planas infinitas e interior electrovacuum regular recortado; junção com exteriores Minkowski requer matéria de superfície com densidade negativa (equações 2.20–2.21), violando WEC. A solução não é um capacitor convencional isolado de extensão finita, nem motor de dobra. Não generalizar o resultado negativo das junções para todas as condições de fronteira.

## Reprodução exata do interior
Assinatura (-,+,+,+), G=c=1, coordenadas (t,x,y,z) com z normal às placas, x direção tangencial escolhida. Renomeando o parâmetro sigma do artigo para q, D=1-q²z²>0:
ds²=-dt²/D+dz²+D exp(2 asin(qz)) dx²+D exp(-2 asin(qz)) dy².
Para escalas A_i=log|g_ii|/2, i=t,x,y, R^i_i=-(A_i''+A_i' sum A_j'), R^z_z=-sum(A_i''+(A_i')²). Resultado: R^mu_nu=(q²/D²)diag(-1,1,1,-1), R=0; consistente com tensor Maxwell ortonormal diag(u,u,u,-u) contravariante, 8πu=q²/D². No centro z=0, Riemann²=8q⁴. A curvatura não é nula apesar do escalar de Ricci zero. Convenção de Riemann compatível com desvio geodésico d²X^i/dτ²=-R_{i0j0}X^j. No centro, componentes independentes não nulas em tetrada estática são R_{0z0z}=q², R_{xyxy}=q² (mais simetrias); os demais planos coordenados têm curvatura zero naquele ponto. Isso é resultado local, não mapa global nem estabilidade de corpo material.

## Boost tangencial
No referencial ortonormal local, para boost ativo +x, beta=v/c e gamma=(1-beta²)^(-1/2), T'00=T'11=u gamma²(1+beta²), T'01=T'10=2u gamma² beta, T'22=u, T'33=-u. Sinal do fluxo depende da convenção do boost. Traço permanece zero; T_ab T^ab=4u². Transformação local do tensor não fornece por si só uma nova solução dinâmica. Em geometria curva, boost de tetrada é operação local, não transformação global entre referenciais inerciais. O observador tangencial com velocidade relativa beta mede R_ab U^a U^b=8πu gamma²(1+beta²) (U normalizado, unidades geométricas); no centro a matriz tidal desse observador tem componentes (0,gamma² beta² q²,gamma² q²) na tetrada boostada. O traço é não negativo; é focalização de Ricci, não prova de expansão ou contração de uma congruência completa. O invariante de Kretschmann não aumenta sob o boost no mesmo evento.
A fonte material e os suportes das placas contribuem para o tensor total. Um capacitor finito com campo estático tem geometria gravitacional própria em repouso; colocá-lo em movimento uniforme não introduz, por si, alteração intrínseca ou impulso. A simetria translacional do modelo infinito impede distinguir frente de trás ao longo de x. A métrica de Alcubierre envolve uma geometria diferente, com gradientes localizados e condições de energia específicas. Não identificar fluxo de Poynting transformado com propulsão ou transferência de energia escura.

## Testes locais
python -m unittest -v h06_capacitor: 8 testes em 0.062 s, OK. Ricci misto, traço, Kretschmann no centro, limite plano, Lorentz, invariantes de T, componentes boostadas e curvaturas seccionais no centro.
Hash blob Git do arquivo testado e conferido após publicação: 2a01d4298f4e7440357b0234c1f30b2f005dbdec.
O código verifica o interior da solução, não recalcula as junções, resolve Maxwell de forma independente ou simula QED.

## Próxima investigação
(1) Comparar interior de Einstein–Maxwell com fonte finita e tensor material conservado, sem impor exterior exatamente Minkowski. Verificar condições de junção, tensões e observáveis tidais. (2) Separar curvatura de repouso e correção dependente da dinâmica própria, incluindo bordas finitas; não confundir velocidade relativa com aceleração própria. (3) Investigar, conceitualmente, tensor renormalizado do estado quântico e diferenças entre configurações com/sem pares, incluindo fontes e retroação. A realização de geometria de dobra e o acoplamento à energia escura permanecem em aberto. Sem projeto de dispositivo ou cálculo de otimização de produção de antimatéria.

## Fontes adicionais
- University of Virginia, Special Relativity: Electromagnetism, seção sobre capacitor em movimento: https://galileoandeinstein.phys.virginia.edu/Elec_Mag/2022_Lectures/EM_64_SR_Electromagnetism.html
- Crowell, Stress-energy tensor of the electromagnetic field, seção sobre tensões de suportes do capacitor: https://phys.libretexts.org/Bookshelves/Relativity/Special_Relativity_%28Crowell%29/10%3A_Electromagnetism/10.06%3A__Stress-energy_tensor_of_the_electromagnetic_field
- Alcubierre (1994), https://doi.org/10.1088/0264-9381/11/5/001

Limites: reprodução simbólica de região planar infinita, boost local, sem fonte quântica, fronteiras finitas, estabilidade ou propulsão. Não há prova de motor de dobra.
