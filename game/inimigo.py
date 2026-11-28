import pygame

class Inimigo:
    def __init__(self, x, y, arquivo_imagem, direcao):
        self.x = x
        self.y = y
        self.imagem = pygame.image.load(
            f"assets/images/{arquivo_imagem}"
        ).convert_alpha()

        self.largura = self.imagem.get_width()
        self.altura = self.imagem.get_height()

        self.velocidade_x = 3
        self.direcao = direcao

    def Mover(self, largura_tela):

        self.x = self.x + self.velocidade_x * self.direcao

        if self.x <= 0:

            self.x = 0
            self.direcao = 1

        elif self.x + self.largura >= largura_tela:

            self.x = largura_tela - self.largura
            self.direcao = -1


    def Exibir(self, tela):
        tela.blit(self.imagem, (self.x, self.y))