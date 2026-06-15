class livro:
    def __init__(sself, titulo, autor, ano, sinopse)
        self.titulo = titulo
        self.autor = titulo
        self.ano = ano
        self.sinopse = sinopse
        self.__download = 0
    def exibir (self):
        print(
            f"Titulo:{self,titulo}\nAutor{self,autor}\nDownload{self.__download}"
        )
    def baixar(self):
        self.__download +=

    @property
    def download(self)
        return self.__download