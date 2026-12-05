# Benchmark Alcubierre — 2026-12-05

Versão documental 0.2.0. Código: [alcubierre.py](../alcubierre.py). Commit de implementação: d2a2e61a0e552995fcdd4baf9f79c96519030cbf. Blob Git do código testado e publicado: 76bca1576ef013abafab563cd49762e748e30291.

## Reprodução
Python 3.13.5, biblioteca padrão apenas. Na raiz do repo: `python -m unittest -v alcubierre`.
Resultado observado no ambiente local: Ran 9 tests in 0.012s; OK. Cobertura: perfil, derivada por diferenças finitas, limite plano, simetria axial, sinal e escala em beta, expansão, convergência Simpson, Casimir e entradas inválidas.

## Caso de referência
R=10 m; sigma=1 m^-1; beta=1; coordenadas espaciais relativas ao centro, x0=ct. Resultados calculados:
- Densidade euleriana no equador (0,R,0): -3.009658704014991e41 J/m^3.
- Integral própria espacial: -3.3726618043434564e44 J.
- Módulo dividido por c²: 3.752592345652645e27 kg (não massa ADM).
- Casimir ideal a 1 micrômetro: -4.333752574825846e-4 J/m^3.
- Razão entre módulos das densidades: 6.944694354490083e44.

A expansão euleriana em s^-1 é c beta f'(r) x/r; positiva atrás e negativa à frente para beta>0. A densidade é negativa fora do eixo de movimento onde f' não é nulo. A integral usa simetria angular e quadratura radial; truncamento em 24/sigma ao redor da parede, respeitando r>=0. A convergência foi testada apenas no caso de referência.

Referências: [Pfenning e Ford (1997)](https://doi.org/10.1088/0264-9381/14/7/011); [Black holes, warp drives, and energy conditions (2024)](https://doi.org/10.1016/j.physletb.2024.138910); [ADM mass in warp drive spacetimes](https://doi.org/10.1007/s10714-022-03061-9).

## Limites
Implementação de fórmulas conhecidas, não derivação independente do tensor completo de Einstein, nem prova de viabilidade física. A comparação Casimir é local e idealizada, não contabiliza placas, suportes ou retroação. Não há teste experimental. Próximo passo: derivação simbólica independente, condições de energia e conservação do tensor.
