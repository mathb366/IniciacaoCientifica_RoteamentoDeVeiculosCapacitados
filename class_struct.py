from bitarray import bitarray

class data:
    def __init__(self, total_clientes, total_rotas, capacidades, capacidades_max, totDem, x, y, custo, demandas, NT, N, Nb, name, pathIn, pathOut):
        self.total_clientes = total_clientes   # total de clientes
        self.total_rotas = total_rotas         # total de rotas/veículos
        self.capacidades = capacidades if capacidades is not None else []  # capacidade dos veículos
        self.capacidades_max = capacidades_max
        self.totDem = totDem
        self.x = x if x is not None else [0] * (self.total_clientes + 2)    # coordenadas x
        self.y = y if y is not None else [0] * (self.total_clientes + 2)    # coordenadas y
        self.custo = custo if custo is not None else []                     # custo por aresta
        self.demandas = demandas if demandas is not None else [0] * (self.total_clientes + 2)  # demandas
        self.NT = NT if NT is not None else []
        self.vizinho_maisperto = []  # lista de vizinhos mais próximos
        self.Nb = Nb if Nb is not None else bitarray()  # conjunto binário de vizinhos mais próximos
        self.name = name
        self.pathIn = pathIn
        self.pathOut = pathOut

class route:
    def __init__(self, rCost, rLoad, rOrder, rComp, rActive):
        self.rCost = rCost
        self.rLoad = rLoad
        self.rOrder = rOrder
        self.rComp = rComp
        self.rActive = rActive
        
class vrs:
    def __init__(self):
        self.rotas = []
        self.solucao = []
        self.cpp = []
        self.ps = []