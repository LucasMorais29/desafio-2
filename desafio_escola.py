def adicionar_aluno(banco_de_dados):
    while True:
        nome_aluno = input('Digite o nome do aluno (ou "sair" para encerrar): ')
        if nome_aluno.lower() == 'sair':
            print('Cadastros finalizados.')
            break

        try:
            nota_aluno = float(input('Digite a nota do aluno: '))
            if nota_aluno < 0 or nota_aluno > 10:
                print('Esta nota não pode ser adicionada, por favor adicione uma nota válida!')
                continue
            banco_de_dados[nome_aluno] = nota_aluno
        except ValueError:
            print('Por favor, digite um número válido para a nota.')

        if nota_aluno >= 6:
            status = 'Aprovado'
        else:
            status = 'Reprovado'

        banco_de_dados[nome_aluno] = {'nota': nota_aluno, 'status': status}


def mostrar_banco(banco_de_dados):
    if not banco_de_dados:
        print('Nenhum aluno cadastrado.')
        return

    print('\n--- Banco de Dados de Alunos ---')
    for nome, nota in banco_de_dados.items():
        print(f'Aluno: {nome} | Nota: {nota}')
    print('--------------------------------\n')


def calcular_media(banco_de_dados):
    if not banco_de_dados:
        print('Nenhum aluno cadastrado para calcular a média.')
        return

    media = sum(aluno['nota'] for aluno in banco_de_dados.values()) / len(banco_de_dados)
    print(f'A média da sala é: {media:.2f}')

    aluno_nota_maxima = max(banco_de_dados.items(), key=lambda item: item[1]['nota'])
    nome_max = aluno_nota_maxima[0]
    nota_max = aluno_nota_maxima[1]['nota']
    status_max = aluno_nota_maxima[1]['status']
    aluno_nota_minima = min(banco_de_dados.items(), key=lambda item: item[1]['nota'])
    nome_min = aluno_nota_minima[0]
    nota_min = aluno_nota_minima[1]['nota']
    status_min = aluno_nota_minima[1]['status']

    print(f'o aluno {nome_max} obteve a melhor nota, sua nota foi {nota_max}. Status: {status_max}')
    print(f'o aluno {nome_min} obteve a pior nota, sua nota foi {nota_min}. Status: {status_min}')


def remover_aluno(banco_de_dados):
    aluno_removido = input('Insira qual aluno deve ser removido do banco de dados: ')
    for aluno in banco_de_dados:
        if aluno.lower() == aluno_removido.lower():
            del banco_de_dados[aluno]
            print('Aluno removido')
            break
        else:
            print('Desculpe, este aluno não foi encontrado no sistema')
            continue


def atualizar_nota(banco_de_dados):
    nome_aluno = input('Selecione o aluno desejado: ')
    if nome_aluno not in banco_de_dados:
        print('Desculpe, mas este aluno não se encontra no nosso sistema')
        return
    
    try:
        nota_atualizada = float(input('Digite a nota do aluno: '))
        if nota_atualizada < 0 or nota_atualizada > 10:
            print('Por favor, digite uma nota entre 0 e 10.')
            return
    except ValueError:
        print('Valor inválido. Digite um número.')
        return
    banco_de_dados[nome_aluno] = nota_atualizada

    if nota_atualizada >= 6:
        status = 'Aprovado'
    else:
        status = 'Reprovado'
    banco_de_dados[nome_aluno] = {'nota': nota_atualizada, 'status': status}



def menu():
    banco_de_dados = {}

    while True:
        print('''\nSelecione a opção desejada:
        (1) Adicionar alunos
        (2) Mostrar banco de dados
        (3) Mostrar média
        (4) Remover alunos
        (5) Atualizar nota de alunos já matriculados
        (6) Sair''')

        selecao = input('> ')

        if selecao == '1':
            adicionar_aluno(banco_de_dados)
        elif selecao == '2':
            mostrar_banco(banco_de_dados)
        elif selecao == '3':
            calcular_media(banco_de_dados)
        elif selecao == '4':
            remover_aluno(banco_de_dados)
        elif selecao == '5':
            atualizar_nota(banco_de_dados)
        elif selecao == '6':
            print('Programa finalizado.')
            break
        else:
            print('Opção inválida, tente novamente.')
            return
menu()