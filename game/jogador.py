import pygame

class Jogador:
    def __init__(self, x, y):
        self.x = x
        self.y = y

        self.velocidade = 5

        self.imagem_cima = pygame.image.load("assets/images/nave-cima.png").convert_alpha()
        self.imagem_baixo = pygame.image.load("assets/images/nave-baixo.png").convert_alpha()
        self.imagem_esquerda = pygame.image.load("assets/images/nave-esquerda.png").convert_alpha()
        self.imagem_direita = pygame.image.load("assets/images/nave-direita.png").convert_alpha()

        self.imagem = self.imagem_direita

        self.largura = self.imagem.get_width()
        self.altura = self.imagem.get_height()

    def Mover(self, teclas, largura_tela, altura_tela):
        if teclas[pygame.K_LEFT]:
            self.x = self.x - self.velocidade
            self.imagem = self.imagem_esquerda

        elif teclas[pygame.K_RIGHT]:
            self.x = self.x + self.velocidade
            self.imagem = self.imagem_direita

        elif teclas[pygame.K_UP]:
            self.y = self.y - self.velocidade
            self.imagem = self.imagem_cima

        elif teclas[pygame.K_DOWN]:
            self.y = self.y + self.velocidade
            self.imagem = self.imagem_baixo

        self.largura = self.imagem.get_width()
        self.altura = self.imagem.get_height()

        if self.x < 0:
            self.x = 0

        if self.x + self.largura > largura_tela:
            self.x = largura_tela - self.largura

        if self.y < 0:
            self.y = 0

        if self.y + self.altura > altura_tela:
            self.y = altura_tela - self.altura

    def Exibir(self, tela):
        tela.blit(self.imagem, (self.x, self.y))