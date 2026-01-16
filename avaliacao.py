from sistema_escolar.models.aluno import Aluno
from sistema_escolar.dao.aluno_dao import AlunoDAO
from sistema_escolar.utils.menu import mostra_meenu


dao = AlunoDAO("escola.db")

while True:
    mostra_meenu()
    op = input("Escolha:  ")

    if op == "1":
        nome = input("Nome: ")
        idade = int(input("Idade: "))
        matricula = input("Matrícula: ")
        aluno = dao.buscar_por_matricula(mat)
        while not aluno:
            matricula = input("Matrícula: ")
            aluno = dao.buscar_por_matricula(mat)
        aluno = Aluno(nome, idade, matricula)
        dao.salvar(aluno)
        print("Aluno cadastrado!")

    elif op == "2":
        mat = input("Matrícula: ")
        aluno = dao.buscar_por_matricula(mat)
        matricula= dao.buscar_por_matricula(matricula)

        if aluno:
            n1 = float(input("Nota 1: "))
            n2 = float(input("Nota 2: "))
            n3 = float(input("Nota 3: "))
            aluno.adicionar_notas(n1, n2, n3)
            print("Notas adicionadas!")
        else:
            print("Aluno não encontrado.")

    elif op == "3":
        mat = input("Matrícula: ")
        aluno = dao.buscar_por_matricula(mat)

        if aluno:
            print(f"Média: {aluno.calcular_media():.2f}")
        else:
            print("Aluno não encontrado.")

    elif op == "4":
        alunos = dao.listar_todos()
        if alunos:
            for aluno in alunos:
                print(aluno.mostrar_informacoes())
        else:
            print("Nenhum aluno cadastrado.")

    elif op == "5":
        mat = input("Matrícula: ")
        if dao.remover(mat):
            print("Aluno removido!")
        else:
            print("Aluno não encontrado.")

    elif op == "6":
        mat = input("Matrícula: ")
        aluno = dao.buscar_por_matricula(mat)

        if aluno:
            novo_nome = input("Novo nome (ENTER para manter): ")
            nova_idade = input("Nova idade (ENTER para manter): ")

            if novo_nome:
                aluno.nome = novo_nome
            if nova_idade:
                aluno.idade = int(nova_idade)

            print("Dados atualizados!")
        else:
            print("Aluno não encontrado.")

    elif op == "7":
        nome = input("Nome: ")
        encontrados = dao.buscar_por_nome(nome)

        if encontrados:
            for aluno in encontrados:
                print(aluno.mostrar_informacoes())
        else:
            print("Nenhum aluno encontrado.")

    elif op == "8":
        aprovados = dao.listar_aprovados()
        if aprovados:
            for aluno in aprovados:
                print(aluno.mostrar_informacoes())
        else:
            print("Nenhum aluno aprovado.")

    elif op == "9":
        print("Saindo...")
        break

    else:
        print("Opção inválida!")