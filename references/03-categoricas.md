# Família 3 — Associação entre Categóricas
# Family 3 — Association between Categorical Variables

## 3.1. Qui-quadrado de independência

- **Porquê:** testar associação entre 2 variáveis categóricas (H0: independência).
- **Como:** χ² = Σ(O−E)²/E; gl = (r−1)(c−1); reportar χ², gl, p e V de Cramer.
- **Critério de Cochran:** nenhuma célula com E < 1 e no máximo 20% das células com E < 5.
- **Tabelas 2×2:** considerar **correção de continuidade de Yates** (e reportar com/sem Yates).
- **Onde:** género × modelo dual; perfil × escola; resposta × grupo.
- **Conclusões:** p < α → associação estatisticamente significativa.

## 3.2. Teste exato de Fisher

- **Porquê:** alternativa ao χ² quando E são pequenos (2×2 ou amostras pequenas).
- **Como:** p exato hipergeométrico; reportar p e OR com IC95%. Em tabelas r×c, implementações modernas permitem **Fisher exato via Monte Carlo**.
- **Quando:** 2×2 com amostras pequenas ou células com E < 5; r×c via Monte Carlo.
- **Onde:** estudos com amostras reduzidas; eventos raros.
- **Conclusões:** p < α → associação significativa; OR > 1 / < 1.

## 3.3. V de Cramer

- **Porquê:** força da associação após χ² significativo.
- **Como:** V = √(χ²/(n·min(r−1,c−1))). Preferir **V corrigido por viés (Bergsma, 2013)** e IC95% por bootstrap.
- **Limiares:** relativizar aos graus de liberdade da tabela; como referência genérica 0,1/0,3/0,5.
- **Onde:** complemento ao qui-quadrado (em 2×2, V = φ).
- **Conclusões:** magnitude da associação.

## 3.4. McNemar

- **Porquê:** comparar proporções emparelhadas (2 momentos, variável binária/categórica).
- **Como:** χ² de McNemar (ou exato binomial se discordantes < 25); reportar χ², gl = 1, p e OR pareado com IC95%.
- **Quando:** desenho emparelhado com desfecho binário/categórico.
- **Onde:** pré/pós binário no mesmo sujeito.
- **Conclusões:** p < α → mudança significativa nas proporções emparelhadas.
