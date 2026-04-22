from database import inserir_pessoas,listar_pessoas,apagar_pessoa

def preencher_formulario():
    print('\n CADASTRO DE PESSOAS')
    dados = {
        'nome' : input('Nome: '),
        'idade' : input('Idade: '),
        'cargo' : input('Cargo: '),
        'experiencia' : input('Experiencia: '),
        'nota1' : input('Nota1:(js) '),
        'nota2' : input('Nota2:(ruby) '),
        'nota3' : input('Nota3:(c) ')
    }
    return dados

def menu ():
    while True:
        print('\n1 - Cadastrar pessoas')
        print('2 - Listar pessoas')
        print('3 - Apagar lista')
        print('0 - Sair')
        opcao = input('Escolha uma opção: ')  

        if opcao == '1':
            dados = preencher_formulario()
            inserir_pessoas(dados)
            print('CADASTRADO COM SUCESSO')
        elif opcao == '2':
            pessoas = listar_pessoas()
            for p in pessoas:
                print(p)
        elif opcao == '3':
            apagar_pessoa()
            print ('Dados apagados com sucesso')
        elif opcao == '0':
            break
menu()