# Sistema-Mecanico_Calculo-Numerico
Implementações em Python da Equipe 11 para o Projeto #1 de Cálculo Numérico

# Análise Numérica de um Mecanismo de Quatro Barras

Este projeto implementa a resolução numérica da equação de Freudenstein para um mecanismo de quatro barras utilizando o método de Newton-Raphson.

O objetivo é analisar o comportamento das soluções para diferentes ângulos de entrada e comparar duas estratégias:

- **Solver estático** (chute inicial fixo);
- **Método de continuação** (utilizando a solução anterior como chute inicial).

Além disso, o projeto gera gráficos, arquivos CSV e uma animação interativa do mecanismo.

---

## Arquivos

### `calcnumTrab.py`

Script principal do projeto.

Responsável por:

- Implementar a equação de Freudenstein;
- Implementar o método de Newton-Raphson;
- Executar as simulações dos Itens 2 e 3;
- Gerar gráficos de posição e número de iterações;
- Exportar os resultados para arquivos CSV.

Arquivos gerados:

- `dados_item2a.csv`
- `dados_item3_simulacao.csv`

### `animation_calcnum.py`

Visualizador gráfico do mecanismo.

Utiliza os dados produzidos pelo Item 3 para reconstruir a geometria do sistema e permitir a navegação pelos estados calculados.

Recursos:

- Seleção entre montagem aberta e cruzada;
- Controle por slider;
- Exibição de zonas mortas;
- Atualização dinâmica da geometria.

---

## Modelo Utilizado

O mecanismo analisado possui os seguintes comprimentos:

| Barra | Comprimento |
|---------|---------|
| l1 | 10 |
| l2 | 13 |
| l3 | 8 |
| l4 | 10 |

A posição angular é obtida resolvendo numericamente a equação de Freudenstein.

---

## Método Numérico

O método utilizado é o **Newton-Raphson**.

Critérios de parada:

- Erro relativo menor que `10⁻⁶`;
- Resíduo da função menor que `10⁻⁶`;
- Máximo de 50 iterações.

O algoritmo também detecta casos de:

- Derivada nula;
- Não convergência;
- Limite máximo de iterações.

---

## Item 2 — Solver Estático

Para cada valor de β:

1. Utiliza um chute inicial fixo;
2. Executa Newton-Raphson;
3. Registra:
   - solução encontrada;
   - número de iterações;
   - sucesso ou falha da convergência.

O objetivo é observar a dependência da convergência em relação ao chute inicial.

---

## Item 3 — Método de Continuação

Nesta abordagem:

1. As raízes iniciais são encontradas por múltiplos chutes;
2. A solução obtida em um passo é utilizada como chute inicial para o próximo;
3. São acompanhados dois ramos de solução:
   - Montagem aberta;
   - Montagem cruzada.

Essa estratégia reduz o número de iterações e permite acompanhar a evolução contínua do mecanismo.

---

## Dependências

Instale as bibliotecas necessárias:

```bash
pip install numpy matplotlib pandas
```

---

## Como Executar

### 1. Gerar os resultados

```bash
python calcnumTrab.py
```

Serão exibidos os gráficos e gerados os arquivos CSV.

### 2. Executar a animação

```bash
python animation_calcnum.py
```

O programa carregará o arquivo `dados_item3_simulacao.csv` e abrirá a interface interativa.

---

## Resultados Esperados

O projeto permite observar:

- Convergência e divergência do método de Newton-Raphson;
- Influência do chute inicial;
- Evolução dos dois modos de montagem do mecanismo;
- Regiões próximas às singularidades ("zonas mortas");
- Variação do número de iterações ao longo do movimento.
