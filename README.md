# Motor de dobra espacial

Pesquisa teórica e computacional sobre métricas de dobra, relatividade geral, teoria quântica de campos e cosmologia.

**Versão documental 0.13.0 — 2026-12-05.** Não existe demonstração experimental de um motor de dobra superluminal nesta revisão.

## Pergunta central
É possível obter um tensor energia-momento fisicamente realizável, incluindo contribuições quânticas renormalizadas, capaz de produzir uma geometria de dobra localizada, controlável e estável?

## Linhas de investigação
1. Métrica de Alcubierre e generalizações: decomposição ADM, condições de energia e causalidade.
2. Vácuo quântico: correlações, estados de energia negativa, Casimir, criação real de pares e desigualdades quânticas.
3. Cosmologia: constante cosmológica, energia escura dinâmica, matéria escura e perturbações localizadas.
4. Validação computacional: tensores de curvatura, conservação, escalas energéticas, horizontes e estabilidade semiclassica.

## Documentação
- [Revisão inicial e referências](docs/revisao-2026-12-05.md)
- [Hipóteses e roteiro de validação](docs/hipoteses-e-validacao.md)
- [H06 — Conversão do vácuo, pares e curvatura](docs/H06-conversao-vacuo-e-curvatura.md)
- [H06 — Resposta cíclica e gravidade estocástica](docs/H06-resposta-ciclica-e-gravidade-estocastica.md)
- [Benchmark H06 de ciclos](h06_ciclos.py)
- [H06 — Curvatura de Weyl rotativa](docs/H06-curvatura-weyl-rotativa.md)
- [Benchmark tridimensional H06](h06_weyl.py)
- [H06 — Pulsos, memória e vorticidade](docs/H06-pulsos-memoria-vorticidade.md)
- [Benchmark de pulsos finitos](h06_pulsos.py)
- [H06-G — Formação de pares e energia escura](docs/H06-formacao-de-pares-e-energia-escura.md)
- [H06-H — Separação de cargas e anisotropia](docs/H06-H-separacao-de-cargas-e-anisotropia.md)
- [H06-H — Polarização Euler–Heisenberg](docs/H06-H-polarizacao-euler-heisenberg.md)
- [Benchmark simbólico de polarização](h06_polarizacao.py)
- [H06-I — Aceleração, aniquilação e momento](docs/H06-I-aceleracao-aniquilacao-e-momento.md)
- [H06-I — Multipolos e assimetria tidal](docs/H06-I-multipolos-e-assimetria-tidal.md)
- [Benchmark de multipolos](h06_multipolos.py)
- [H06-J — Capacitor relativístico](docs/H06-J-capacitor-relativistico.md)
- [Benchmark de Einstein–Maxwell](h06_capacitor.py)
- [H06-J — Placas finitas e curvatura tidal](docs/H06-J-placas-finitas-e-curvatura-tidal.md)
- [Benchmark finito](h06_placas_finitas.py)
- [H06-J — Campo de borda e equação de Love](docs/H06-J-campo-de-borda-love.md)
- [Benchmark eletrostático de bordas](h06_bordas.py)

- [Benchmark numérico e resultados](docs/benchmark-2026-12-05.md)
- [Código Python e testes](alcubierre.py)

## Método de pesquisa e versionamento
Registrar data de publicação e consulta, DOI/arXiv, estado editorial, hipóteses, resultados, limitações e evidência contrária. Distinguir resultados observacionais/experimentais, resultados matemáticos condicionais e conjecturas. Não confundir uma métrica prescrita com uma solução dinâmica produzida por matéria conhecida. Não apresentar preprints como resultados experimentalmente demonstrados. Novas revisões devem ser acrescentadas com data ISO e commits descritivos; preservar as versões anteriores. Sem dados pessoais ou material de terceiros integralmente reproduzido.

## Hipóteses em aberto
Não demonstrado não equivale a refutado. Resultados condicionais não devem ser extrapolados além de suas premissas. Preservar questões em aberto e registrar evidências favoráveis e contrárias, com critérios de validação. A H06 inclui investigação de vácuo dinâmico, flutuações do tensor de energia-momento e resposta gravitacional cíclica; a existência de fonte física autoconsistente permanece aberta.

## Status
Fase 2: benchmark numérico inicial publicado. Nove testes unitários passaram localmente; derivação independente do tensor completo ainda pendente. Execute `python -m unittest -v alcubierre` na raiz. Monitoramento bibliográfico semanal configurado externamente ao repositório. H06: benchmark de desvio geodésico com curvatura prescrita; execute `python h06_ciclos.py`. O cálculo local verificou 4 determinantes e 4 traços; não constitui simulação Einstein-QED.

H06 fase 3: benchmark 3D em onda plana de vácuo, com cáusticas mesmo em regimes de movimento transversal limitado. Dependências usadas: NumPy 2.3.5 e SciPy 1.17.0. Execute `python -m unittest -v h06_weyl` (6 testes locais OK) e `python h06_weyl.py`. Não há solução de dobra autoconsistente.

H06 fase 4: memória de velocidade de segunda ordem para pulsos tidais de integral nula e comparação de vorticidade inicial. Execute `python -m unittest -v h06_pulsos` (6 testes locais OK) e `python h06_pulsos.py`. A origem quântica dos pulsos permanece em aberto.

H06-G: hipótese condicional de retenção de energia em setor dinâmico do vácuo quando a formação de pares é suprimida; comparação com modelos concorrentes de pressão efetiva de criação. Sem confirmação microscópica.

H06-H: tensor efetivo de Euler–Heisenberg em campo fraco, traço, focalização e simetria. Execute `python -m unittest -v h06_polarizacao` com SymPy 1.14.0 (8 testes locais OK). Sem solução localizada autoconsistente.

H06-I: balanço covariante de momento e distinção entre assimetria de referencial, emissão e curvatura física; mecanismo quântico localizado em aberto.

H06-I fase 2: benchmark estático de octupolo com monopolo, dipolo e quadrupolo fixos (6 testes locais OK: `python -m unittest -v h06_multipolos`). Fonte dinâmica conservada proposta, ainda não simulada.

H06-J: reprodução simbólica da região interior de um capacitor planar relativístico conhecido (8 testes locais OK: `python -m unittest -v h06_capacitor`). Junções do artigo requerem energia negativa; boost tangencial não altera invariantes. Geometria finita, fonte quântica e dobra permanecem em aberto.

H06-J fase 2: benchmark estático de discos e cilindro com densidade total prescrita, 6 testes locais OK (`python -m unittest -v h06_placas_finitas`). Campo Maxwell de borda e tensões mecânicas locais ainda não calculados.

H06-J fase 3: equação de Love resolvida para discos finitos, perfil eletrostático e contribuição local de Ricci. 8 testes locais OK (`python -m unittest -v h06_bordas`, requer NumPy). Tensor total e gravidade global ainda pendentes.
