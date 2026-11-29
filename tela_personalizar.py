"""Tela de personalização das cores dos carros."""

import pygame
from texto_ui import renderizar_espacado


def desenhar(tela, selecao, mouse, core):
    card = core.card_customizacao.get_rect(center=(622, 255))
    tela.blit(core.card_customizacao, card)
    familia = selecao["modelo"]
    cor = selecao["cor"] if selecao["cor"] in core.opcoes[familia] else list(core.opcoes[familia])[0]
    carro = pygame.transform.smoothscale(core.imagens_carros[familia][cor], (215, 85))
    tela.blit(carro, carro.get_rect(center=(622, 269)))
    for i, chave_cor in enumerate(core.opcoes[familia]):
        imagem = core.imagens_selecao[familia][chave_cor]
        retangulo = core.cores_rects[i]
        bloqueada = (not selecao.get("desbloquear_compras", False)
                     and chave_cor in core.CORES_PREMIUM
                     and chave_cor not in selecao.get("cores_desbloqueadas", set()))
        camada = pygame.Surface(retangulo.size, pygame.SRCALPHA)
        camada.fill((4, 9, 30, 155))
        tela.blit(camada, retangulo)
        selecionada = chave_cor == cor
        pygame.draw.rect(tela, (75, 236, 255) if selecionada else (57, 89, 160),
                         retangulo, 3 if selecionada else 1, border_radius=7)
        posicao = retangulo.center
        hover = retangulo.collidepoint(mouse)
        escala = 1.0 if bloqueada else (1.08 if hover else 1.0) * core.escala_pulso(("cor", chave_cor))
        exibida = pygame.transform.smoothscale(imagem, (int(125 * escala), int(72 * escala)))
        tela.blit(exibida, exibida.get_rect(center=posicao))
        if bloqueada:
            indicador = pygame.Surface((78, 38), pygame.SRCALPHA)
            indicador.fill((4, 9, 30, 220))
            tela.blit(indicador, indicador.get_rect(center=posicao))
            tela.blit(core.imagem_cadeado,
                      core.imagem_cadeado.get_rect(center=(posicao[0] - 25, posicao[1])))
            preco = renderizar_espacado(core.fonte_pixel(16), str(core.PRECOS_CORES[chave_cor]),
                                        (255, 225, 105))
            tela.blit(preco, preco.get_rect(center=(posicao[0] + 1, posicao[1])))
            tela.blit(core.imagem_moeda_premium,
                      core.imagem_moeda_premium.get_rect(center=(posicao[0] + 27, posicao[1])))
        core._desenhar_rotulo(tela, core.NOMES_CORES[chave_cor],
                              (posicao[0], retangulo.bottom + 17), retangulo.width - 8, 16, 2)


def tratar_clique(posicao, selecao, core):
    familia = selecao["modelo"]
    for i, cor in enumerate(core.opcoes[familia]):
        if not core.cores_rects[i].collidepoint(posicao):
            continue
        desbloqueadas = selecao.setdefault("cores_desbloqueadas", set())
        if cor in core.CORES_PREMIUM and cor not in desbloqueadas:
            if selecao.get("desbloquear_compras", False):
                desbloqueadas.add(cor)
            else:
                preco = core.PRECOS_CORES[cor]
                if selecao.get("creditos", 0) < preco:
                    core.registrar_pulso(("cor_bloqueada", cor))
                    return True
                selecao["creditos"] -= preco
                desbloqueadas.add(cor)
        core.registrar_pulso(("cor", cor))
        selecao["cor"] = cor
        return True
    return False
