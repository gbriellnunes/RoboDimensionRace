"""Dados e desenho dos desafios da seleção de carros."""

import pygame
from texto_ui import fonte_pixel, quebrar_linhas, renderizar_espacado


def _dados(selecao):
    stats = selecao.setdefault("estatisticas", {})
    for chave in ("corridas", "vitorias", "perguntas_corretas", "perguntas_respondidas"):
        stats.setdefault(chave, 0)
    return [
        ("primeira_bandeirada", "Primeira Bandeirada", "Vença sua primeira corrida", stats["vitorias"], 1),
        ("piloto_experiente", "Piloto Experiente", "Dispute 5 corridas", stats["corridas"], 5),
        ("mente_relampago", "Mente Relâmpago", "Acerte 10 perguntas", stats["perguntas_corretas"], 10),
        ("curioso_incansavel", "Curioso Incansável", "Responda 20 perguntas", stats["perguntas_respondidas"], 20),
        ("lenda_das_pistas", "Lenda das Pistas", "Vença 10 corridas", stats["vitorias"], 10),
    ]


def desenhar(tela, selecao, mouse, escala_pulso):
    desafios = _dados(selecao)
    painel = pygame.Rect(330, 145, 600, 405)
    camada = pygame.Surface(painel.size, pygame.SRCALPHA)
    camada.fill((3, 8, 28, 220))
    tela.blit(camada, painel)
    pygame.draw.rect(tela, (60, 215, 255), painel, 2, border_radius=8)
    for i, (chave, nome, descricao, atual, meta) in enumerate(desafios):
        botao = pygame.Rect(350, 178 + i * 70, 560, 58)
        hover = botao.collidepoint(mouse)
        selecionado = selecao.get("desafio_selecionado", desafios[0][0]) == chave
        escala = (1.025 if hover else 1.0) * escala_pulso(("desafio", chave))
        exibido = pygame.Rect(0, 0, int(botao.width * escala), int(botao.height * escala))
        exibido.center = botao.center
        pygame.draw.rect(tela, (22, 47, 88) if hover or selecionado else (10, 22, 50),
                         exibido, border_radius=7)
        borda = (100, 240, 255) if selecionado or hover else (50, 105, 160)
        pygame.draw.rect(tela, borda, exibido, 2, border_radius=7)
        concluido = atual >= meta
        cor = (125, 255, 150) if concluido else (238, 242, 255)
        status = "CONCLUÍDO" if concluido else f"{min(atual, meta)}/{meta}"
        texto_nome = renderizar_espacado(fonte_pixel("assets/pixely[1].ttf", 17),
                                         f"{nome}  -  {status}", cor)
        fonte_desc = fonte_pixel("assets/pixely[1].ttf", 12)
        linhas_desc = quebrar_linhas(descricao, fonte_desc, exibido.width - 32)
        tela.blit(texto_nome, (exibido.x + 14, exibido.y + 7))
        for indice, linha_desc in enumerate(linhas_desc[:2]):
            texto_desc = renderizar_espacado(fonte_desc, linha_desc, (190, 205, 230))
            tela.blit(texto_desc, (exibido.x + 14,
                                   exibido.y + 31 + indice * fonte_desc.get_linesize()))


def tratar_clique(posicao, selecao, registrar_pulso):
    for i, desafio in enumerate(_dados(selecao)):
        botao = pygame.Rect(395, 158 + i * 70, 560, 58)
        if botao.collidepoint(posicao):
            selecao["desafio_selecionado"] = desafio[0]
            registrar_pulso(("desafio", desafio[0]))
            return True
    return False
