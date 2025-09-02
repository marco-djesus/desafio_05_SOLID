'''
OPEN CLOSED PRINCIPLE

Imagine que uma clínica veterinária tem seu sistema próprio para aprovação de exames. No primeiro momento, ela tem um método para
verificar exame de sangue. Em outro ela adiciona exame por raio-x. Notamos no código que, conforme a clínica adiciona exames,
deverão adicionar uma validação para o exame. O que aumentaria a complexidade do código e a manutenção do mesmo.

A solução deste caso pode ser feita com o princípio aberto-fechado (Open Closed Principle). 
Utilizando do conceito do OCP, crie uma interface e classes que implementam a mesma para que, caso a clínica necessite de um novo
tipo de exame, uma nova classe seja adicionada, implementando métodos de uma interface padrão para exames.

'''


from abc import ABC, abstractmethod

class Exame(ABC):
    def __init__(self, tipo):
        self.tipo = tipo

    @abstractmethod
    def verificar_condicoes(self) -> bool:
        pass

class ExameSangue(Exame):
    def __init__(self):
        super().__init__("sangue")

    def verificar_condicoes(self) -> bool:
        # regras específicas do exame de sangue
        return True

class ExameRaioX(Exame):
    def __init__(self):
        super().__init__("raio-x")

    def verificar_condicoes(self) -> bool:
        # regras específicas do exame de raio-x
        return True

class AprovaExame:
    def aprovar_solicitacao_exame(self, exame: Exame):
        if exame.verificar_condicoes():
            print(f"Exame de {exame.tipo} aprovado!")
        else:
            print(f"Exame de {exame.tipo} reprovado!")