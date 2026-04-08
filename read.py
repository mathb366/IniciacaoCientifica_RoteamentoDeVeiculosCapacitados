import math
from bitarray import bitarray
from IniciacaoCientifica_RoteamentoDeVeiculosCapacitados.selection_neighborhood import createNeighborhood

def read(d):
    try:
        with open('cPath.txt', 'r', encoding='utf-8') as arq:
            todas_as_linhas = arq.readlines()
            
            # Total de clientes e capacidade máxima (primeiras duas linhas)
            d.total_clientes = int(todas_as_linhas[0].strip())  # Número de clientes
            d.capacidades_max = int(todas_as_linhas[1].strip())  # Capacidade máxima dos veículos
            
            # Inicialização de variáveis
            d.totDem = 0
            d.x = [0] * (d.total_clientes + 2)  # Coordenadas X (deposito + clientes)
            d.y = [0] * (d.total_clientes + 2)  # Coordenadas Y (deposito + clientes)
            d.demandas = [0] * (d.total_clientes + 2)  # Demandas (deposito + clientes)
            
            # Lendo os dados das próximas linhas (coordenadas e demandas)
            for i in range(1, d.total_clientes + 1):  # Começa de 1, pois o índice 0 é o depósito
                dados = list(map(float, todas_as_linhas[i + 1].split()))  # Lê a linha e converte para float
                d.x[i] = dados[0]
                d.y[i] = dados[1]
                d.demandas[i] = int(dados[2])
                d.totDem += d.demandas[i]
            
            # Repetindo os dados do depósito no final
            d.x[0] = d.x[d.total_clientes + 1] = d.x[1]
            d.y[0] = d.y[d.total_clientes + 1] = d.y[1]
            d.demandas[0] = d.demandas[d.total_clientes + 1] = 0
            
            # Calculando o total de rotas e inicializando capacidades
            d.total_rotas = math.ceil(d.totDem / d.capacidades_max)
            d.capacidades = [d.capacidades_max] * d.total_rotas
            
            # Calculando a matriz de custos (distâncias euclidianas)
            d.custo = [[0.0 for _ in range(d.total_clientes + 2)] for _ in range(d.total_clientes + 2)]
            for i in range(d.total_clientes + 2):
                for j in range(d.total_clientes + 2):
                    d.custo[i][j] = math.floor(math.sqrt((d.x[i] - d.x[j])**2 + (d.y[i] - d.y[j])**2) + 0.5)
            
            # Criando a lista de vizinhos mais próximos
            sizeNi = 10
            if d.total_clientes > 100:
                sizeNi = math.ceil(d.total_clientes / 10)
            d.vizinho_maisperto = [[] for _ in range(d.total_clientes + 2)]
            d.Nb = [bitarray('0' * (d.total_clientes + 2)) for _ in range(d.total_clientes + 2)]
            
            createNeighborhood(d.custo, d.total_clientes, d.vizinho_maisperto, sizeNi, d.Nb)
            return None
    except FileNotFoundError:
        print("Arquivo 'cPath.txt' não encontrado.")
        return None
    except Exception as e:
        print(f"Erro ao processar o arquivo: {e}")
        return None

