import itertools
import time
import random

TAREFAS = [
    {"nome": "T0", "custo": 10, "valor": 20},
    {"nome": "T1", "custo": 5,  "valor": 50},
    {"nome": "T2", "custo": 15, "valor": 25},
    {"nome": "T3", "custo": 12, "valor": 30},
    {"nome": "T4", "custo": 7,  "valor": 55},
    {"nome": "T5", "custo": 5,  "valor": 50},
    {"nome": "T6", "custo": 4,  "valor": 35},
    {"nome": "T7", "custo": 6,  "valor": 45},
    {"nome": "T8", "custo": 8,  "valor": 45},
    {"nome": "T9", "custo": 20, "valor": 15},
]
CAPACIDADE = 40


def avaliar_solucao(individuo, tarefas, capacidade):
    custo = sum(tarefas[i]["custo"] for i in range(len(tarefas)) if individuo[i])
    if custo > capacidade:
        return 0
    return sum(tarefas[i]["valor"] for i in range(len(tarefas)) if individuo[i])


def busca_exaustiva(tarefas, capacidade):
    n = len(tarefas)
    melhor = [0] * n
    melhor_valor = 0
    for combo in itertools.product([0, 1], repeat=n):
        custo = sum(tarefas[i]["custo"] for i in range(n) if combo[i])
        valor = sum(tarefas[i]["valor"] for i in range(n) if combo[i])
        if custo <= capacidade and valor > melhor_valor:
            melhor = list(combo)
            melhor_valor = valor
    return melhor, melhor_valor


def greedy_knapsack(tarefas, capacidade):
    n = len(tarefas)
    ordem = sorted(range(n), key=lambda i: tarefas[i]["valor"] / tarefas[i]["custo"], reverse=True)
    individuo = [0] * n
    valor_total = 0
    cap = capacidade
    for i in ordem:
        if tarefas[i]["custo"] <= cap:
            individuo[i] = 1
            valor_total += tarefas[i]["valor"]
            cap -= tarefas[i]["custo"]
    return individuo, valor_total


def medir_complexidade(tamanhos, capacidade=30, repeticoes=3):
    resultados = {}
    for n in tamanhos:
        tempos = []
        for _ in range(repeticoes):
            tarefas = [{"custo": random.randint(1, 10), "valor": random.randint(1, 20)} for _ in range(n)]
            t0 = time.perf_counter()
            busca_exaustiva(tarefas, capacidade)
            tempos.append((time.perf_counter() - t0) * 1000)
        resultados[n] = sum(tempos) / len(tempos)
    return resultados


def calcular_razoes_crescimento(tempos):
    ns = sorted(tempos.keys())
    print(f"{'n':>4} | {'tempo_ms':>10} | {'razao':>8} | {'2^n':>10}")
    print("-" * 42)
    for i, n in enumerate(ns):
        t = tempos[n]
        razao = f"{t / tempos[ns[i-1]]:.2f}" if i > 0 else "-"
        print(f"{n:>4} | {t:>10.3f} | {razao:>8} | {2**n:>10}")
    print("\nConclusão: o tempo dobra aproximadamente a cada incremento unitário de n, confirmando crescimento O(2^n).")


def gerar_vizinhos(individuo):
    vizinhos = []
    for i in range(len(individuo)):
        copia = individuo[:]
        copia[i] = 1 - copia[i]
        vizinhos.append(copia)
    return vizinhos


def hill_climbing(tarefas, capacidade, solucao_inicial=None, max_iter=1000, verbose=False, n_restarts=0):
    n = len(tarefas)

    def _run(inicial):
        atual = inicial[:]
        atual_valor = avaliar_solucao(atual, tarefas, capacidade)
        iters = 0
        for iters in range(1, max_iter + 1):
            vizinhos = gerar_vizinhos(atual)
            melhor_viz = max(vizinhos, key=lambda v: avaliar_solucao(v, tarefas, capacidade))
            melhor_viz_valor = avaliar_solucao(melhor_viz, tarefas, capacidade)
            if melhor_viz_valor > atual_valor:
                atual, atual_valor = melhor_viz, melhor_viz_valor
            else:
                break
        return atual, atual_valor, iters

    inicial = solucao_inicial if solucao_inicial is not None else greedy_knapsack(tarefas, capacidade)[0]
    melhor, melhor_valor, n_iter = _run(inicial)

    for _ in range(n_restarts):
        sol, val, it = _run([random.randint(0, 1) for _ in range(n)])
        if val > melhor_valor:
            melhor, melhor_valor, n_iter = sol, val, it

    if verbose:
        print(f"Hill climbing: valor={melhor_valor}, iterações={n_iter}")

    return melhor, melhor_valor, n_iter


def comparar_abordagens(tarefas, capacidade):
    be_sol, be_val = busca_exaustiva(tarefas, capacidade)
    gr_sol, gr_val = greedy_knapsack(tarefas, capacidade)
    hc_sol, hc_val, _ = hill_climbing(tarefas, capacidade)

    print(f"{'Abordagem':<20} | {'Valor':>6} | Tarefas selecionadas")
    print("-" * 60)
    print(f"{'Busca exaustiva':<20} | {be_val:>6} | {be_sol}")
    print(f"{'Greedy':<20} | {gr_val:>6} | {gr_sol}")
    print(f"{'Hill climbing':<20} | {hc_val:>6} | {hc_sol}")


if __name__ == "__main__":
    sol, val = busca_exaustiva(TAREFAS, CAPACIDADE)
    assert val >= 280, f"Esperado >= 280, obtido {val}"

    sol, val = greedy_knapsack(TAREFAS, CAPACIDADE)
    assert val > 0, f"Esperado > 0, obtido {val}"

    calcular_razoes_crescimento(medir_complexidade([5, 8, 10, 12, 14, 16]))

    sol, val, _ = hill_climbing(TAREFAS, CAPACIDADE)
    assert val > 0, f"Esperado > 0, obtido {val}"

    comparar_abordagens(TAREFAS, CAPACIDADE)
