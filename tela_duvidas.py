"""Conteúdo e desenho do painel de dúvidas do menu inicial."""

from texto_ui import fonte_pixel, renderizar_espacado


def desenhar(tela):
    linhas = [
        "CONTROLES",
        "Use as setas para cima e para baixo para mudar de faixa.",
        "Pressione ESPAÇO para ativar uma aceleração curta.",
        "PERGUNTAS",
        "Clique em uma resposta antes que o tempo de 10 segundos termine.",
        "Respostas corretas dão créditos conforme a dificuldade da pergunta.",
        "ITENS DA PISTA",
        "Óleo reduz sua velocidade. O escudo protege contra esse efeito.",
        "Boost aumenta sua velocidade; escudo protege por tempo limitado.",
        "CRÉDITOS E MENU",
        "Use créditos para desbloquear cores e pistas na tela de seleção.",
        "Pressione ESC durante a corrida para voltar à seleção de carros.",
    ]
    for i, linha in enumerate(linhas):
        tamanho = 14 if linha.isupper() else 12
        tipo = fonte_pixel("assets/pixely[1].ttf", tamanho)
        texto = renderizar_espacado(tipo, linha, (235, 242, 255))
        while texto.get_width() > 700 and tamanho > 10:
            tamanho -= 1
            tipo = fonte_pixel("assets/pixely[1].ttf", tamanho)
            texto = renderizar_espacado(tipo, linha, (235, 242, 255))
        tela.blit(texto, (155, 168 + i * 22))
