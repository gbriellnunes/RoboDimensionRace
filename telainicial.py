import pygame
from texto_ui import fonte_pixel as carregar_fonte_pixel, renderizar_espacado

# Carrega as imagens do menu
fundo = pygame.image.load(
    "assets/fundo_tela_inicial.png"
).convert()

logo = pygame.image.load(
    "assets/logo.png"
).convert_alpha()

botao_start = pygame.image.load(
    "assets/botao_start.png"
).convert_alpha()

botao_config = pygame.image.load(
    "assets/botao_config.png"
).convert_alpha()

botao_duvidas = pygame.image.load(
    "assets/botao_duvidas.png"
).convert_alpha()

# Redimensionamento
fundo = pygame.transform.scale(fundo, (1000, 600))
logo = pygame.transform.smoothscale(logo, (800, 480))

botao_start = pygame.transform.scale(botao_start, (301, 86))
botao_config = pygame.transform.scale(botao_config, (260, 74))
botao_duvidas = pygame.transform.scale(botao_duvidas, (260, 74))

# Posições
pos_config = (210, 490)
pos_start = (510, 490)
pos_duvidas = (810, 490)

rect_start = botao_start.get_rect(center=pos_start)
rect_config = botao_config.get_rect(center=pos_config)
rect_duvidas = botao_duvidas.get_rect(center=pos_duvidas)
rect_fechar_painel = pygame.Rect(420, 465, 160, 58)
rect_alternar_tela = pygame.Rect(250, 195, 500, 62)
rect_desbloquear_compras = pygame.Rect(250, 275, 500, 62)
painel_atual = None
tela_cheia = False


def desenhar_hover(tela, imagem, posicao, mouse, aumento=1.10):
    retangulo = imagem.get_rect(center=posicao)
    passou_mouse = retangulo.collidepoint(mouse)

    escala = aumento if passou_mouse else 1.0
    subir = 5 if passou_mouse else 0

    largura = int(imagem.get_width() * escala)
    altura = int(imagem.get_height() * escala)

    imagem_hover = pygame.transform.scale(
        imagem, (largura, altura)
    )

    nova_posicao = (posicao[0], posicao[1] - subir)

    tela.blit(
        imagem_hover,
        imagem_hover.get_rect(center=nova_posicao)
    )


def desenhar_inicio(tela, mouse, desbloquear_compras=False):
    tela.blit(fundo, (0, 0))

    camada_escura = pygame.Surface((1000, 600))
    camada_escura.fill((0, 0, 0))
    camada_escura.set_alpha(170)
    tela.blit(camada_escura, (0, 0))

    tela.blit(logo, logo.get_rect(center=(500, 230)))

    desenhar_hover(tela, botao_config, pos_config, mouse, 1.12)
    desenhar_hover(tela, botao_start, pos_start, mouse, 1.12)
    desenhar_hover(tela, botao_duvidas, pos_duvidas, mouse, 1.12)

    if painel_atual:
        _desenhar_painel(tela, mouse, desbloquear_compras)


def verificar_clique(posicao):
    global painel_atual
    if painel_atual == "configuracoes":
        if rect_alternar_tela.collidepoint(posicao):
            return "alternar_tela"
        if rect_desbloquear_compras.collidepoint(posicao):
            return "alternar_compras"
        if rect_fechar_painel.collidepoint(posicao):
            painel_atual = None
        return None
    if painel_atual == "duvidas":
        if rect_fechar_painel.collidepoint(posicao):
            painel_atual = None
        return None
    if rect_start.collidepoint(posicao):
        return "iniciar"
    if rect_config.collidepoint(posicao):
        painel_atual = "configuracoes"
        return None
    if rect_duvidas.collidepoint(posicao):
        painel_atual = "duvidas"
        return None
    return None


def fechar_painel():
    global painel_atual
    painel_atual = None


def definir_tela_cheia(ativa):
    global tela_cheia
    tela_cheia = bool(ativa)


def _desenhar_painel(tela, mouse, desbloquear_compras=False):
    painel = pygame.Rect(115, 82, 770, 455)
    camada = pygame.Surface(painel.size, pygame.SRCALPHA)
    camada.fill((3, 8, 28, 238))
    tela.blit(camada, painel)
    pygame.draw.rect(tela, (70, 220, 255), painel, 3, border_radius=12)
    titulo = "DÚVIDAS" if painel_atual == "duvidas" else "CONFIGURAÇÕES"
    fonte = carregar_fonte_pixel("assets/pixely[1].ttf", 30)
    imagem_titulo = renderizar_espacado(fonte, titulo, (100, 240, 255))
    tela.blit(imagem_titulo, imagem_titulo.get_rect(center=(500, 130)))

    if painel_atual == "duvidas":
        import tela_duvidas
        tela_duvidas.desenhar(tela)
    else:
        import tela_configuracoes
        tela_configuracoes.desenhar(
            tela, mouse, tela_cheia, desbloquear_compras,
            rect_alternar_tela, rect_desbloquear_compras, _desenhar_botao_painel)

    _desenhar_botao_painel(tela, "VOLTAR", rect_fechar_painel, mouse)


def _desenhar_botao_painel(tela, rotulo, retangulo, mouse):
    hover = retangulo.collidepoint(mouse)
    fundo_botao = (23, 68, 110) if hover else (12, 34, 69)
    borda = (100, 240, 255) if hover else (60, 155, 205)
    pygame.draw.rect(tela, fundo_botao, retangulo, border_radius=8)
    pygame.draw.rect(tela, borda, retangulo, 2, border_radius=8)
    fonte = carregar_fonte_pixel("assets/pixely[1].ttf", 14)
    texto = renderizar_espacado(fonte, rotulo, (245, 248, 255))
    tela.blit(texto, texto.get_rect(center=retangulo.center))
