from random import randint

class Musica:
    def __init__(self, codigo, titulo, artista, genero, duracao):
        self.id = codigo
        self.titulo = titulo
        self.artista = artista
        self.genero = genero
        self.duracao = duracao
        self.reproducoes = 0

    def __str__(self):
        return (f"ID: {self.id}\n"
                f"Título: {self.titulo}\n"
                f"Artista: {self.artista}\n"
                f"Gênero: {self.genero}\n"
                f"Duração: {self.duracao} segundos\n"
                f"Reproduções: {self.reproducoes}")


class No:
    def __init__(self, dado):
        self.dado = dado
        self.esq = None
        self.dir = None


class BSTMusicas:
    def __init__(self):
        self.raiz = None

    def inserir(self, musica):
        self.raiz = self._inserir(self.raiz, musica)

    def _inserir(self, no, musica):
        if no is None:
            return No(musica)

        if musica.id < no.dado.id:
            no.esq = self._inserir(no.esq, musica)
        elif musica.id > no.dado.id:
            no.dir = self._inserir(no.dir, musica)

        return no

    def gerar_id(self):
        codigo = randint(1000, 9999)

        while self.buscar(codigo) is not None:
            codigo = randint(1000, 9999)

        return codigo

    def buscar(self, codigo):
        return self._buscar(self.raiz, codigo)

    def _buscar(self, no, codigo):
        if no is None:
            return None

        if codigo == no.dado.id:
            return no.dado
        elif codigo < no.dado.id:
            return self._buscar(no.esq, codigo)
        else:
            return self._buscar(no.dir, codigo)

    def remover(self, codigo):
        self.raiz = self._remover(self.raiz, codigo)

    def _remover(self, no, codigo):
        if no is None:
            return None

        if codigo < no.dado.id:
            no.esq = self._remover(no.esq, codigo)
        elif codigo > no.dado.id:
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
            no.dir = self._remover(no.dir, sucessor.dado.id)

        return no

    def buscar_menor(self, no):
        atual = no

        while atual.esq is not None:
            atual = atual.esq

        return atual

    def top5(self):
        resultado = []
        self._top5(self.raiz, resultado)
        return resultado

    def _top5(self, no, resultado):
        if no is None:
            return

        self._top5(no.esq, resultado)
        self.inserir_top5(resultado, no.dado)
        self._top5(no.dir, resultado)

    def inserir_top5(self, resultado, musica):
        resultado.append(musica)

        i = len(resultado) - 1

        while i > 0 and resultado[i].reproducoes > resultado[i - 1].reproducoes:
            aux = resultado[i]
            resultado[i] = resultado[i - 1]
            resultado[i - 1] = aux
            i -= 1

        if len(resultado) > 5:
            resultado.pop()

    def relatorio_genero(self, genero):
        resultado = []
        self._relatorio_genero(self.raiz, genero.lower(), resultado)
        return resultado

    def _relatorio_genero(self, no, genero, resultado):
        if no is None:
            return

        self._relatorio_genero(no.esq, genero, resultado)

        if no.dado.genero.lower() == genero:
            resultado.append(no.dado)

        self._relatorio_genero(no.dir, genero, resultado)


def cadastrar(arvore):
    titulo = input("Título: ")
    artista = input("Artista: ")
    genero = input("Gênero: ")
    duracao = int(input("Duração em segundos: "))

    codigo = arvore.gerar_id()
    musica = Musica(codigo, titulo, artista, genero, duracao)
    arvore.inserir(musica)

    print(f"Música cadastrada com sucesso. ID gerado: {codigo}")


def buscar_por_id(arvore):
    codigo = int(input("Informe o ID da música: "))
    musica = arvore.buscar(codigo)

    if musica is None:
        print("Música não encontrada.")
    else:
        print(musica)


def ouvir(arvore):
    codigo = int(input("Informe o ID da música: "))
    musica = arvore.buscar(codigo)

    if musica is None:
        print("Música não encontrada.")
    else:
        musica.reproducoes += 1
        print("Reprodução registrada.")
        print(musica)


def remover_musica(arvore):
    codigo = int(input("Informe o ID da música para remover: "))
    musica = arvore.buscar(codigo)

    if musica is None:
        print("Música não encontrada.")
    else:
        arvore.remover(codigo)
        print("Música removida com sucesso.")


def mostrar_top5(arvore):
    lista = arvore.top5()

    if len(lista) == 0:
        print("Nenhuma música cadastrada.")
    else:
        print("TOP-5 músicas mais reproduzidas")

        for musica in lista:
            print("-" * 40)
            print(musica)


def mostrar_genero(arvore):
    genero = input("Informe o gênero: ")
    lista = arvore.relatorio_genero(genero)

    if len(lista) == 0:
        print("Nenhuma música encontrada para esse gênero.")
    else:
        for musica in lista:
            print("-" * 40)
            print(musica)


def menu():
    arvore = BSTMusicas()
    opcao = 0

    while opcao != 7:
        print("\nNOVA SOM")
        print("1 - Cadastrar música")
        print("2 - Buscar por ID")
        print("3 - Ouvir música")
        print("4 - Remover música")
        print("5 - Relatório Top-5")
        print("6 - Relatório por gênero")
        print("7 - Sair")

        opcao = int(input("Opção: "))

        if opcao == 1:
            cadastrar(arvore)
        elif opcao == 2:
            buscar_por_id(arvore)
        elif opcao == 3:
            ouvir(arvore)
        elif opcao == 4:
            remover_musica(arvore)
        elif opcao == 5:
            mostrar_top5(arvore)
        elif opcao == 6:
            mostrar_genero(arvore)
        elif opcao == 7:
            print("Encerrando...")
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    menu()