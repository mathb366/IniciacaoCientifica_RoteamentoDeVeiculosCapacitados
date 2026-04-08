from class_struct import vrs
from IniciacaoCientifica_RoteamentoDeVeiculosCapacitados.rotas import *
import copy


def new_vrs(d, n, V):
    s = vrs()
    s.rotas = [newRouter(n) for _ in range(V + 1)]
    s.solucao = [0.0] * (d.total_rotas + 1)
    s.cpp = [0] * (n + 1)
    s.ps = [(0, 0) for _ in range(n + 2)]
    return s

def cpyVRS(s0):
    s1 = vrs()
    s1.rotas = copy.deepcopy(s0.rotas)
    s1.solucao = copy.deepcopy(s0.solucao)
    s1.cpp = copy.deepcopy(s0.cpp)
    s1.ps = copy.deepcopy(s0.ps)
    return s1

def printVRS(d, s):
    solution = 0
    for q in range (1, d.total_rotas +1):
        if s.rotas[q].rActive:
            solution = solution + s.rotas[q].rCost
    print(f"\n\t {d.name}\n\t TOTAL COST: {solution}")
    for v in range(1, d.total_rotas+1):
        if s.rotas[v].rActive:
            print(f"\n\t > v = {v}\n\t\t cost = {s.rotas[v].rCost}\n\t\t load/Q = {s.rotas[v].rLoad}/{d.capacidades[v-1]}\n\t\t order = ", end="")
            for c in s.rotas[v].rOrder:
                print(c, end=" ")
            print("\n\t\t dem = ", end="")
            for c in s.rotas[v].rOrder:
                print(d.demandas[c], end=" ")
    print()
    
def check_vrs_cost(d, s, name):
    ok = True
    cost_vrs = 0
    solution = 0
    for q in range (1, d.total_rotas +1):
        if s.rotas[q].rActive:
            solution = solution + s.rotas[q].rCost
            print(solution)
    
    # Calculando o custo total das rotas
    for v in range(1, d.total_rotas + 1):
        cost_vrs += check_route_cost(d, s.rotas[v].rOrder)
    
    # Verificando se o custo calculado é diferente do armazenado
    if cost_vrs != solution:
        print(f"\033[91m\n\t\tAlgo errado na {name}, custo = {solution} <> custo real = {cost_vrs}\033[0m")
        
        for v in range(1, d.total_rotas + 1):
            cost = check_route_cost(d, s.rotas[v].rOrder)
            if cost != s.rotas[v].rCost:
                print(f"\033[91m\n\t\tErro nos custos de roteamento [v={v}] - certo: {cost} <> errado: {s.rotas[v].rCost}\033[0m")
                
                # Exibindo detalhes de predecessores e sucessores
                for pos in range(len(s.rotas[v].rOrder)):
                    i = s.rotas[v].rOrder[pos]
                    pi = s.ps[i][0]  # Predecessor
                    si = s.ps[i][1]  # Sucessor
                    print(f"\033[91m\n\t\t pred = {pi} >> i = {i} >> succ = {si}\033[0m")
        
        exit(1)  # Finaliza a execução em caso de inconsistência
        return False
    
    return ok   

    
def update_pred_succ(n, r_order, ps):
    for c in range(len(r_order)):
        if len(r_order) > 1:
            if c == 0:
                ps[r_order[c]] = (0, r_order[c + 1])
            elif c == len(r_order) - 1:
                ps[r_order[c]] = (r_order[c - 1], n + 1)
            else:
                ps[r_order[c]] = (r_order[c - 1], r_order[c + 1])
        else:
            ps[r_order[c]] = (0, n + 1)
