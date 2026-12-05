# H06-H — Polarização de Euler–Heisenberg e simetrias gravitacionais
Data: 2026-12-05. Versão documental 0.8.0.

## Domínio de validade
QED efetiva local, parte real da ação a um loop, expansão de campo fraco e lentamente variável, em unidades naturais c=ℏ=1, assinatura (-,+,+,+). Para campo puramente elétrico em x, L=E²/2+bE⁴+O(E⁶), b=2α²/(45m_e⁴)>0. Não é modelo de produção de pares reais; a parte imaginária e os efeitos não locais não estão incluídos. Gradientes significativos, bordas abruptas, campos fortes, estados não estacionários e curvatura requerem extensões. Não projetar dispositivos de geração ou armazenamento de antimatéria. A nota é um benchmark local de tensor, não solução gravitacional.

## Derivação
Com X=-F_{ab}F^{ab}/4, L=X+4bX² no setor puramente elétrico, T_ab=L_X F_ac F_b^c+g_ab L. Em tetrada ortonormal:
rho=E dL/dE-L=E²/2+3bE⁴;
p_parallel=-rho;
p_perp=L=E²/2+bE⁴.
Trace=-rho+p_parallel+2p_perp=-4bE⁴.
Active=rho+p_parallel+2p_perp=E²+2bE⁴.
NEC: rho+p_parallel=0, rho+p_perp=E²+4bE⁴≥0 para b≥0.
Traço da equação de Einstein: R=4Λ-κ T, κ=8πG em unidades naturais. Contribuição algébrica do setor efetivo ao escalar R: 4κbE⁴, mantendo outras fontes fixas. Não é solução para R(x) de um sistema real; incluir fontes, suporte, objeto e conservação total. O sinal do traço não determina sinal da focalização: para congruência temporal geodésica e observador em repouso na tetrada, R_ab u^a u^b=κ(rho+sum p_i)/2-Λ. Vácuo puro V>0 tem traço -4V e fonte ativa -2V; a correção QED tem traço negativo, mas fonte ativa positiva. Nenhuma equivalência com energia escura decorre desse traço.

## Simetria
Em QED com conjugação de carga e estado correspondentemente conjugado, F→-F; a ação efetiva é par sob essa transformação. Todos os componentes diagonais acima são funções pares de E. Portanto, num perfil ideal E(-x)=-E(x) ou E(-x)=E(x), o tensor local é par. O teste simbólico usa perfil adimensional abstrato f(x)=x exp(-x²), não uma configuração física ou solução de Maxwell. A separação de cargas pode ser ímpar sem produzir uma assimetria gravitacional ímpar. Uma distribuição material/estado que não respeite a simetria pode alterar a conclusão, mas requer análise do tensor total e fluxo de momento. A equação de Einstein não distingue o sinal de carga por si só.

## Validação executada localmente em 2026-12-05
Arquivo h06_polarizacao.py; SymPy 1.14.0. python -m unittest -v h06_polarizacao: Ran 8 tests in 0.005s; OK. Testes: densidade, limite Maxwell, traço, fonte ativa, NEC, conjugação, contribuição de Ricci, reflexão. Saída de python h06_polarizacao.py:
rho: 3*E**4*b + E**2/2
p_parallel: -3*E**4*b - E**2/2
p_transverse: E**4*b + E**2/2
trace: -4*E**4*b
active: 2*E**4*b + E**2
R_contribution: 4*E**4*b*kappa
Hash blob Git do código testado: 0da20dc12ba3ba1a17b5537ffe4a4fd48e9a8cc2. Conferido por leitura após publicação.

## Questões abertas
- Correções de derivadas e curvatura à ação efetiva, e seu tensor conservado.
- Diferença entre estados com e sem pares reais, em teoria in-in renormalizada, incluindo retroação, fontes externas e radiação.
- Resposta gravitacional de correlações suavizadas do tensor, separando média e variância.
- Acoplamento de um setor dinâmico de energia escura a QED: permanece conjectural.
- Geometria localizada autoconsistente e possibilidade de modulação direcional: abertas. A restrição de simetria e NEC vale para a classe calculada; não extrapolar para toda teoria quântica de campos.

## Fontes consultadas (páginas editoriais/resumos, 2026-12-05)
- Generalized Heisenberg–Euler formula in Abelian gauge theory with parity violation (2017): https://academic.oup.com/ptep/article/2017/12/123B03/4746583
- From Heisenberg–Euler Lagrangian to the discovery of Chromomagnetic Gluon Condensation (2020): https://doi.org/10.1140/epjc/s10052-020-7711-6
- Induced CP-violation in the Euler–Heisenberg Lagrangian (2022): https://doi.org/10.1140/epjc/s10052-022-11145-8
- Derivative corrections to the Heisenberg-Euler effective action (2021): https://arxiv.org/abs/2108.02068
- Resurgence in scalar QED Euler–Heisenberg Lagrangian (2025): https://doi.org/10.1140/epjc/s10052-025-13992-7

Limitações: dedução algébrica e testes simbólicos, sem solução de Einstein-QED, sem simulação de produção de pares e sem demonstração experimental de deformação controlada. Não se reivindica novidade científica.
