# N2 - Algoritmos: Problema da Mochila

Exercícios da aula 1 sobre algoritmos de otimização aplicados ao **Problema da Mochila (Knapsack Problem)**.

## Pré-requisitos

- Python 3.8+

Não há dependências externas — apenas bibliotecas da stdlib (`itertools`, `time`, `random`).

## Como rodar

```bash
python exercicios_aula1.py
```

## O que o script faz

1. **Busca exaustiva** — testa todas as combinações possíveis de tarefas (O(2ⁿ)) e retorna o valor ótimo.
2. **Greedy** — seleciona tarefas em ordem decrescente de valor/custo até esgotar a capacidade.
3. **Hill Climbing** — parte de uma solução inicial (greedy) e melhora iterativamente por troca de bits.
4. **Medição de complexidade** — cronometra a busca exaustiva para tamanhos crescentes de n e exibe as razões de crescimento, confirmando O(2ⁿ).
5. **Comparação de abordagens** — imprime uma tabela comparando valor obtido por cada algoritmo.

## Exemplo de saída

```
n    | tempo_ms   |    razao |        2^n
------------------------------------------
   5 |      0.xxx |        - |         32
   8 |      x.xxx |     x.xx |        256
  10 |      x.xxx |     x.xx |       1024
  ...

Conclusão: o tempo dobra aproximadamente a cada incremento unitário de n, confirmando crescimento O(2^n).

Abordagem            |  Valor | Tarefas selecionadas
------------------------------------------------------------
Busca exaustiva      |    295 | [0, 1, 0, 1, 1, 1, 1, 1, 1, 0]
Greedy               |    ... | [...]
Hill climbing        |    ... | [...]
```
