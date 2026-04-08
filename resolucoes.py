from collections import deque
from bitarray import bitarray
from IniciacaoCientifica_RoteamentoDeVeiculosCapacitados.VRS import new_vrs
from class_struct import data
from IniciacaoCientifica_RoteamentoDeVeiculosCapacitados.selection_neighborhood import selection_sort
from IniciacaoCientifica_RoteamentoDeVeiculosCapacitados.rotas import newRoute
from IniciacaoCientifica_RoteamentoDeVeiculosCapacitados.rotas import check_route_cost
from IniciacaoCientifica_RoteamentoDeVeiculosCapacitados.VRS import update_pred_succ
from IniciacaoCientifica_RoteamentoDeVeiculosCapacitados.VRS import check_vrs_cost
from IniciacaoCientifica_RoteamentoDeVeiculosCapacitados.VRS import *
import numpy as np
import random
import time

def GAMMA():
    return random.randint(0, 34)
gen = np.random.default_rng()

def feasible_routes(d):
    s = new_vrs(d,d.total_clientes, d.total_rotas)
    C = [i for i in range(d.total_clientes + 1)]
    aux = [float(d.demandas[i]) for i in range(d.total_clientes + 1)]
    selection_sort(aux, C, d.total_clientes + 1)
    N = bitarray(d.total_clientes)
    N.setall(1)

    for v in range(0, d.total_rotas + 1):
        if not N.any():
            break
        
        R = bitarray(d.total_clientes)
        R.setall(0)
        residual_load = d.capacidades[v]
        order = deque()
        
        for j in range(d.total_clientes, 0, -1):
            i = C[j]
            if N[i - 1]:
                if d.demandas[i] <= residual_load:
                    R[i - 1] = 1
                    N[i - 1] = 0
                    order.append(i)
                    residual_load -= d.demandas[i]
        
        # Salvando as informações da rota criada
        if len(order) > 0:
            z = bitarray(d.total_clientes)
            z.setall(0)
            for i in order:
                z[i - 1] = 1
                s.cpp[i] = v
            
            # Certificando-se que s.solucao é uma lista de valores
            s.rotas[v] = newRoute(check_route_cost(d, order), d.capacidades[v] - residual_load, order, z, True)
            s.solucao = 0.0
            for q in range (1, d.total_rotas +1):
                if s.rotas[q].rActive:
                    s.solucao += s.rotas[q].rCost
            update_pred_succ(d.total_clientes, s.rotas[v].rOrder, s.ps)
    
    return s

def nfic(dados, k, r):
    posicao = 0
    custo = float('inf')
    for pos in range(len(r)):
        i = r[pos]
        if dados.custo[i][k] < custo:
            if pos == len(r) - 1:
                posicao = -1
            else:
                posicao = pos + 1

            custo = dados.custo[i][k]

    if posicao == -1:
        r.append(k)
    else:
        r.insert(posicao, k)

    return True

def mcfic(dados, k, gm, r):
    if len(r) == 1:
        r.append(k)
    elif len(r) == 2:
        r.insert(1, k)
    elif len(r) > 2:
        posicao = 0
        custo = float('inf')
        for pos in range(len(r) - 1):
            i = r[pos]
            j = r[pos + 1]
            gij = (dados.custo[i][k] + dados.custo[k][j] - dados.custo[i][j]) - gm * (dados.custo[0][k] + dados.custo[k][0])

            if gij < custo:
                custo = gij
                posicao = pos + 1

        r.insert(posicao, k)
    return True

def sequential_insertion(dados, criterio, s, CL):
    gm = 0.0
    if criterio == 2:
        gm = 0.05 * GAMMA()
    for v in range(1, dados.total_rotas+1):
        for k in range(1, dados.total_clientes+1):
            # Se o cliente k já faz parte de alguma rota, pule
            if CL[k-1]:
                continue

            # Verifica se o cliente k cabe no veículo v
            if dados.demandas[k] + s.rotas[v].rLoad <= dados.capacidades[v-1]:
                added = False

                if criterio == 1:  # NFIC - Nearest Feasible Insertion Criterion
                    added = nfic(dados, k, s.rotas[v].rOrder)
                else:  # MCFIC - Modified Cheapest Feasible Insertion Criterion
                    added = mcfic(dados, k, gm, s.rotas[v].rOrder)

                if added:
                    old_cost = s.rotas[v].rCost

                    # Atualizando a rota
                    s.rotas[v].rComp = [False] * dados.total_clientes
                    s.rotas[v].rComp[k-1] = True
                    nova_rota = newRoute(
                        check_route_cost(dados, s.rotas[v].rOrder),
                        s.rotas[v].rLoad + dados.demandas[k],
                        s.rotas[v].rOrder,
                        s.rotas[v].rComp,
                        True
                    )
                    s.rotas[v] = nova_rota
                    CL[k - 1] = True

                    # Atualizando a solução
                    for q in range (1, dados.total_rotas +1):
                        if s.rotas[q].rActive:
                            s.solucao =  s.solucao - old_cost + s.rotas[q].rCost
                    s.cpp[k] = v
                    update_pred_succ(dados.total_clientes, s.rotas[v].rOrder, s.ps)

    # Verificando custos finais da solução
    check_vrs_cost(dados, s, "sequential insertion")

    return CL.all()

def parallel_insertion(d, criterion, s, CL):
    # Determinar gamma para o critério MCFIC
    gm = 0.0
    if criterion == 2:
        gm = 0.05 * GAMMA()

    for k in range(1, d.total_clientes+1):
        # Se o cliente já participa de alguma rota, pule
        if CL[k-1]:
            continue

        added = False
        # Tentar inserir o cliente em alguma rota
        for v in range(1, d.total_rotas+1):
            if d.demandas[k] + s.rotas[v].rLoad <= d.capacidades[v-1]:
                if criterion == 1:  # NFIC - Nearest Feasible Insertion Criterion
                    added = nfic(d, k, s.rotas[v].rOrder)
                else:  # MCFIC - Modified Cheapest Feasible Insertion Criterion
                    added = mcfic(d, k, gm, s.rotas[v].rOrder)

                if added:
                    old_cost = s.rotas[v].rCost

                    # Atualizar a rota
                    s.rotas[v].rComp = [False] * d.total_clientes
                    s.rotas[v].rComp[k-1] = True
                    nova_rota = newRoute(
                        check_route_cost(d, s.rotas[v].rOrder),
                        s.rotas[v].rLoad + d.demandas[k],
                        s.rotas[v].rOrder,
                        s.rotas[v].rComp,
                        True
                    )
                    s.rotas[v] = nova_rota
                    CL[k - 1] = True

                    # Atualizar a solução
                    for q in range (1, d.total_rotas +1):
                        if s.rotas[q].rActive:
                            s.solucao =  s.solucao - old_cost + s.rotas[q].rCost
                    s.cpp[k] = v
                    update_pred_succ(d.total_clientes, s.rotas[v].rOrder, s.ps)
                        
    check_vrs_cost(d, s, "parallel insertion")
    
    return CL.all()

def gis(d):
    # Distribuição uniforme para selecionar clientes
    NC = random.randint  # Função para gerar números inteiros uniformes
    infeasible = True

    while infeasible:
        # Criar uma nova solução inicial
        s = new_vrs(d, d.total_clientes, d.total_rotas)

        # Conjunto de clientes já alocados
        CL = bitarray(d.total_clientes)
        CL.setall(False)

        # Preencher rotas com um cliente semente
        for v in range(1, d.total_rotas + 1):
            i = NC(1, d.total_clientes)  # Escolher cliente aleatório
            while CL[i - 1]:  # Enquanto o cliente já estiver em uma rota, escolher outro
                i = NC(1, d.total_clientes)

            # Criar nova rota com o cliente semente
            s.rotas[v] = newRoute(d.custo[0][i] + d.custo[i][0], 
                              d.demandas[i], 
                              deque([i]), 
                              bitarray([1 if j == i - 1 else 0 for j in range(d.total_clientes)]), 
                              True)
            CL[i - 1] = True

            # Atualizar a solução
            s.solucao = 0.0
            for q in range (1, d.total_rotas +1):
                if s.rotas[q].rActive:
                    s.solucao += s.rotas[q].rCost
            s.cpp[i] = v
            s.ps[i] = (0, d.total_clientes + 1)  # Predecessor e sucessor

        # Critério e estratégia de inserção
          # NFIC ou MCFIC
        strategy = int(input("Escolha uma opçao: \n1- sequential_insertion \n2- parallel_insertion"))   # Inserção sequencial ou paralela
        criterion = int(input("Escolha uma opçao: \n1- nfic \n2- mcfic"))
        # Gerar solução usando a estratégia escolhida
        gerou = False
        if strategy == 1:
            gerou = sequential_insertion(d, criterion, s, CL)
        else:
            gerou = parallel_insertion(d, criterion, s, CL)

        if gerou:
            return s

    # Retornar uma nova solução inicial vazia caso nenhuma solução factível seja gerada
    return new_vrs(d, d.total_clientes, d.total_rotas)

def S0(d, failed):
    # print("\n\t\t\tInitial VRP s procedure >>")
    tInitial = time.time()
    tFinal = time.time()
    diffTime = tFinal - tInitial

    # (1) Feasible routes, (2) gis -> NFIC ou MCFIC
    success = [2, 1, 1]

    # enquanto ainda existe algum método de solução inicial
    IS = lambda: random.randint(1, 2)

    while success[0] > 0:
        s0 = new_vrs(d, d.total_clientes, d.total_rotas)
        is_method = int(input("Escolha uma opçao: \n1- gis \n2- feasible routes"))
        if is_method == 1:
            s0 = gis(d)
        elif is_method == 2: 
            s0 = feasible_routes(d)

        if s0.solucao == 0:
            failed[0] = True
        else:
            failed[0] = False

        if not failed[0]:
            tFinal = time.time()
            diffTime = tFinal - tInitial

            print("\tis =", is_method, " f(s) =", s0.solucao)

            return s0

        else:
            success[is_method] = 0
            success[0] -= 1

            if success[0] == 0:
                failed[0] = True
                return new_vrs(d, d.total_cliente, d.total_rotas)
            else:
                failed[0] = False

    # print("\n")
    return new_vrs(d, d.total_clientes, d.total_rotas)

