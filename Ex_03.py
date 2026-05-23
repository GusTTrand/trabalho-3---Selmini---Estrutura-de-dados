from random import randint

class Ativo:
    def __init__(self, codigo, ticker, nome_empresa, setor, cotacao, qtd_cotas, tipo_ativo):
        self.codigoAtivo = codigo
        self.ticker = ticker
        self.nomeEmpresa = nome_empresa
        self.setor = setor
        self.cotacaoAtual = cotacao
        self.qtdCotas = qtd_cotas
        self.tipoAtivo = tipo_ativo

    def valor_proprio(self):
        return self.cotacaoAtual * self.qtdCotas

    def __str__(self):
        return (f"Código do ativo: {self.codigoAtivo}\n"
                f"Ticker: {self.ticker}\n"
                f"Nome da empresa: {self.nomeEmpresa}\n"
                f"Setor: {self.setor}\n"
                f"Cotação atual: R$ {self.cotacaoAtual:.2f}\n"
                f"Quantidade de cotas: {self.qtdCotas}\n"
                f"Tipo do ativo: {self.tipoAtivo}\n"
                f"Valor total em custódia: R$ {self.valor_proprio():.2f}")


class No:
    def __init__(self, dado):
        self.dado = dado
        self.esq = None
        self.dir = None


class BSTAtivos:
    def __init__(self):
        self.raiz = None

    def inserir(self, ativo):
        self.raiz = self._inserir(self.raiz, ativo)

    def _inserir(self, no, ativo):
        if no is None:
            return No(ativo)

        if ativo.codigoAtivo < no.dado.codigoAtivo:
            no.esq = self._inserir(no.esq, ativo)
        elif ativo.codigoAtivo > no.dado.codigoAtivo:
            no.dir = self._inserir(no.dir, ativo)

        return no

    def gerar_codigo(self):
        codigo = randint(1000, 9999)

        while self.buscar(codigo) is not None:
            codigo = randint(1000, 9999)

        return codigo

    def buscar(self, codigo):
        no = self.buscar_no(codigo)

        if no is None:
            return None

        return no.dado

    def buscar_no(self, codigo):
        return self._buscar_no(self.raiz, codigo)

    def _buscar_no(self, no, codigo):
        if no is None:
            return None

        if codigo == no.dado.codigoAtivo:
            return no
        elif codigo < no.dado.codigoAtivo:
            return self._buscar_no(no.esq, codigo)
        else:
            return self._buscar_no(no.dir, codigo)

    def remover(self, codigo):
        self.raiz = self._remover(self.raiz, codigo)

    def _remover(self, no, codigo):
        if no is None:
            return None

        if codigo < no.dado.codigoAtivo:
            no.esq = self._remover(no.esq, codigo)
        elif codigo > no.dado.codigoAtivo:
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
            no.dir = self._remover(no.dir, sucessor.dado.codigoAtivo)

        return no

    def buscar_menor(self, no):
        atual = no

        while atual.esq is not None:
            atual = atual.esq

        return atual

    def valor_patrimonial(self, no):
        if no is None:
            return 0

        return (no.dado.valor_proprio()
                + self.valor_patrimonial(no.esq)
                + self.valor_patrimonial(no.dir))

    def contar_ativos(self, no):
        if no is None:
            return 0

        return 1 + self.contar_ativos(no.esq) + self.contar_ativos(no.dir)


def cadastrar(arvore):
    ticker = input("Ticker: ")
    nome_empresa = input("Nome da empresa: ")
    setor = input("Setor: ")
    cotacao = float(input("Cotação atual: "))
    qtd_cotas = int(input("Quantidade de cotas: "))
    tipo_ativo = input("Tipo do ativo: ")

    codigo = arvore.gerar_codigo()
    ativo = Ativo(codigo, ticker, nome_empresa, setor, cotacao, qtd_cotas, tipo_ativo)
    arvore.inserir(ativo)

    print(f"Ativo cadastrado com sucesso. Código gerado: {codigo}")


def buscar_ativo(arvore):
    codigo = int(input("Informe o código do ativo: "))
    ativo = arvore.buscar(codigo)

    if ativo is None:
        print("Ativo não encontrado.")
    else:
        print(ativo)


def atualizar_cotacao(arvore):
    codigo = int(input("Informe o código do ativo: "))
    ativo = arvore.buscar(codigo)

    if ativo is None:
        print("Ativo não encontrado.")
    else:
        nova_cotacao = float(input("Nova cotação: "))
        ativo.cotacaoAtual = nova_cotacao

        print("Cotação atualizada com sucesso.")
        print(ativo)


def retirar_ativo(arvore):
    codigo = int(input("Informe o código do ativo para retirar: "))
    ativo = arvore.buscar(codigo)

    if ativo is None:
        print("Ativo não encontrado.")
    else:
        arvore.remover(codigo)
        print("Ativo retirado da carteira com sucesso.")


def relatorio_subarvore(arvore):
    codigo = int(input("Informe o código do ativo: "))
    no = arvore.buscar_no(codigo)

    if no is None:
        print("Ativo não encontrado.")
        return

    valor_proprio = no.dado.valor_proprio()
    qtd_subarvore = arvore.contar_ativos(no)
    valor_subarvore = arvore.valor_patrimonial(no)
    valor_total = arvore.valor_patrimonial(arvore.raiz)

    if valor_total == 0:
        participacao = 0
    else:
        participacao = (valor_subarvore / valor_total) * 100

    print(f"Ativo consultado: {no.dado.ticker} (código: {no.dado.codigoAtivo})")
    print(f"Valor próprio: R$ {valor_proprio:.2f} (cotação: R$ {no.dado.cotacaoAtual:.2f} x {no.dado.qtdCotas} cotas)")
    print(f"Ativos na subárvore: {qtd_subarvore}")
    print(f"Valor patrimonial da subárvore: R$ {valor_subarvore:.2f}")
    print(f"Participação no patrimônio total da carteira: {participacao:.1f}%")


def menu():
    arvore = BSTAtivos()
    opcao = 0

    while opcao != 6:
        print("\nCAPITAL TREE")
        print("1 - Cadastrar ativo")
        print("2 - Buscar ativo por código")
        print("3 - Atualizar cotação")
        print("4 - Retirar ativo da carteira")
        print("5 - Valor patrimonial da subárvore")
        print("6 - Sair")

        opcao = int(input("Opção: "))

        if opcao == 1:
            cadastrar(arvore)
        elif opcao == 2:
            buscar_ativo(arvore)
        elif opcao == 3:
            atualizar_cotacao(arvore)
        elif opcao == 4:
            retirar_ativo(arvore)
        elif opcao == 5:
            relatorio_subarvore(arvore)
        elif opcao == 6:
            print("Encerrando...")
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    menu()