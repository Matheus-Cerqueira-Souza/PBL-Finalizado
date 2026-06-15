import pygame
import sys
from random import randint
from tela import *

pygame.init()

# Tela
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
SCREEN = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("O Despertar do Guardião")

# FPS
clock = pygame.time.Clock()
FPS = 60

# Fonte
Fonte = pygame.font.SysFont(None, 40)

# Cores
PRETO = (0, 0, 0)

# Imagens
Imagem_Fundo = pygame.image.load("ImagemPlaneta.png").convert()

Nave_Player = pygame.image.load("Nave espacial.png").convert_alpha()
Nave_Player = pygame.transform.scale(Nave_Player, (60, 60))

Nave_Inimigo = pygame.image.load("StormTruper.png").convert_alpha()
Nave_Inimigo = pygame.transform.scale(Nave_Inimigo, (90, 90))

Tiros_Player = pygame.image.load("Tiro_player.png").convert_alpha()
Tiros_Player = pygame.transform.scale(Tiros_Player, (30, 30))

Tiros_Inimigo = pygame.image.load("Tiro_Storm.png").convert_alpha()
Tiros_Inimigo = pygame.transform.scale(Tiros_Inimigo, (30, 30))

Vida_Extra = pygame.image.load("Vida_Extra.jpg").convert_alpha()
Vida_Extra = pygame.transform.scale(Vida_Extra, (40, 40))

Darth_Vader = pygame.image.load("Vader inimigo.webp").convert_alpha()
Darth_Vader = pygame.transform.scale(Darth_Vader, (110, 110))



#Músicas
pygame.mixer.music.load("jogo.mp3") #Importando a música de fundo
pygame.mixer.music.play(-1) #Colocando a música de fundo pra tocar infinitamente
pygame.mixer.music.set_volume(0.07) #Volume da música de fundo

Som_Vida = pygame.mixer.Sound("Moeda.wav") #Importando som da moeda
Som_Vida.set_volume(0.06)

# Posições
X_Player = SCREEN_WIDTH // 2 - 30
Y_Player = SCREEN_HEIGHT - 80

X_Inimigo = randint(0, SCREEN_WIDTH - 90)
Y_Inimigo = 50

Velocidade_Player = 5

#Balas Jogador
Balas_Player = []
Velocidade_Bala_Player = 10

#Balas Inimigo
Balas_Inimigo =[]
Velocidade_Bala_Inimigo = 5

#Controle de tiro
Cooldown_Player = 0
Cooldown_Inimigo = 0

# Sistema de jogo
Vidas_Player = 3
Pontos = 0
# Vida Extra
Vida_Ativa = False
Vida_X = 0
Vida_Y = 0
Velocidade_Vida = 2

# Estados
estado = "tela_inicial"

# Menu
opcoes = ["Fácil", "Médio", "Difícil"]
selecionado = 0
dificuldade = None
Velocidade_Inimigo = 2

#Vader
# Boss Darth Vader
Boss_Ativo = False
Boss_Vidas = 20

X_Boss = 300
Y_Boss = 50

Velocidade_Boss = 5
Direcao_Boss = 1

Cooldown_Boss = 0

running = True

# Cronômetro
Tempo_Inicio = pygame.time.get_ticks()




while running:

    # EVENTOS
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                running = False

            if event.key == pygame.K_TAB:

                if estado == "tela_jogo":
                    estado = "tela_pause"

                elif estado == "tela_pause":
                    estado = "tela_jogo"

            # Eventos da tela inicial
            if estado == "tela_inicial":
                
                if event.key == pygame.K_UP:
                    selecionado = (selecionado - 1) % len(opcoes)

                elif event.key == pygame.K_DOWN:
                    selecionado = (selecionado + 1) % len(opcoes)

                elif event.key == pygame.K_RETURN:

                    dificuldade = opcoes[selecionado]

                    if dificuldade == "Fácil":
                        Velocidade_Inimigo = 2

                    elif dificuldade == "Médio":
                        Velocidade_Inimigo = 4

                    elif dificuldade == "Difícil":
                        Velocidade_Inimigo = 6

                    estado = "tela_jogo"

    # LÓGICA DO JOGO
    if estado == "tela_jogo":
        # Tempo da partida
        Tempo_Atual = pygame.time.get_ticks()

        Tempo_Total = (Tempo_Atual - Tempo_Inicio) // 1000

        Minutos = Tempo_Total // 60
        Segundos = Tempo_Total % 60

        teclas = pygame.key.get_pressed()

        #Movimento Jogador
        if teclas[pygame.K_LEFT]:
            X_Player -= Velocidade_Player

        if teclas[pygame.K_RIGHT]:
            X_Player += Velocidade_Player

        if teclas[pygame.K_UP]:
            Y_Player -= Velocidade_Player

        if teclas[pygame.K_DOWN]:
            Y_Player += Velocidade_Player
        
        # Movimento do Inimigo
        if not Boss_Ativo:
            Y_Inimigo += Velocidade_Inimigo

        # Movimento da vida extra
        if Vida_Ativa:
            Vida_Y += Velocidade_Vida

            if Vida_Y > SCREEN_HEIGHT:
                Vida_Ativa = False
        
        # Respawn do inimigo quando sair da tela
        if Y_Inimigo > SCREEN_HEIGHT:
            X_Inimigo = randint(0, SCREEN_WIDTH - Nave_Inimigo.get_width())
            Y_Inimigo = 50
        
        # Caixa de colisão do jogador
        Rect_Player = pygame.Rect(
            X_Player,
            Y_Player,
            Nave_Player.get_width(),
            Nave_Player.get_height()
        )
        # Colisão com vida extra
        if Vida_Ativa:

            Rect_Vida = pygame.Rect(
                Vida_X,
                Vida_Y,
                Vida_Extra.get_width(),
                Vida_Extra.get_height()
            )

            if Rect_Player.colliderect(Rect_Vida):

                Vidas_Player += 1

                Som_Vida.play()

                Vida_Ativa = False

                print("Vida Extra Coletada!")

        # Caixa de colisão do inimigo
        Rect_Inimigo = pygame.Rect(
            X_Inimigo,
            Y_Inimigo,
            Nave_Inimigo.get_width(),
            Nave_Inimigo.get_height()
        )
        if Boss_Ativo:
            Rect_Boss = pygame.Rect(
                X_Boss,
                Y_Boss,
                Darth_Vader.get_width(),
                Darth_Vader.get_height()
            )
        
        # Colisão jogador com inimigo
        if Rect_Player.colliderect(Rect_Inimigo):
            Vidas_Player -= 1
            # Respawn do inimigo
            X_Inimigo = randint(0, SCREEN_WIDTH - Nave_Inimigo.get_width())
            Y_Inimigo = 50
            print("Vida restante:", Vidas_Player)
    
        #Cooldown Player
        Cooldown_Player += 1

        #Tiro Jogador
        if teclas[pygame.K_SPACE] and Cooldown_Player >= 15:
            Bala_x = X_Player + Nave_Player.get_width() // 2 - 2
            Bala_y = Y_Player
            
            Balas_Player.append([Bala_x, Bala_y])

            Cooldown_Player = 0

        #Movimento da bala Player
        for bala in Balas_Player:
            bala[1] -= Velocidade_Bala_Player
        # Remove balas fora da tela
        Balas_Player = [
            bala for bala in Balas_Player
            if bala[1] > -20
        ]
############################ Reolhar isso ai
        for bala in Balas_Player[:]:
            Rect_Bala = pygame.Rect(bala[0], bala[1], 5, 15)

            # Colisão com o boss (apenas se ele estiver ativo)
            if Boss_Ativo:
                Rect_Boss = pygame.Rect(X_Boss, Y_Boss, Darth_Vader.get_width(), Darth_Vader.get_height())
                if Rect_Bala.colliderect(Rect_Boss):
                    Balas_Player.remove(bala)
                    Boss_Vidas -= 1
                    continue   # pula para a próxima bala

            # Colisão com inimigo normal (apenas se não for boss ou se a bala não acertou o boss)
            if Rect_Bala.colliderect(Rect_Inimigo):
                Balas_Player.remove(bala)
                Pontos += 10
        
###############

                if Pontos >= 200 and not Boss_Ativo:
                    Boss_Ativo = True
                    X_Inimigo = -1000
                    Y_Inimigo = -1000

                    # 10% de chance de dropar vida
                if randint(1, 10) == 1 and not Vida_Ativa:
                    Vida_X = X_Inimigo + 30
                    Vida_Y = Y_Inimigo
                    Vida_Ativa = True

                # Respawn do inimigo
                X_Inimigo = randint(
                    0,
                    SCREEN_WIDTH - Nave_Inimigo.get_width()
                )

                Y_Inimigo = 50
        

       ########### Tiro Inimigo

        if not Boss_Ativo:

            Cooldown_Inimigo += 1

            if Cooldown_Inimigo >= 60:

                Bala_x = X_Inimigo + Nave_Inimigo.get_width() // 2
                Bala_y = Y_Inimigo + Nave_Inimigo.get_height()

                Balas_Inimigo.append([Bala_x, Bala_y])

                Cooldown_Inimigo = 0

        else:

            Cooldown_Boss += 1

            if Cooldown_Boss >= 25:

                Bala_x = X_Boss + Darth_Vader.get_width() // 2
                Bala_y = Y_Boss + Darth_Vader.get_height()

                Balas_Inimigo.append([Bala_x, Bala_y])

                Cooldown_Boss = 0

        # Movimento das balas do inimigo
        for bala in Balas_Inimigo:
            bala[1] += Velocidade_Bala_Inimigo

        # Remove balas fora da tela
        Balas_Inimigo = [
            bala for bala in Balas_Inimigo
            if bala[1] < SCREEN_HEIGHT + 20
        ]
        
        for bala in Balas_Inimigo[:]:
            Rect_Bala = pygame.Rect(
                bala[0],
                bala[1],
                5,
                15
            )

            if Rect_Bala.colliderect(Rect_Player):

                Balas_Inimigo.remove(bala)

                Vidas_Player -= 1

                print("Vida restante:", Vidas_Player)
        #Vader
        if Boss_Ativo:

            X_Boss += Velocidade_Boss * Direcao_Boss

            if X_Boss <= 0:
                Direcao_Boss = 1

            elif X_Boss >= SCREEN_WIDTH - Darth_Vader.get_width():
                Direcao_Boss = -1
                        
                #Game Over
        if Vidas_Player <= 0:
            print("GAME OVER")
            running = False
        if Boss_Vidas <= 0 and Boss_Ativo:

            print("VOCÊ DERROTOU DARTH VADER!")

            running = False

        ########Limite Tela
        X_Player = max(
            0,
            min(X_Player, SCREEN_WIDTH - Nave_Player.get_width())
        )

        Y_Player = max(
            0,
            min(Y_Player, SCREEN_HEIGHT - Nave_Player.get_height())
        )

    # RENDERIZAÇÃO
    if estado == "tela_inicial":

        tela_inicial(
            SCREEN,
            clock,
            PRETO,
            Imagem_Fundo,
            Fonte,
            selecionado
        )

    elif estado == "tela_jogo":

        tela_jogo(
            SCREEN,
            FPS,
            clock,
            PRETO,
            Imagem_Fundo,
            Nave_Inimigo,
            X_Inimigo,
            Y_Inimigo,
            Nave_Player,
            X_Player,
            Y_Player,
            Balas_Player,
            Balas_Inimigo,
            Vidas_Player,
            Pontos,
            Fonte,
            Tiros_Player,
            Tiros_Inimigo,
            Vida_Extra,
            Vida_Ativa,
            Vida_X,
            Vida_Y,
            Minutos,
            Segundos,
            Boss_Ativo,
            Darth_Vader,
            X_Boss,
            Y_Boss,
            Boss_Vidas
        )
        
    elif estado == "tela_pause":

        tela_pause(
            SCREEN,
            clock,
            PRETO,
            Imagem_Fundo,
            Fonte
        )

pygame.quit()
sys.exit()