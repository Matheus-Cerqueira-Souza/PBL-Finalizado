import pygame
import sys 
from random import randint

def tela_inicial(screen, clk, cor, img, fonte, selecionado):

    opcoes = ["Fácil", "Médio", "Difícil"]

    screen.fill(cor)
    screen.blit(img, (0, 0))

    tut1 = fonte.render(
        "Use as setas para escolher a dificuldade",
        True,
        (255,255,255)
    )
    tut2 = fonte.render(
        "e depois aperte ENTER",
        True,
        (255,255,255)
    )
    titulo = fonte.render(
        "O Despertar do Guardião",
        True,
        (255,255,255)
    )

    sair = fonte.render(
        "Pressione ESC para sair",
        True,
        (255,255,255)
    )

    screen.blit(titulo, (180, 100))
    screen.blit(tut1, (100, 400))
    screen.blit(tut2, (100, 440))
    screen.blit(sair, (200, 500))

    for i, opcao in enumerate(opcoes):

        cor_texto = (255,255,0) if i == selecionado else (255,255,255)

        texto = fonte.render(opcao, True, cor_texto)
        screen.blit(texto, (300, 250 + i*60))

    pygame.display.flip()
    clk.tick(60)

def tela_jogo(screen, fps, clk, cor, img, nv_ini, x_ini, y_ini,
              nv_play, x_play, y_play,
              balas_player, balas_inimigo,
              vidas, pontos, fonte,
              tiro_player, tiro_inimigo,
              vida_extra, vida_ativa,
              vida_x, vida_y,
              minutos, segundos,
              boss_ativo,
              darth_vader,
              x_boss,
              y_boss,
              boss_vidas):
    
    ###### Renderização das coisas
    screen.fill(cor)
    screen.blit(img, (0, 0))

    if not boss_ativo:
        screen.blit(nv_ini, (x_ini, y_ini))

    if boss_ativo:
        screen.blit(darth_vader, (x_boss, y_boss))

    screen.blit(nv_play, (x_play, y_play))
    if boss_ativo:
        screen.blit(darth_vader, (x_boss, y_boss))
    if boss_ativo:
        texto_boss = fonte.render(
            f"Darth Vader HP: {boss_vidas}",
            True,
            (255,255,255)
        )

        screen.blit(texto_boss, (500, 20))

    if vida_ativa:
        screen.blit(vida_extra, (vida_x, vida_y))
    
    # Balas do jogador
    for bala in balas_player:
        screen.blit(tiro_player, (bala[0], bala[1]))

    # Balas do inimigo
    for bala in balas_inimigo:
        screen.blit(tiro_inimigo, (bala[0], bala[1]))
        
    texto_vidas = fonte.render(
        f"Vidas: {vidas}",
        True,
        (255,255,255)
    )

    texto_pontos = fonte.render(
        f"Pontos: {pontos}",
        True,
        (255,255,255)
    )

    texto_tempo = fonte.render(
    f"Tempo: {minutos:02}:{segundos:02}",
    True,
    (255,255,255)
    )

    screen.blit(texto_vidas, (20, 20))
    screen.blit(texto_pontos, (20, 60))
    screen.blit(texto_tempo, (20, 140))
    texto_pause = fonte.render(
        "Pause = TAB",
        True,
        (255, 255, 255)
    )
    screen.blit(texto_pause, (20, 100))

    pygame.display.flip()
    clk.tick(fps)

def tela_pause(screen, clk, cor, img, fonte):
    screen.fill(cor)
    screen.blit(img, (0, 0))

    pausa = fonte.render(
        "Jogo Pausado pressione TAB para continuar",
        True,
        (255,255,255)
    )
    pausa_rect = pausa.get_rect(center=(screen.get_width() // 2, screen.get_height() // 2 - 30))
    sair = fonte.render(
        "Pressione ESC para sair",
        True,
        (255,255,255)
    )

    screen.blit(pausa, pausa_rect)
    screen.blit(sair, (200, 500))

    pygame.display.flip()
    clk.tick(60)