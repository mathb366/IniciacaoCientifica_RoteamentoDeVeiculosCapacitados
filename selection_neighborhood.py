from bitarray import bitarray

def selection_sort(cost, Ni, tam):
    for i in range(tam - 1):
        imin = i
        for j in range(i + 1, tam):
            if cost[j] < cost[imin]:
                imin = j

        if i != imin:
            # Troca os valores de custo
            cost[i], cost[imin] = cost[imin], cost[i]
            # Troca os valores correspondentes em Ni
            Ni[i], Ni[imin] = Ni[imin], Ni[i]

def createNeighborhood(custo, total_clientes, vizinho_maisperto, sizeNi, Nb):
    for i in range(1, total_clientes + 1):
        cost = []
        Ni = []
        
        # Monta os vetores de custo e vizinhança
        for j in range(1, total_clientes + 1):
            if j != i:
                cost.append(custo[i][j])
                Ni.append(j)

        # Ordena os vizinhos com base no custo
        selection_sort(cost, Ni, len(Ni))

        # Adiciona os primeiros n_size-1 vizinhos
        for k in range(sizeNi - 1):
            vizinho_maisperto[i - 1].append(Ni[k])

        # Adiciona o próprio nó i e ordena
        vizinho_maisperto[i - 1].append(i)
        vizinho_maisperto[i - 1].sort()

        # Cria o bitarray para representar a vizinhança
        Nb[i - 1] = bitarray(total_clientes)
        Nb[i - 1].setall(0)
        
        # Define os bits correspondentes aos vizinhos
        for j in vizinho_maisperto[i - 1]:
            Nb[i - 1][j - 1] = 1