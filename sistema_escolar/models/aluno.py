from sistema_escolar.models.pessoa import Pessoa

class Aluno(Pessoa):
    def __init__(self, nome, idade, matricula):
        super().__init__(nome, idade)
        self.__matricula = matricula
        self.__notas = []

    @property
    def matricula(self):
        return self.__matricula

    @property
    def notas(self):
        return self.__notas

    def adicionar_notas(self, n1, n2, n3):
        self.__notas = [n1, n2, n3]

    def calcular_media(self):
        return sum(self.__notas) / len(self.__notas) if self.__notas else 0

    def mostrar_informacoes(self):
        return (
            f"Aluno: {self.nome} | "
            f"Idade: {self.idade} | "
            f"Matrícula: {self.matricula} | "
            f"Notas: {self.notas} | "
            f"Média: {self.calcular_media():.2f}"
        )
