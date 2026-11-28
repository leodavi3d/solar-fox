
import pygame

class Disparo:

    def __init__(self, x, y, arquivo_imagem, velocidade_y):

        self.imagem = pygame.image.load(
            f"assets/images/{arquivo_imagem}"
        ).convert_alpha()

        self.largura = self.imagem.get_width()
        self.altura = self.imagem.get_height()

        self.x = x - self.largura // 2
        self.y = y

        self.velocidade_y = velocidade_y

    def Mover(self):

        self.y = self.y + self.velocidade_y

    def Exibir(self, tela):

        tela.blit(self.imagem, (self.x, self.y))