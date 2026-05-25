class Especie:
    def __init__(self, codigo, nome_comum, nome_cientifico, continente, qtd_amostras):
        self.codigoRaridade = codigo
        self.nomeComum = nome_comum
        self.nomeCientifico = nome_cientifico
        self.continenteOrigem = continente
        self.qtdAmostras = qtd_amostras

    def __str__(self):
        return (f"Código de raridade: {self.codigoRaridade}\n"
                f"Nome comum: {self.nomeComum}\n"
                f"Nome científico: {self.nomeCientifico}\n"
                f"Continente de origem: {self.continenteOrigem}\n"
                f"Quantidade de amostras: {self.qtdAmostras}")


class No:
    def __init__(self, dado):
        self.dado = dado
        self.esq = None
        self.dir = None
        self.altura = 1


class AVL:
    def __init__(self):
        self.raiz = None

    def altura(self, no):
        if no is None:
            return 0

        return no.altura

    def maior(self, a, b):
        if a > b:
            return a

        return b

    def atualizar_altura(self, no):
        no.altura = 1 + self.maior(self.altura(no.esq), self.altura(no.dir))

    def fator_balanceamento(self, no):
        if no is None:
            return 0

        return self.altura(no.esq) - self.altura(no.dir)

    def rotacao_direita(self, y):
        x = y.esq
        t2 = x.dir

        x.dir = y
        y.esq = t2

        self.atualizar_altura(y)
        self.atualizar_altura(x)

        return x

    def rotacao_esquerda(self, x):
        y = x.dir
        t2 = y.esq

        y.esq = x
        x.dir = t2

        self.atualizar_altura(x)
        self.atualizar_altura(y)

        return y

    def balancear(self, no):
        if no is None:
            return None

        self.atualizar_altura(no)
        fator = self.fator_balanceamento(no)

        if fator > 1:
            if self.fator_balanceamento(no.esq) < 0:
                no.esq = self.rotacao_esquerda(no.esq)

            return self.rotacao_direita(no)

        if fator < -1:
            if self.fator_balanceamento(no.dir) > 0:
                no.dir = self.rotacao_direita(no.dir)

            return self.rotacao_esquerda(no)

        return no

    def inserir(self, especie):
        self.raiz = self._inserir(self.raiz, especie)

    def _inserir(self, no, especie):
        if no is None:
            return No(especie)

        if especie.codigoRaridade < no.dado.codigoRaridade:
            no.esq = self._inserir(no.esq, especie)
        elif especie.codigoRaridade > no.dado.codigoRaridade:
            no.dir = self._inserir(no.dir, especie)
        else:
            return no

        return self.balancear(no)

    def buscar(self, codigo):
        return self._buscar(self.raiz, codigo)

    def _buscar(self, no, codigo):
        if no is None:
            return None

        if codigo == no.dado.codigoRaridade:
            return no.dado
        elif codigo < no.dado.codigoRaridade:
            return self._buscar(no.esq, codigo)
        else:
            return self._buscar(no.dir, codigo)

    def remover(self, codigo):
        self.raiz = self._remover(self.raiz, codigo)

    def _remover(self, no, codigo):
        if no is None:
            return None

        if codigo < no.dado.codigoRaridade:
            no.esq = self._remover(no.esq, codigo)
        elif codigo > no.dado.codigoRaridade:
            no.dir = self._remover(no.dir, codigo)
        else:
            if no.esq is None and no.dir is None:
                return None

            if no.esq is None:
                return no.dir

            if no.dir is None:
                return no.esq

            sucessor = self.buscar_menor(no.dir)
            no.dado = sucessor.dado
            no.dir = self._remover(no.dir, sucessor.dado.codigoRaridade)

        return self.balancear(no)

    def buscar_menor(self, no):
        atual = no

        while atual.esq is not None:
            atual = atual.esq

        return atual

    def buscar_maior(self, no):
        atual = no

        while atual.dir is not None:
            atual = atual.dir

        return atual

    def resgatar_mais_rara(self):
        if self.raiz is None:
            return None

        maior_no = self.buscar_maior(self.raiz)
        especie = maior_no.dado

        self.remover(especie.codigoRaridade)

        return especie

    def relatorio_emergencia(self):
        resultado = []
        self._relatorio_emergencia(self.raiz, resultado)
        return resultado

    def _relatorio_emergencia(self, no, resultado):
        if no is None:
            return

        self._relatorio_emergencia(no.dir, resultado)
        resultado.append(no.dado)
        self._relatorio_emergencia(no.esq, resultado)


def catalogar(arvore):
    codigo = int(input("Código de raridade (1 a 9999): "))
    
    if codigo < 1 or codigo > 9999:
        print("Código inválido.")
        return

    if arvore.buscar(codigo) is not None:
        print("Já existe espécie com esse código.")
        return

    nome_comum = input("Nome comum: ")
    nome_cientifico = input("Nome científico: ")
    continente = input("Continente de origem: ")
    qtd_amostras = int(input("Quantidade de amostras: "))

    especie = Especie(codigo, nome_comum, nome_cientifico, continente, qtd_amostras)
    arvore.inserir(especie)

    print("Espécie catalogada com sucesso.")


def alerta_extincao(arvore):
    codigo = int(input("Código atual da espécie: "))
    especie = arvore.buscar(codigo)

    if especie is None:
        print("Espécie não encontrada.")
        return

    novo_codigo = int(input("Novo código de raridade: "))

    if arvore.buscar(novo_codigo) is not None:
        print("Já existe espécie com o novo código informado.")
        return

    arvore.remover(codigo)
    especie.codigoRaridade = novo_codigo
    arvore.inserir(especie)

    print("Código de raridade atualizado com sucesso.")


def resgatar(arvore):
    especie = arvore.resgatar_mais_rara()

    if especie is None:
        print("Nenhuma espécie catalogada.")
    else:
        print("Espécie mais rara resgatada e removida da AVL:")
        print(especie)


def buscar_codigo(arvore):
    codigo = int(input("Informe o código de raridade: "))
    especie = arvore.buscar(codigo)

    if especie is None:
        print("Espécie não encontrada.")
    else:
        print(especie)


def mostrar_relatorio(arvore):
    lista = arvore.relatorio_emergencia()

    if len(lista) == 0:
        print("Nenhuma espécie catalogada.")
    else:
        print("Relatório de emergência: da mais rara à mais comum")

        for especie in lista:
            print("-" * 40)
            print(especie)


def menu():
    arvore = AVL()
    opcao = 0

    while opcao != 6:
        print("\nARKSEED")
        print("1 - Catalogar espécie")
        print("2 - Alerta de extinção")
        print("3 - Resgatar espécie mais rara")
        print("4 - Buscar por código de raridade")
        print("5 - Relatório de emergência")
        print("6 - Sair")

        try:
            opcao = int(input("Opção: "))
        except:
            print("Digite apenas números.")
        continue
    
        opcao = int(input("Opção: "))

        if opcao == 1:
            catalogar(arvore)
        elif opcao == 2:
            alerta_extincao(arvore)
        elif opcao == 3:
            resgatar(arvore)
        elif opcao == 4:
            buscar_codigo(arvore)
        elif opcao == 5:
            mostrar_relatorio(arvore)
        elif opcao == 6:
            print("Encerrando...")
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    menu()