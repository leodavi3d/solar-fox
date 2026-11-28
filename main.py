import pygame
import random
import os
import sys
import asyncio

from game.jogador import Jogador
from game.celula import Celula
from game.inimigo import Inimigo
from game.disparo import Disparo

if sys.platform != "emscripten":

    pasta_jogo = getattr(
        sys,
        "_MEIPASS",
        os.path.dirname(os.path.abspath(__file__))
    )

    os.chdir(pasta_jogo)

async def main():

    pygame.init()

    som_morte = pygame.mixer.Sound("assets/sounds/death.ogg")
    som_morte.set_volume(0.5)

    som_tiro = pygame.mixer.Sound("assets/sounds/tiro.ogg")
    som_tiro.set_volume(0.3)

    som_item = pygame.mixer.Sound("assets/sounds/item.ogg")
    som_item.set_volume(0.4)

    fonte_pontos = pygame.font.Font(None, 20)

    LARGURA = 800
    ALTURA = 600

    FUNDO = (15, 15, 18)
    CORAL = (253, 161, 97)

    tela = pygame.display.set_mode((LARGURA, ALTURA))
    pygame.display.set_caption("SOLAR FOX (Atari 2600) | Unofficial Fan Remake by @leodavi3d | IFRJ 2026.2")

    imagem_vida = pygame.image.load("assets/images/vida.png").convert_alpha()

    relogio = pygame.time.Clock()

    jogador = Jogador(0, 0)

    jogador.x = (LARGURA - jogador.largura) // 2
    jogador.y = (ALTURA - jogador.altura) // 2

    celulas = []

    modelo = Celula(0, 0)

    distancia_x = 65
    distancia_y = 55

    inicio_x = (LARGURA - (5 * distancia_x + modelo.largura)) // 2
    inicio_y = (ALTURA - (6 * distancia_y + modelo.altura)) // 2

    colunas_por_linha = [
        [1, 2, 3, 4],
        [0, 1, 2, 3, 4, 5],
        [0, 1, 4, 5],
        [0, 1, 4, 5],
        [0, 1, 4, 5],
        [0, 1, 2, 3, 4, 5],
        [1, 2, 3, 4]
    ]

    for linha in range(len(colunas_por_linha)):

        for coluna in colunas_por_linha[linha]:

            x = inicio_x + coluna * distancia_x
            y = inicio_y + linha * distancia_y

            nova_celula = Celula(x, y)

            celulas.append(nova_celula)

    inimigo_topo = Inimigo(100, 65, "inimigo-topo.png", 1)
    inimigo_baixo = Inimigo(600, 0, "inimigo-baixo.png", -1)
    inimigo_baixo.y = ALTURA - inimigo_baixo.altura - 40

    disparos = []

    vidas = 3
    protecao = 0
    pontos = 0

    estado = "inicio"
    contador_impacto = 0

    fonte_mensagem = pygame.font.Font(None, 48)

    fonte_creditos = pygame.font.Font(None, 18)

    texto_creditos = fonte_creditos.render(
        "SOLAR FOX (Atari 2600) | Unofficial Fan Remake by @leodavi3d | IFRJ 2026.2",
        True,
        (160, 160, 160)
    )

    posicao_creditos = texto_creditos.get_rect(
        midbottom=(LARGURA // 2, ALTURA - 4)
    )

    jogando = True

    while jogando:

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                jogando = False

            if evento.type == pygame.KEYDOWN:

                if evento.key == pygame.K_RETURN and estado in ("inicio", "fim", "vitoria"):

                    jogador = Jogador(0, 0)

                    jogador.x = (LARGURA - jogador.largura) // 2
                    jogador.y = (ALTURA - jogador.altura) // 2

                    celulas = []

                    for linha in range(len(colunas_por_linha)):

                        for coluna in colunas_por_linha[linha]:
                            x = inicio_x + coluna * distancia_x
                            y = inicio_y + linha * distancia_y

                            nova_celula = Celula(x, y)
                            celulas.append(nova_celula)

                    inimigo_topo = Inimigo(
                        100, 65, "inimigo-topo.png", 1
                    )

                    inimigo_baixo = Inimigo(
                        600, 0, "inimigo-baixo.png", -1
                    )

                    inimigo_baixo.y = ALTURA - inimigo_baixo.altura - 40

                    disparos = []

                    pontos = 0
                    vidas = 3
                    protecao = 0
                    contador_impacto = 0

                    estado = "jogando"

        if estado == "atingido":

            contador_impacto = contador_impacto - 1

            if contador_impacto <= 0:

                if vidas <= 0:
                    estado = "fim"

                else:
                    estado = "jogando"

        if estado == "jogando":

            teclas = pygame.key.get_pressed()
            jogador.Mover(teclas, LARGURA, ALTURA)

            retangulo_jogador = pygame.Rect(jogador.x, jogador.y, jogador.largura, jogador.altura)

            for celula in celulas[:]:
                celula.Animar()
                retangulo_celula = pygame.Rect(celula.x, celula.y, celula.largura, celula.altura)

                if retangulo_jogador.colliderect(retangulo_celula):
                    celulas.remove(celula)
                    pontos = pontos + 100
                    som_item.play()

            inimigo_topo.Mover(LARGURA)
            inimigo_baixo.Mover(LARGURA)

            if random.randint(1, 60) == 1:

                x = inimigo_topo.x + inimigo_topo.largura // 2
                y = inimigo_topo.y + inimigo_topo.altura

                novo_disparo = Disparo(x, y, "disparo1.png", 6)

                disparos.append(novo_disparo)

                som_tiro.play()

            if random.randint(1, 60) == 1:

                x = inimigo_baixo.x + inimigo_baixo.largura // 2
                y = inimigo_baixo.y

                novo_disparo = Disparo(x, y, "disparo2.png", -6)

                novo_disparo.y = inimigo_baixo.y - novo_disparo.altura

                disparos.append(novo_disparo)

                som_tiro.play()

            for disparo in disparos[:]:

                disparo.Mover()

                if disparo.y > ALTURA or disparo.y + disparo.altura < 0:

                    disparos.remove(disparo)

            retangulo_jogador = pygame.Rect(
                jogador.x,
                jogador.y,
                jogador.largura,
                jogador.altura
            )

            for disparo in disparos[:]:

                retangulo_disparo = pygame.Rect(
                    disparo.x,
                    disparo.y,
                    disparo.largura,
                    disparo.altura
                )

                if retangulo_jogador.colliderect(retangulo_disparo):

                    disparos.remove(disparo)

                    if protecao == 0 and vidas > 0:

                        vidas = vidas - 1
                        protecao = 90
                        estado = "atingido"
                        contador_impacto = 120
                        som_morte.play()

            if estado == "jogando" and len(celulas) == 0:
                estado = "vitoria"

        if protecao > 0:
            protecao = protecao - 1

        if estado == "atingido" and (contador_impacto // 10) % 2 == 0:
            tela.fill(CORAL)

        else:
            tela.fill(FUNDO)

        jogador.Exibir(tela)

        inimigo_topo.Exibir(tela)
        inimigo_baixo.Exibir(tela)

        for celula in celulas:
            celula.Exibir(tela)

        for disparo in disparos:
            disparo.Exibir(tela)

        texto_pontos = fonte_pontos.render(
            str(pontos).zfill(6),
            False,
            (255, 220, 120)
        )

        texto_pontos = pygame.transform.scale(
            texto_pontos,
            (texto_pontos.get_width() * 3,
            texto_pontos.get_height() * 3)
        )

        posicao_pontos = texto_pontos.get_rect(
            midtop=(LARGURA // 2, 15)
        )

        tela.blit(texto_pontos, posicao_pontos)

        for i in range(vidas - 1):

            x = LARGURA - 30 - (2 - i) * (imagem_vida.get_width() + 10)
            y = ALTURA - imagem_vida.get_height() - 20
            tela.blit(imagem_vida, (x, y))

        if estado == "inicio":

                if (pygame.time.get_ticks() // 500) % 2 == 0:
                    mensagem = "PRESSIONE ENTER PARA INICIAR"

                else:
                    mensagem = ""

        elif estado == "fim":
            mensagem = "GAME OVER"

        elif estado == "vitoria":
            mensagem = "VOCE VENCEU!"

        else:
            mensagem = ""

        if mensagem != "":

            texto_mensagem = fonte_mensagem.render(
                mensagem,
                False,
                (255, 220, 120)
            )

            posicao = texto_mensagem.get_rect(
                center=(LARGURA // 2, ALTURA // 2)
            )

            tela.blit(texto_mensagem, posicao)

        texto_rack = fonte_pontos.render(
            "RACK 1",
            False,
            (255, 220, 120)
        )

        texto_rack = pygame.transform.scale(
            texto_rack,
            (texto_rack.get_width() * 3,
            texto_rack.get_height() * 3)
        )

        tela.blit(
            texto_rack,
            (20, ALTURA - texto_rack.get_height() - 20)
        )

        # Creditos exclusivos da versao Web
        if sys.platform == "emscripten":
            tela.blit(texto_creditos, posicao_creditos)

        pygame.display.update()
        relogio.tick(60)

        await asyncio.sleep(0)

    pygame.quit()


asyncio.run(main())