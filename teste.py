from abc import ABC, abstractmethod
class Pessoa(ABC):
    def __init__(self,nome:str,rg:str,cpf:str,anoNasc:int,mesNasc:int,diaNasc:int,sexo:str):
        self.nome = nome
        self.rg = rg
        self.cpf = cpf
        self.anoNasc = anoNasc
        self.mesNasc = mesNasc
        self.diaNasc = diaNasc
        self.sexo = sexo

    @abstractmethod
    def cadastrar(self) -> None:
        self.nome = input("Digite seu nome: ")
        self.rg = input("Digite seu RG: ")
        self.cpf = input("Digite seu CPF: ")
        self.anoNasc = int(input("Digite seu ano de nascimento: "))
        self.mesNasc = int(input("Digite seu mês de nascimento: "))                
        self.diaNasc = int(input("Digite seu dia de nascimento: "))
        self.sexo = input("Digite seu sexo: ")

    @abstractmethod
    def exibir(self) -> None:
        print("Nome: ",self.nome)
        print("RG: ",self.rg)
        print("CPF: ",self.cpf)
        print("Ano de nascimento: ",self.anoNasc)
        print("Mês de nascimento: ",self.mesNasc)
        print("Dia de nascimento: ",self.diaNasc)
        print("Sexo: ",self.sexo)
        
class Funcionario(Pessoa):
    def __init__(self,nome:str,rg:str,cpf:str,anoNasc:int,mesNasc:int,diaNasc:int,sexo:str,codFunc:int,setor:str,cargo:str,nivel:str):
        super().__init__(nome,rg,cpf,anoNasc,mesNasc,diaNasc,sexo)
        self.codFunc = codFunc
        self.setor = setor
        self.cargo = cargo
        self.nivel = nivel
        self.salario = 0

    def cadastrar(self) -> None:
        super().cadastrar()

    def exibir(self) -> None:
        super().exibir()

    def cadastrarFuncionario(self) -> None:
        self.codFunc = int(input("Digite seu código de funcionário: "))
        self.setor = input("Digite o setor que vocÊ trabalha: ")
        self.cargo = input("Digite o nome do cargo que você ocupa: ")
        self.nivel = input("Digite o seu nível(I,II ou III): ").upper()

    def exibirFuncionario(self) -> None:
        self.exibir()
        print("Código: ",self.codFunc)
        print("Setor: ",self.setor)
        print("Cargo: ",self.cargo)
        print("Nível: ",self.nivel)       

class Aluno(Pessoa):
    def __init__(self,nome:str,rg:str,cpf:str,anoNasc:int,mesNasc:int,diaNasc:int,sexo:str,codigo:int,interesse:str,desconto:float):
        super().__init__(nome,rg,cpf,anoNasc,mesNasc,diaNasc,sexo)
        self.codigo = codigo
        self.interesse = interesse
        self.desconto = desconto

    def cadastrar(self):
        super().cadastrar()

    def exibir(self):
        super().exibir()

    def cadastrarAluno(self) -> None:
        self.cadastrar()
        self.codigo = int(input("Digite o código do aluno: "))
        self.interesse = input("Digite o seu interesse: ")
        self.desconto = float(input("Digite o desconto do aluno (%): "))

    def exibirAluno(self) -> None:
        self.exibir()
        print("Código: ",self.codigo)
        print("Interesse: ",self.interesse)
        print("Desconto: ",self.desconto)

class Salario:
    def __init__(self, inss, irrf, funcionario:"Funcionario | None" = None):
        self.salarioBruto = 0
        self.inss = inss
        self.irrf = irrf
        self.planoSaude = 175.00
        self.salarioLiquido = 0
        self.funcionario = funcionario

    def calcularSalario(self) -> float:
        self.inss = float(input("Qual a taxa do INSS em R$: "))
        self.irrf = float(input("Qual a taxa do IRRF em R$: "))
        if self.funcionario.nivel == "I":
            self.salarioBruto = 4530.00
            self.salarioLiquido = self.salarioBruto - self.inss - self.irrf - self.planoSaude
        elif self.funcionario.nivel == "II":
            self.salarioBruto = 5325.50
            self.salarioLiquido = self.salarioBruto - self.inss - self.irrf - self.planoSaude
        elif self.funcionario.nivel == "III":
            self.salarioBruto = 8568.43
            self.salarioLiquido = self.salarioBruto - self.inss - self.irrf - self.planoSaude
        else:
            return "Nível Inválido, Ocorreu um erri no sistema"
        return self.salarioLiquido

class Professor(Funcionario):
    def __init__(self, nome:str, rg:str, cpf:str, anoNasc:int, mesNasc:int, diaNasc:int, sexo:str,
                 codFunc:str, setor:str, cargo:str, formacao:str, nivel:str, disciplina:str):
        super().__init__(nome, rg, cpf, anoNasc, mesNasc, diaNasc, sexo,
                         codFunc, setor, cargo, nivel)
        self.formacao = formacao
        self.disciplina = disciplina
        salario = Salario(0, 0, pessoa)
        self.salario = salario.calcularSalario()

    def cadastrarProfessor(self) -> None:
        self.cadastrarFuncionario()
        self.formacao = input("Digite sua formação: ")
        self.disciplina = input("Digite a disciplina: ")

    def exibirProfessor(self) -> None:
        self.exibirFuncionario()
        print("Formação: ", self.formacao)
        print("Disciplina: ", self.disciplina)
        print("Salário: R$",self.salario)

class Curso:
    def __init__(self,titulo:str,descricao:str,sala:str,professor:"Professor | None" = None):
        self.titulo = titulo
        self.descricao = descricao
        self.valor = 865.23
        self.sala = sala
        self.professor = professor

    def cadastrarCurso(self) -> None:
        self.titulo = input("Digite o título do curso: ")
        self.descricao = input("Digite a descrição do curso: ")
        self.sala = input("Digite a sala do curso: ")

    def exibirCurso(self) -> None:
        print("Título do curso: ",self.titulo)
        print("Descrição do curso: ",self.descricao)
        print("Valor do curso: R$",self.valor)
        print("Sala do curso: ",self.sala)

    def calcularNumMinAluno(self) -> int:
        quantAlunosMin = (self.professor.salario // self.valor)
        return quantAlunosMin
        


class Matricula:
    def __init__(self, id_matricula: int, mes_matricula: int, ano_matricula: int, aluno: "Aluno | None" = None, curso: "Curso | None" = None):
        self.id_matricula = id_matricula
        self.mes_matricula = mes_matricula
        self.ano_matricula = ano_matricula
        self.aluno = aluno
        self.curso = curso


    def matricular(self) -> str:
        if self.aluno is None or self.curso is None:
            return "Erro: Aluno ou Curso não informado para realizar a matrícula."

        idade: int = self.ano_matricula - self.aluno.anoNasc
        if idade < 18:
            return (
                f"Matrícula negada: {self.aluno.nome} possui {idade} anos "
                f"(A Faculdade Saber Supremo apenas aceita alunos maiores de 18 anos)."
            )

        valor_final: float = round(
            self.curso.valor * (1.0 - self.aluno.desconto / 100.0), 2
        )
        return (
            f"[MATRÍCULA #{self.id_matricula}] Data: {self.mes_matricula:02d}/{self.ano_matricula:04d} | "
            f"Aluno: {self.aluno.nome} (Cód. {self.aluno.codigo}, {idade} anos) | "
            f"Curso: {self.curso.titulo} | Valor Final: R$ {valor_final:.2f}"
        )       

class Coordenador(Funcionario):
    def __init__(self, nome:str, rg:str, cpf:str, anoNasc:int, mesNasc:int, diaNasc:int, sexo:str,
                 codFunc:str, setor:str, cargo:str, nivel:str, area:str, professor: "Professor | None" = None):
        super().__init__(nome, rg, cpf, anoNasc, mesNasc, diaNasc, sexo,
                         codFunc, setor, cargo, nivel)
        self.area = area
        self.plusSalario = 0
        self.professor = professor

    def cadastrarCoordenadorProf(self) -> None:
        self.professor.cadastrarProfessor()
        self.area = input("Digite a área de coordenação: ")

    def exibirCoordenadorProf(self) -> None:
        self.professor.exibirProfessor()
        print("Área: ", self.area)

    def calcularPlusSalario(self) -> float:
        self.plusSalario = self.professor.salario * 1.15
        return self.plusSalario

class CoordenadorAdm(Funcionario):
    def __init__(self, nome:str, rg:str, cpf:str, anoNasc:int, mesNasc:int, diaNasc:int, sexo:str,
                 codFunc:str, setor:str, cargo:str, nivel:str, area:str, funcionario:"Funcionario | None" = None):
        super().__init__(nome, rg, cpf, anoNasc, mesNasc, diaNasc, sexo,
                         codFunc, setor, cargo, nivel)
        self.area = area
        self.plusSalario = 0
        self.funcionario = funcionario

    def cadastrarCoordenadorAdm(self) -> None:
        self.cadastrarFuncionario()
        self.area = input("Digite a área administrativa: ")

    def exibirCoordenadorAdm(self) -> None:
        self.exibirFuncionario()
        print("Área: ", self.area)

    def calcularPlusSalario(self) -> float:
        self.plusSalario = self.funcionario.salario * 1.135
        return self.plusSalario

while True:
    print("Faculdade Saber Supremo \n")
    print("1-Pessoa")
    print("2-Funcionário")
    print("3-Aluno")
    print("4-Salário")
    print("5-Professor")
    print("6-Curso")
    print("7-Matrícula")
    print("8-Coordenador")
    print("9-Coordenador Administrativo")
    print("0-SAIR")
    opcao = int(input("Escolha uma opção: "))
    try:
        if opcao == 0:
            break
        elif opcao == 1:
            pessoa = Funcionario("", "", "", 0, 0, 0, "", 0, "", "", "")
            pessoa.cadastrar()
            print("\n")
            pessoa.exibir()
        elif opcao == 2:
            pessoa.cadastrarFuncionario()
            print("\n")
            pessoa.exibirFuncionario()
        elif opcao == 3:
            aluno = Aluno("", "", "", 0, 0, 0, "", 0, "", 0.0)
            aluno.cadastrarAluno()
            print("\n")
            aluno.exibirAluno()
        elif opcao == 4:
            salario = Salario(0, 0, pessoa)
            print(salario.calcularSalario())
        elif opcao == 5:
            professor = Professor("", "", "", 0, 0, 0, "", "", "", "", "", "", "")
            professor.cadastrarProfessor()
            print("\n")
            professor.exibirProfessor()
        elif opcao == 6:
            professor = Professor("", "", "", 0, 0, 0, "", "", "", "", "", "", "")
            curso = Curso("", "", "", professor)
            curso.cadastrarCurso()
            print("\n")
            curso.exibirCurso()
            print("\n")
            print(curso.calcularNumMinAluno())
        elif opcao == 7:
            aluno = Aluno("", "", "", 0, 0, 0, "", 0, "", 0.0)
            curso = Curso("", "", "")
            matricula = Matricula(1, 1, 2026, aluno, curso)
            print(matricula.matricular())
        elif opcao == 8:
            professor = Professor("", "", "", 0, 0, 0, "", "", "", "", "", "", "")
            coordenador = Coordenador("", "", "", 0, 0, 0, "", 0, "", "", "", "", professor)
            coordenador.cadastrarCoordenadorProf()
            print("\n")
            coordenador.exibirCoordenadorProf()
            print("\n")
            print(coordenador.calcularPlusSalario())
        elif opcao == 9:
            coordenadorAdm = CoordenadorAdm("", "", "", 0, 0, 0, "", 0, "", "", "", "", pessoa)
            coordenadorAdm.cadastrarCoordenadorAdm()
            print("\n")
            coordenadorAdm.exibirCoordenadorAdm()
            print("\n")
            print(coordenadorAdm.calcularPlusSalario())
        else:
            print("Opção Inválida!!!")
    except ValueError:
        print("Tipo de entrada de dados inválida")
    except Exception as erro:
        print(f"Opa! Algo deu errado!\n{erro}\n")