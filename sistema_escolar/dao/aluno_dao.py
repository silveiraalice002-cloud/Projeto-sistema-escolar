import sqlite3
from sistema_escolar.models.aluno import Aluno

class AlunoDAO:
    def __init__(self, banco):
        self.conn = sqlite3.connect(banco)
        self.cursor = self.conn.cursor()

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS alunos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT,
                idade INTEGER,
                matricula TEXT,
                n1 REAL,
                n2 REAL,
                n3 REAL
            )
        """)
        self.conn.commit()

    def salvar(self, aluno):
        self.cursor.execute(
            """INSERT INTO alunos (nome, idade, matricula, n1, n2, n3)
               VALUES (?, ?, ?, ?, ?, ?)""",
            (
                aluno.nome,
                aluno.idade,
                aluno.matricula,
                aluno.notas[0] if aluno.notas else None,
                aluno.notas[1] if aluno.notas else None,
                aluno.notas[2] if aluno.notas else None
            )
        )
        self.conn.commit()

    def listar_todos(self):
        self.cursor.execute("SELECT nome, idade, matricula, n1, n2, n3 FROM alunos")
        dados = self.cursor.fetchall()

        lista = []
        for nome, idade, matricula, id, n1, n2, n3 in dados:
            aluno = Aluno(nome, idade)
            aluno.adicionar_notas(n1, n2, n3)
            lista.append(aluno)

        return lista

    def buscar_por_matricula(self, matricula):
        self.cursor.execute(
            """SELECT nome, idade, matricula, id, n1, n2, n3
               FROM alunos WHERE matricula=?""",
            (matricula,)
        )
        dado = self.cursor.fetchone()

        if dado:
            nome, idade, matricula, id, n1, n2, n3 = dado
            aluno = Aluno(nome, idade)
            aluno.adicionar_notas(n1, n2, n3)
            return aluno

        return None

    def atualizar(self, aluno):
        self.cursor.execute(
            """UPDATE alunos
               SET nome=?, idade=?, n1=?, n2=?, n3=?
               WHERE matricula=?""",
            (
                aluno.nome,
                aluno.idade,
                aluno.notas[0],
                aluno.notas[1],
                aluno.notas[2],
                aluno.matricula
            )
        )
        self.conn.commit()

    def remover(self, matricula):
        self.cursor.execute(
            "DELETE FROM alunos WHERE matricula=?",
            (matricula,)
        )
        self.conn.commit()

    def listar_aprovados(self):
        return [a for a in self.listar_todos() if a.calcular_media() >= 7]


