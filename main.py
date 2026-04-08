import IniciacaoCientifica_RoteamentoDeVeiculosCapacitados.read as read
from class_struct import *
from IniciacaoCientifica_RoteamentoDeVeiculosCapacitados.read import *
from IniciacaoCientifica_RoteamentoDeVeiculosCapacitados.resolucoes import *
from IniciacaoCientifica_RoteamentoDeVeiculosCapacitados.VRS import *

def main():
    d = data(total_clientes=0, total_rotas=0, capacidades=None, capacidades_max=0, totDem=0, x=None, y=None, 
        custo=None, demandas=None, NT=None, N=None, Nb=None, name="Exemplo", pathIn="cPath.txt", pathOut="saida.txt"
    )
    
    read(d)
    failed = [False]
    solucao_inicial = S0(d, failed)
    if not failed[0]:
        print("\nSolução inicial encontrada:")
        print(f"Custo da solução: {solucao_inicial.solucao}")
        print(f"Rotas geradas: {solucao_inicial.rotas}")
    else:
        print("\nFalha ao encontrar solução inicial.")
        
    printVRS(d, solucao_inicial)
    name = "ma"
    check_vrs_cost(d, solucao_inicial, name)
    
if __name__ == "__main__":
    main()
