"""Controles e instruções do painel de configurações."""

from texto_ui import fonte_pixel, renderizar_espacado


def desenhar(tela, mouse, tela_cheia, desbloquear_compras,
             rect_alternar_tela, rect_desbloquear_compras, desenhar_botao):
    rotulo = "TELA CHEIA: LIGADA" if tela_cheia else "TELA CHEIA: DESLIGADA"
    desenhar_botao(tela, rotulo, rect_alternar_tela, mouse)
    rotulo_compras = "DESBLOQUEAR COMPRAS: ON" if desbloquear_compras else "DESBLOQUEAR COMPRAS: OFF"
    desenhar_botao(tela, rotulo_compras, rect_desbloquear_compras, mouse)
    tipo = fonte_pixel("assets/pixely[1].ttf", 14)
    texto = renderizar_espacado(
        tipo, "ON: cores e pistas gratuitas. OFF: preços normais.", (210, 225, 245))
    tela.blit(texto, texto.get_rect(center=(500, 370)))
