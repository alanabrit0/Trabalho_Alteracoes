#ALUNOS: Alana, Luana e Pedro

alteracoes = int(input("Informe o número de alterações: "))
entregues_prazo = int(input("Informe o número de entregas no prazo: "))
def_internos = int(input("Informe o número de defeitos internos: "))
def_producao = int(input("Informe o número de defeitos na produção: "))
chamados_clientes = int(input("Informe o número de chamados de clientes: "))
avaliacoes = input("Avaliações (separadas por vírgula): ")

def percentual_entregue_no_prazo(alteracoes, entregues_prazo):
    percentual = (entregues_prazo / alteracoes) * 100 
    print(f"\nPercentual de entregas no prazo: {percentual:.2f}%")

def calc_alt_def_int(alteracoes, def_internos):
    percentual_def_internos = (def_internos / alteracoes) * 100
    print(f"Percentual de defeitos internos: {percentual_def_internos:.2f}%")
    
def calc_def_prod(alteracoes, def_producao):
    percentual_def_producao = (def_producao / alteracoes) * 100
    print(f"Percentual de defeitos na produção: {percentual_def_producao:.2f}%")

def media_das_avaliacoes(avaliacoes):
    notas = list(map(float, avaliacoes.split(",")))
    media = sum(notas) / len(notas)
    print(f"Média das avaliações: {media:.2f}")

def total_def(def_internos, def_producao):
    total = def_internos + def_producao
    print(f"Total de defeitos: {total}")
    return total

def qtde_chamados(chamados_clientes):
    print(f"Quantidade de chamados de clientes: {chamados_clientes}")
    return chamados_clientes

percentual_entregue_no_prazo(alteracoes, entregues_prazo)
calc_alt_def_int(alteracoes, def_internos)
calc_def_prod(alteracoes, def_producao)
media_das_avaliacoes(avaliacoes)
total_def(def_internos, def_producao)
qtde_chamados(chamados_clientes)