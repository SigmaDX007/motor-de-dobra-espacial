# H06-J — Fase 3: eletrostática finita e campo de borda
Data: 2026-12-05. Versão documental 0.13.0.

## Modelo e método
Duas placas circulares condutoras infinitamente finas, coaxiais, raio normalizado 1 e separação relativa delta>0. Potenciais adimensionais +1 e -1. Resolver a equação de Love f(t)-∫[-1,1] delta f(s)/[π(delta²+(t-s)²)] ds=1. Método de Nyström com quadratura Gauss–Legendre. Para uma placa, potencial em ponto a distância normal h>0 e raio r: P(r,h)=(1/π) ∫[-1,1] f(t) Re[(r²+(h+it)²)^(-1/2)]dt, ramo principal. Potencial total V=P(r,|z-delta/2|)-P(r,|z+delta/2|). Derivadas analíticas do integrando dão E=-grad V. C/(epsilon0 R)=2∫f(t)dt, com C definido por carga dividida pela diferença de potencial. Nenhuma escala física de dispositivo atribuída. Não otimizar produção de pares.
Para placas ideais de espessura zero, as bordas podem apresentar singularidades; o código não avalia os planos das placas. O perfil do plano central não mede o campo máximo na borda física. Para solução material real, incluir espessura, contornos e suportes.

## Resultados executados localmente
Código h06_bordas.py, NumPy. delta=0.4, 96 nós. C/(epsilon0 R)=12.409220810103431, contra π/delta=7.85398163397 na aproximação de placas infinitas. Perfil do plano z=0:
| r/R | |E|/|E_c| | u/u_c |
|---:|---:|---:|
|0|1.00000000|1.00000000|
|0.5|0.99975978|0.99951961|
|0.8|0.97957675|0.95957060|
|1|0.74057327|0.54844877|
|1.2|0.30234543|0.09141276|
|1.5|0.09427104|0.00888703|
|2|0.02828590|0.00080009|
|3|0.00679714|0.00004620|
Teste: python -m unittest -v h06_bordas. Saída: Ran 8 tests in 0.012s; OK. Verificações de convergência entre 96 e 128 nós da extensão integral, paridade, plano médio, reflexão, limite do potencial no eixo via equação integral, limites de capacitância, gradiente e Laplace em ponto interior. Não é validação global de erro, nem teste independente da condição equipotencial em toda a superfície. O primeiro comando de relatório falhou por omissão da extensão .py; reexecutado com python h06_bordas.py, produziu os valores acima. Hash blob Git do código testado e publicado: de4cb6237ab2b0fd093f9b9c5dfd7e91b544a34a.

## Tensor e conexão gravitacional
No referencial estático, T00=u=epsilon0 E²/2; Tij=u δij-epsilon0 Ei Ej; T0i=0. A fonte ativa local do campo é 2u. Para região sem matéria e Λ fixo, na aproximação de Einstein-Maxwell, R_ab U^a U^b=8πG u/c^4 para U normalizado a -1; com tempo próprio em segundos, a contribuição de focalização de Ricci na equação de Raychaudhuri é c² vezes essa grandeza. R=4Λ no electrovacuum clássico. O perfil calculado portanto fornece a distribuição da contribuição local de Ricci, não todo o Riemann, não a expansão efetiva da congruência, nem o potencial global. Incluir fontes e tensões mecânicas para conservação do tensor total. A solução eletrostática é axial e simétrica na direção tangencial de movimento, de modo que a distribuição de energia não distingue frente/trás em repouso.
Em QED efetiva de campo fraco e lentamente variável, em unidades naturais, a contribuição de Euler–Heisenberg para o traço é -4bE^4; portanto sua distribuição relativa no plano médio é (u/u_c)^2, condicional à validade da aproximação. Correções de derivadas não foram calculadas; bordas agudas podem invalidar expansão local. A polarização do vácuo não é automaticamente energia escura. Produção real de pares, dinâmica de aniquilação e interação com setor escuro permanecem em aberto.
Próximo benchmark: derivar tensor total conservado (incluindo tensões dos suportes) para uma fonte estática regularizada e calcular resposta gravitacional linear e observáveis tidais. Comparar com o caso sem campo, sem dupla contagem de energia. Não se reivindica motor de dobra nem confinamento de curvatura.

## Referências consultadas
- Analytical results for the capacitance of a circular plate capacitor (2020), https://doi.org/10.1103/PhysRevResearch.2.013289
- Bartlett e Corle, The circular parallel plate capacitor: a numerical solution for the potential (1985), https://doi.org/10.1088/0305-4470/18/9/017
- Plate capacitor problem as a benchmark case for verifying the finite element implementation (2022), https://doi.org/10.1007/s00161-022-01179-4
- Karbstein, Derivative corrections to the Heisenberg-Euler effective action (2021), https://doi.org/10.1007/JHEP09(2021)070
Consulta a resultados indexados e resumos em 2026-12-05; sem reprodução integral dos artigos.
