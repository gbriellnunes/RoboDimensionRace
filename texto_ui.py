import pygame


ESCALA_FONTE = 1.12
ESCALA_FONTE_PEQUENA = 1.25
ESPACAMENTO_LETRAS = 1


def fonte_pixel(caminho, tamanho):
    escala = ESCALA_FONTE_PEQUENA if tamanho <= 18 else ESCALA_FONTE
    return pygame.font.Font(caminho, max(1, round(tamanho * escala)))


def renderizar_espacado(fonte, texto, cor, espacamento=ESPACAMENTO_LETRAS):
    texto = str(texto)
    larguras = [fonte.size(letra)[0] for letra in texto]
    largura = sum(larguras) + espacamento * max(0, len(texto) - 1)
    superficie = pygame.Surface((max(1, largura), fonte.get_linesize()), pygame.SRCALPHA)
    x = 0
    for letra, largura_letra in zip(texto, larguras):
        if letra != " ":
            imagem = fonte.render(letra, True, cor)
            y = (superficie.get_height() - imagem.get_height()) // 2
            superficie.blit(imagem, (x, y))
        x += largura_letra + espacamento
    return superficie


def medir_espacado(fonte, texto, espacamento=ESPACAMENTO_LETRAS):
    texto = str(texto)
    return sum(fonte.size(letra)[0] for letra in texto) + espacamento * max(0, len(texto) - 1)


def quebrar_linhas(texto, fonte, largura_maxima, espacamento=ESPACAMENTO_LETRAS):
    palavras = str(texto).split()
    linhas = []
    linha = ""
    for palavra in palavras:
        candidato = (linha + " " + palavra).strip()
        if linha and medir_espacado(fonte, candidato, espacamento) > largura_maxima:
            linhas.append(linha)
            linha = palavra
        else:
            linha = candidato
        if medir_espacado(fonte, linha, espacamento) > largura_maxima:
            fragmento = ""
            for caractere in linha:
                candidato_fragmento = fragmento + caractere
                if fragmento and medir_espacado(fonte, candidato_fragmento, espacamento) > largura_maxima:
                    linhas.append(fragmento)
                    fragmento = caractere
                else:
                    fragmento = candidato_fragmento
            linha = fragmento
    if linha:
        linhas.append(linha)
    return linhas or [""]
