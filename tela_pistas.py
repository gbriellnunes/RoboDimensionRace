"""Tela de seleção de pistas e compra de pistas bloqueadas."""

import pygame
from texto_ui import renderizar_espacado


def desenhar(tela, selecao, mouse, core):
    for chave, rect in core.pistas_rects.items():
        bloqueada = (not selecao.get("desbloquear_compras", False)
                     and chave in core.PRECOS_PISTAS
                     and chave not in selecao.get("pistas_desbloqueadas", set()))
        hover = rect.collidepoint(mouse)
        escala = 1.0 if bloqueada else (1.06 if hover else 1.0) * core.escala_pulso(("pista", chave))
        imagem = pygame.transform.smoothscale(
            core.pistas_imagens[chave], (int(rect.width * escala), int(rect.height * escala)))
        imagem_rect = imagem.get_rect(center=rect.center)
        tela.blit(imagem, imagem_rect)
        if bloqueada:
            centro = imagem_rect.center
            indicador = pygame.Surface((112, 48), pygame.SRCALPHA)
            indicador.fill((4, 9, 30, 220))
            tela.blit(indicador, indicador.get_rect(center=centro))
            tela.blit(core.imagem_cadeado, core.imagem_cadeado.get_rect(center=(centro[0] - 34, centro[1])))
            preco = renderizar_espacado(core.fonte_pixel(18), str(core.PRECOS_PISTAS[chave]), (255, 225, 105))
            tela.blit(preco, preco.get_rect(center=(centro[0] + 2, centro[1])))
            tela.blit(core.imagem_moeda_premium,
                      core.imagem_moeda_premium.get_rect(center=(centro[0] + 38, centro[1])))
        cor_borda = (75, 240, 255) if selecao.get("pista") == chave else (100, 120, 165)
        pygame.draw.rect(tela, cor_borda, imagem_rect,
                         4 if selecao.get("pista") == chave else 2, border_radius=3)
        if hover:
            pygame.draw.rect(tela, (255, 255, 255), imagem_rect, 2)
        core._desenhar_rotulo(tela, core.PISTAS[chave][0],
                              (rect.centerx, rect.bottom + 15), rect.width - 8, 16, max_linhas=2)


def tratar_clique(posicao, selecao, core):
    for chave, retangulo in core.pistas_rects.items():
        if not retangulo.collidepoint(posicao):
            continue
        desbloqueadas = selecao.setdefault("pistas_desbloqueadas", set())
        if chave in core.PRECOS_PISTAS and chave not in desbloqueadas:
            if selecao.get("desbloquear_compras", False):
                desbloqueadas.add(chave)
            else:
                preco = core.PRECOS_PISTAS[chave]
                if selecao.get("creditos", 0) < preco:
                    core.registrar_pulso(("pista_bloqueada", chave))
                    return True
                selecao["creditos"] -= preco
                desbloqueadas.add(chave)
        selecao["pista"] = chave
        core.registrar_pulso(("pista", chave))
        return True
    return False
