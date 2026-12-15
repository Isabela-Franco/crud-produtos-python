import json
from abc import ABC

class AbstracCrud(ABC):

    def detalhar(self):
        return self.__dict__ 
    
    def inserir(self):

        lista = self.consultar()
        lista.append(self.detalhar())
        self.__gravarArquivo(lista)
       
    def alterar(self, codigo):
        lista = self.consultar()

        for i, produto in enumerate(lista):
            if produto['codigo'] == codigo:
                lista[i] = self.detalhar()
                self.__gravarArquivo(lista)
                return

    @classmethod
    def __gravarArquivo(cls, lista):
        with open(cls.arquivo, 'w') as file:
            json.dump(lista, file, indent=4)
        print('Operação realizada com sucesso!')
    
    @classmethod
    def excluir(cls, codigo):

        lista = cls.consultar()

        nova_lista = [
            produto for produto in lista
            if produto['codigo'] != codigo
        ]

        if len(lista) == len(nova_lista):
            print("Produto não encontrado!")
            return False

        cls.__gravarArquivo(nova_lista)

        print("Produto excluído com sucesso!")
        return True


    @classmethod
    def listarTodos(cls):
         
        lista = cls.consultar()
        
        for i, p  in enumerate(lista):
            print(f"{i} - {p}")
        
    
    @classmethod
    def consultar(cls, item=None):
        try:
            with open(cls.arquivo) as file:
                lista = json.load(file)

            if isinstance(item, int):
                return lista[item] if 0 <= item < len(lista) else None

            return lista

        except Exception:
            return []
