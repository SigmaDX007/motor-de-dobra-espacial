# Hipóteses e roteiro de validação

Versão documental 0.1.0 — 2026-12-05. Nenhuma hipótese de engenharia do vácuo está confirmada. Todos os experimentos numéricos abaixo são planejados, não executados.

## H01 — Alcubierre como referência (benchmark matemático)

Reproduzir métrica, conexão, Riemann, Ricci, Einstein e tensor requerido. Perfil inicial f(r)=[tanh(σ(r+R))-tanh(σ(r-R))]/[2 tanh(σR)], R>0, σ>0. Usar unidades SI para resultados e unidades geométricas internamente, documentar conversão.

Para velocidade constante, a integral euleriana de energia sobre a hipersuperfície plana é E_E= -c⁴ β²/(12G) ∫₀∞ r²[f'(r)]² dr; não confundir essa integral com a massa ADM. Para R fixo e parede fina de espessura δ, o módulo cresce aproximadamente como c⁴ β² R²/(Gδ), com fator dependente do perfil.

Critérios: limite β=0 plano; f constante localmente com β constante implica curvatura nula; densidade não positiva e quadrática em β; convergência da quadratura; simetria axial; identidade de Bianchi. Comparar cálculo analítico com cálculo independente simbólico/numérico.

## H02 — Estados quânticos e Casimir

Avaliar se estados admissíveis de campos quânticos produzem componentes renormalizadas de T compatíveis com o tensor requerido em H01. Começar com Casimir ideal e depois incluir materiais, suportes, retroação e desigualdades quânticas apropriadas. Para a=1 μm, |ε_Casimir|≈4,3×10⁻⁴ J/m³; para β=1 e gradiente transversal local de 1 m⁻¹, |ε_Alcubierre|≈1,2×10⁴² J/m³. São estimativas locais de modelos distintos, não comparação de dispositivos construíveis. A diferença de aproximadamente 45 ordens de grandeza motiva uma avaliação quantitativa, não prova universal de impossibilidade.

Refutação de um candidato: falha de conservação, QEI aplicável, balanço de energia total, ou retroação incompatível com a métrica. Criação real de pares deve incluir energia da fonte e tensor da matéria produzida; não assumir antigravidade.

## H03 — Energia escura e expansão localizada

Começar por de Sitter (Λ constante) como controle. Para T_vac=-ε g, conservação exige ε constante se isolado. Uma Λ local arbitrária não é um campo dinâmico consistente por si só. Modelar, em seguida, um campo escalar com potencial e gradientes, incluindo equações de movimento e fronteiras. Campo escalar canônico minimamente acoplado satisfaz NEC clássica; portanto, não basta prescrever pressão negativa. Modelos não canônicos exigem testes de estabilidade, causalidade e validade da teoria efetiva.

Critérios: solução acoplada Einstein-campo, ∇_μT^{μν}=0, condições de junção, ausência de instabilidades no regime de validade, comparação com fundo cosmológico. Não inferir controle local de dados de expansão cósmica.

## H04 — Matéria escura

Comparar fonte de poeira fria, fluido e modelo de campo escalar, separando propriedades medidas de hipóteses microscópicas. Matéria escura fria comum não fornece a energia negativa requerida pela métrica original. Não assumir disponibilidade de coleta, conversão ou manipulação.

## H05 — Generalizações subluminais e superluminais

Reproduzir Fuchs et al. (2024) como caso subluminal; estudar NEC, WEC, DEC e SEC para observadores apropriados; comparar classes com Lentz (2021), Santiago et al. (2022) e Barzegar et al. (2026). Verificar se o tensor é realizável por uma teoria de matéria independente. Estudar como criar, acelerar, desacelerar e controlar a bolha, horizontes e estabilidade semiclassica. Um ansatz inercial não basta.

## Backlog técnico (ordem sugerida)

- [ ] Implementar métrica e perfil em Python/SymPy e NumPy.
- [ ] Testar derivadas, limites, escalas, conservação e integral de energia.
- [ ] Gerar mapas de densidade, expansão da congruência e trajetórias nulas.
- [ ] Avaliar NEC em tetrada ortonormal; amostragem angular não substitui prova universal.
- [ ] Reproduzir desigualdades quânticas e Casimir com hipóteses documentadas.
- [ ] Comparar solução cosmológica de controle e perturbações locais.
- [ ] Reproduzir a solução subluminal de 2024 e examinar resultados críticos de 2026.
- [ ] Publicar código, testes, dependências fixadas, parâmetros e resultados versionados.

## Critério de avanço

Somente registrar como avanço confirmado o resultado que tenha fonte identificável, hipóteses claras e classificação correta (experimental, observacional, matemático ou conjectural). Não confundir ausência de resultados na busca com prova de inexistência. Atualizações bibliográficas devem preservar data, links, status editorial e limitações.
