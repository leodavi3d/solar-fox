import pygame

class Celula:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.imagem = [
            pygame.image.load("assets/images/celula_1.png").convert_alpha(),
            pygame.image.load("assets/images/celula_2.png").convert_alpha()
        ]

        self.largura = self.imagem[0].get_width()
        self.altura = self.imagem[0].get_height()

        self.frame = 0
        self.contador_animacao = 0

    def Exibir(self, tela):
        imagem_atual = self.imagem[self.frame]
        tela.blit(imagem_atual, (self.x, self.y))

    def Animar(self):
        self.contador_animacao = self.contador_animacao + 1
        if self.contador_animacao >= 15:
            self.contador_animacao = 0
            self.frame = self.frame + 1
            if self.frame >= 2:
                self.frame = 0