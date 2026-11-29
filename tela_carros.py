"""Escolha visual do modelo do carro."""

import pygame


def desenhar(tela, selecao, mouse, core):
    for familia, retangulo in core.cards.items():
        selecionado = selecao["modelo"] == familia
        imagem_card = core.card_modelo_selecionado if selecionado else core.card_modelo_vazio
        hover = retangulo.collidepoint(mouse)
        escala = (1.025 if hover else 1.0) * core.escala_pulso(("modelo", familia))
        imagem_card = pygame.transform.smoothscale(
            imagem_card, (int(imagem_card.get_width() * escala),
                          int(imagem_card.get_height() * escala)))
        card_rect = imagem_card.get_rect(center=retangulo.center)
        tela.blit(imagem_card, card_rect)
        cor_atual = selecao["cor"]
        if cor_atual not in core.opcoes[familia]:
            cor_atual = list(core.opcoes[familia])[0]
        imagem_carro = pygame.transform.smoothscale(
            core.imagens_carros[familia][cor_atual], (170, 70))
        y_carro = retangulo.centery + (18 if selecionado else 1)
        tela.blit(imagem_carro, imagem_carro.get_rect(center=(retangulo.centerx, y_carro)))


def tratar_clique(posicao, selecao, core):
    for familia, retangulo in core.cards.items():
        if retangulo.collidepoint(posicao):
            core.registrar_pulso(("modelo", familia))
            selecao["modelo"] = familia
            selecao["cor"] = list(core.opcoes[familia].keys())[0]
            return True
    return False
