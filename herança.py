class Empregado: #Feito por Osvaldeir Aurelio Elias Junior
    def __init__(self, nome, salarioMinimo, idade):
        self.nome=nome
        self.salarioMinimo=salarioMinimo
        self.idade=idade

    def salario(self):
        return self.salarioMinimo
    
class Patrão(Empregado):
    def __init__(self, nome, salarioMinimo, idade, meta, bonus):
        super().__init__(nome, salarioMinimo, idade)
        self.meta = meta
        self.bonus = bonus

    def cal_bonus(self):
        return self.bonus * 0.05

    def salario_chefe(self):
        return self.salarioMinimo + self.meta + self.cal_bonus()
class Vendedor(Empregado):
    def __init__(self, nome, salarioMinimo, idade, garantia, comissao):
        super().__init__(nome, salarioMinimo, idade)
        self.garantia = garantia
        self.comissao = comissao

    def cal_garantia(self):
        return self.garantia * 0.05
    
    def cal_comissao(self):
        return self.comissao * 0.01
    
    def salario_vendedor(self):
        return self.cal_comissao() + self.cal_garantia() + self.salarioMinimo
    
pessoa1 = Empregado("João", 1500, 18)
pessoa2 = Vendedor("Jose", 1500, 30, 1200, 50000)
pessoa3 = Patrão("Pedro", 1500, 49, 4000, 4000)

print(pessoa1.nome)

print(f"O salário do funcionario {pessoa1.nome} com {pessoa1.idade} anos é {pessoa1.salarioMinimo}")
print(f"O salário do funcionario {pessoa2.nome} com {pessoa2.idade} anos é {pessoa2.salario_vendedor()}")
print(f"O salário do funcionario {pessoa3.nome} com {pessoa3.idade} anos é {pessoa3.salario_chefe()}")