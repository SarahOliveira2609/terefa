tarefa = [] #lista que armaneza todos as tarefas
dados = {} #guarda todos os dados
categoria = {
    1: "Muito Alta",
    2: "Alta",
    3: "Média",
    4: "Baixa",
    5: "Muito Baixa"
} #categoria da priorização


while True:
    tare = str(input("Insira uma tarefa: "))

    while True:
        prioridade = int(input("Insira o grau de prioridade:\n"
                                  "[1] Muito Alta [2] Alta [3] Média\n"
                                  "[4] Baixa [5] Muito Baixa\n"))
        categoria_escolhida = categoria.get(prioridade)
        if categoria_escolhida is None:
            print("CATAEGORIA INVÁLIDA")
        else:
            break

    dados ['tarefa'] = tare
    dados['categoria'] = categoria_escolhida
    tarefa.append(dados.copy())

    while True:
        continuar = str(input("Deseja continuar? [S/N]")).upper()

        if continuar == "N":
             break
        elif continuar == "S":
            break
        else:
             print("INVÁLIDO!Deseja continuar? [S/N]")

    if continuar == "N":
            break


def task():# Função para exibir a lista formatada e ordenada por prioridade
    ordem_prioridade = {v: k for k, v in categoria.items()} # Cria um dicionário inverso para permitir a ordenação numérica baseada no texto
    tarefa_ordenada = sorted(tarefa, key=lambda x: ordem_prioridade[x['categoria']]) # Ordena a lista usando a função lambda como chave de ordenação

    print("-="*15)
    print("{:<15} | {:<15}".format("Tarefa", "Prioridade"))
    print("-=" * 31)

    for c in tarefa_ordenada: # Exibe cada item da lista já ordenada
        print("{:<15} | {:<15}".format(c['tarefa'], c['categoria']))
    print("-="*15)

task() #Chamando a função

while True: # Menu de edição da lista (Adicionar ou Remover)
    alterar = str(input("Deseja alterar a lista? [S/N] ")).upper()
    if alterar == "N":
        break
    if alterar == "S":
        alt = str(input("Deseja remover ou adicionar um item? ")).upper()
        if alt == "ADICIONAR":
            tare = str(input("Insira uma tarefa: "))

            while True:
                prioridade = int(input("Insira o grau de prioridade:\n"
                                       "[1] Muito Alta [2] Alta [3] Média\n"
                                       "[4] Baixa [5] Muito Baixa\n"))
                categoria_escolhida = categoria.get(prioridade)
                if categoria_escolhida is None:
                    print("CATAEGORIA INVÁLIDA")
                else:
                    break

            dados['tarefa'] = tare
            dados['categoria'] = categoria_escolhida
            tarefa.append(dados.copy())  

            task()

        else:
            remover = input("Digite o nome do gasto que deseja remover: ").lower()

            for item in tarefa:
                if item["tarefa"].lower() == remover:
                    tarefa.remove(item)

                    print("Removido com sucesso!")
                    break
                else:
                    print("Tarefa não encontrada!")

            task()


