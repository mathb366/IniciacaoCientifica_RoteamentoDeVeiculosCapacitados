from collections import deque
from bitarray import bitarray
from class_struct import route

 
def newRouter(total_clientes):
    r = route(rCost = 0, rLoad = 0, rOrder = deque(), rComp = bitarray('0' * total_clientes), rActive = False)
    return r

def newRoute(custo, l, O = deque(), C = bitarray(), a = False):
    r = route(rCost = custo, rLoad = l, rOrder = O, rComp = C, rActive = a)
    return r

    
def cpyRoute(r0):
    r1 = route(rCost = r0.rCost, rLoad = r0.rLoad, rOrder = deque(r0.rOrder), rComp = bitarray (r0.rComp), rActive = r0.rActive )

def print_route(d, r):
    print(f"\n\t cost = {r.rCost} >> load/Q = {r.rLoad}/{d.Qmax}")
    print("\t order =", " ".join(map(str, r.rOrder)))
    print("\t dem =", " ".join(str(d.q[i]) for i in r.rOrder))
    print(f"\t |r| = {r.rComp.count()} >> {r.rComp.to01()}")
    print()
    
def check_route_cost(d, rota):
    cost = 0.0
    if len(rota) > 1:
        for i in range(len(rota)):
            if i == 0:
                cost += (d.custo[0][rota[i]] + d.custo[rota[i]][rota[i + 1]])
            elif i == (len(rota) - 1):
                cost += d.custo[rota[i]][d.total_clientes + 1]
            else:
                cost += d.custo[rota[i]][rota[i + 1]]
    elif len(rota) == 1:
        cost += (d.custo[0][rota[0]] + d.custo[rota[0]][d.total_clientes + 1])
    else:
        print("\n\trota vazia!")
    return cost

def check_load(d, rota):
    tot_demand = 0
    for ind in range(len(rota)):
        tot_demand += d.demandas[rota[ind]]
    return tot_demand

