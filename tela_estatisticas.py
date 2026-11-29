"""Desenho do painel de estatísticas da seleção de carros."""

import pygame
from texto_ui import fonte_pixel, renderizar_espacado


def desenhar(tela, selecao):
    stats = selecao.setdefault("estatisticas", {})
    valores = {
        "corridas": 0, "vitorias": 0, "derrotas": 0,
        "perguntas_respondidas": 0, "perguntas_corretas": 0,
        "perguntas_erradas": 0, "perguntas_esgotadas": 0,
        "creditos_perguntas": 0,
    }
    valores.update(stats)
    selecao["estatisticas"] = valores
    linhas = [
        f"Corridas disputadas: {valores['corridas']}",
        f"Vitórias: {valores['vitorias']}",
        f"Derrotas: {valores['derrotas']}",
        f"Perguntas respondidas: {valores['perguntas_respondidas']}",
        f"Respostas certas: {valores['perguntas_corretas']}",
        f"Respostas erradas: {valores['perguntas_erradas']}",
        f"Tempo esgotado: {valores['perguntas_esgotadas']}",
        f"Créditos ganhos em perguntas: {valores['creditos_perguntas']}",
        f"Saldo atual: {selecao.get('creditos', 0)} créditos",
    ]
    painel = pygame.Rect(330, 145, 600, 405)
    camada = pygame.Surface(painel.size, pygame.SRCALPHA)
    camada.fill((3, 8, 28, 220))
    tela.blit(camada, painel)
    pygame.draw.rect(tela, (60, 215, 255), painel, 2, border_radius=8)
    for i, linha in enumerate(linhas):
        texto = renderizar_espacado(fonte_pixel("assets/pixely[1].ttf", 16), linha,
                                    (238, 242, 255))
        tela.blit(texto, (365, 180 + i * 38))
