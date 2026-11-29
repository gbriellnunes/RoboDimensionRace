import pygame
import sys
from texto_ui import (
    fonte_pixel as carregar_fonte_pixel,
    medir_espacado,
    quebrar_linhas,
    renderizar_espacado,
)
import math

# ==================================================
# CONFIGURAÇÕES
# ==================================================

LARGURA = 1000
ALTURA = 600


# ==================================================
# FUNÇÕES AUXILIARES
# ==================================================

def ajustar_imagem(imagem, largura, altura):
    proporcao = min(
        largura / imagem.get_width(),
        altura / imagem.get_height()
    )

    tamanho = (
        int(imagem.get_width() * proporcao),
        int(imagem.get_height() * proporcao)
    )

    return pygame.transform.smoothscale(imagem, tamanho)


def carregar(caminho):
    return pygame.image.load(caminho).convert_alpha()


def desenhar_hover(tela, imagem, posicao, mouse, aumento=1.08):
    retangulo = imagem.get_rect(center=posicao)
    passou_mouse = retangulo.collidepoint(mouse)

    escala = aumento if passou_mouse else 1.0
    subir = 4 if passou_mouse else 0

    largura = int(imagem.get_width() * escala)
    altura = int(imagem.get_height() * escala)

    imagem_hover = pygame.transform.smoothscale(
        imagem, (largura, altura)
    )

    tela.blit(
        imagem_hover,
        imagem_hover.get_rect(
            center=(posicao[0], posicao[1] - subir)
        )
    )


# Pulso curto depois do clique, compartilhado pelos controles desta tela.
_pulso = {"inicio": 0, "alvo": None}


def registrar_pulso(alvo):
    _pulso["inicio"] = pygame.time.get_ticks()
    _pulso["alvo"] = alvo


def escala_pulso(alvo):
    decorrido = pygame.time.get_ticks() - _pulso["inicio"]
    if alvo != _pulso["alvo"] or decorrido >= 260:
        return 1.0
    onda = math.sin((decorrido / 260) * math.pi)
    return 1.0 + 0.11 * onda


def tirar_saturacao(imagem, intensidade=0.35):
    imagem_cinza = pygame.transform.grayscale(imagem)

    imagem_cinza.set_alpha(
        int((1 - intensidade) * 255)
    )

    resultado = imagem.copy()
    resultado.blit(imagem_cinza, (0, 0))

    return resultado


# ==================================================
# FUNDO E ELEMENTOS
# ==================================================

fundo = pygame.transform.scale(
    pygame.image.load("assets/fundo_opcoes.png").convert(),
    (LARGURA, ALTURA)
)

painel_lateral = pygame.transform.smoothscale(carregar("assets/painel_lateral.png"), (500, ALTURA))
logo_lateral = ajustar_imagem(carregar("assets/logo.png"), 284, 184)
cabecalho_personalizar = ajustar_imagem(carregar("assets/personalizar.png"), 310, 78)
cabecalho_pistas = ajustar_imagem(carregar("assets/pistas.png"), 310, 78)
cabecalho_estatisticas = ajustar_imagem(carregar("assets/estatisticas.png"), 310, 78)
cabecalho_desafios = ajustar_imagem(carregar("assets/desafios.png"), 310, 78)

texto_escolha = ajustar_imagem(
    carregar("assets/texto_escolha_seu_carro.png"),
    520, 85
)

card_vazio = carregar("assets/card_vazio.png")
card_selecionado = carregar("assets/card_selecionado.png")
card_modelo_vazio = pygame.transform.smoothscale(card_vazio, (240, 140))
card_modelo_selecionado = pygame.transform.smoothscale(card_selecionado, (270, 160))
card_customizacao = pygame.transform.smoothscale(card_selecionado, (320, 210))

PISTAS = {
    "pista_80": ("ANOS 80", "assets/pista_80.png"),
    "pista_oeste": ("VELHO OESTE", "assets/pista_oeste.png"),
    "pista_cidade": ("CIDADE FUTURISTA", "assets/pista_cidade.png"),
    "pista_alienigena": ("PLANETA ALIENIGENA", "assets/pista_alienigena.png"),
}
PRECOS_PISTAS = {"pista_cidade": 30, "pista_alienigena": 50}

pistas_imagens = {
    chave: pygame.transform.smoothscale(carregar(caminho), (230, 130))
    for chave, (_, caminho) in PISTAS.items()
}

pistas_rects = {
    chave: pygame.Rect(390 + (i % 2) * 245, 180 + (i // 2) * 155, 230, 130)
    for i, chave in enumerate(PISTAS)
}

# BOTÃO INICIAR CORRIDA - tamanho aumentado
botao_iniciar = ajustar_imagem(
    carregar("assets/botao_iniciar_corrida.png"),
    320, 82
)


# ==================================================
# MODELOS E CORES DOS CARROS
# ==================================================

opcoes = {
    "AZUL": {
        "azul": ("carro_azul", "selecao_azul"),
        "cianinho": ("carro_ciano", "selecao_ciano"),
        "roxinho": ("carro_roxo", "selecao_roxo"),
        "glamour_perfeito": ("carro_azul_premium", "selecao_azul_premium")
    },

    "VERMELHO": {
        "vermelho": ("carro_vermelho", "selecao_vermelho"),
        "rosacea": ("carro_rosa", "selecao_rosa"),
        "laranjinha": ("carro_laranja", "selecao_laranja"),
        "chique_perfeito": ("carro_vermelho_premium", "selecao_vermelho_premium")
    },

    "VERDE": {
        "verde": ("carro_verde", "selecao_verde"),
        "palmeiras": ("carro_verde_claro", "selecao_verde_claro"),
        "canarinho": ("carro_amarelo", "selecao_amarelo"),
        "patria_amada_brasil": ("carro_verde_premium", "selecao_verde_premium")
    }
}

NOMES_CORES = {
    "azul": "AZUL", "cianinho": "CIANINHO", "roxinho": "ROXINHO",
    "glamour_perfeito": "SUPER BLUE",
    "vermelho": "VERMELHO", "rosacea": "ROSÁCEA", "laranjinha": "LARANJINHA",
    "chique_perfeito": "PLASMA NEON",
    "verde": "VERDE", "palmeiras": "PALMEIRAS", "canarinho": "CANARINHO",
    "patria_amada_brasil": "PÁTRIA AMADA BRASIL",
}


# ==================================================
# CARREGAR IMAGENS DOS CARROS
# ==================================================

imagens_carros = {}
imagens_carros_apagadas = {}
imagens_selecao = {}

for familia, cores in opcoes.items():

    pasta = "assets/carro_" + familia.lower() + "/"

    imagens_carros[familia] = {}
    imagens_carros_apagadas[familia] = {}
    imagens_selecao[familia] = {}

    for cor, arquivos in cores.items():

        arquivo_carro, arquivo_selecao = arquivos

        imagem_carro = ajustar_imagem(
            carregar(pasta + arquivo_carro + ".png"),
            210, 140
        )

        imagens_carros[familia][cor] = imagem_carro

        imagens_carros_apagadas[familia][cor] = tirar_saturacao(
            imagem_carro, 0.76
        )

        imagens_selecao[familia][cor] = ajustar_imagem(
            carregar(pasta + arquivo_selecao + ".png"),
            105, 60
        )


# ==================================================
# MENU LATERAL
# ==================================================

arquivos_menu = {
    "CREDITOS": "assets/creditos.png",
    "PERSONALIZAR": "assets/personalizar.png",
    "PISTAS": "assets/pistas.png",
    "ESTATISTICAS": "assets/estatisticas.png",
    "DESAFIOS": "assets/desafios.png",
    "VOLTAR": "assets/voltar.png"
}

ordem_menu = [
    "CREDITOS",
    "PERSONALIZAR",
    "PISTAS",
    "ESTATISTICAS",
    "DESAFIOS",
    "VOLTAR"
]

imagens_menu = {}

for nome, caminho in arquivos_menu.items():
    imagens_menu[nome] = ajustar_imagem(
        carregar(caminho), 245, 65
    )

# Seis botões distribuídos verticalmente abaixo do logo.
posicoes_menu = {
    nome: (145, 210 + i * 68)
    for i, nome in enumerate(ordem_menu)
}


# CARDS - todos um pouco mais para cima
cards = {
    "AZUL": pygame.Rect(490, 155, 270, 170),
    "VERMELHO": pygame.Rect(325, 325, 270, 155),
    "VERDE": pygame.Rect(655, 325, 270, 155)
}

cores_rects = [
    pygame.Rect(340, 380, 130, 85),
    pygame.Rect(480, 380, 130, 85),
    pygame.Rect(620, 380, 130, 85),
    pygame.Rect(760, 380, 130, 85)
]

PRECOS_CORES = {
    "glamour_perfeito": 25,
    "chique_perfeito": 25,
    "roxinho": 15,
    "canarinho": 15,
    "laranjinha": 15,
    "patria_amada_brasil": 15,
}
CORES_PREMIUM = set(PRECOS_CORES)
imagem_cadeado = ajustar_imagem(carregar("assets/cadeado.png"), 25, 29)
imagem_moeda_premium = pygame.transform.smoothscale(carregar("assets/credito.png"), (22, 22))


def _desenhar_rotulo(tela, rotulo, centro, largura_maxima, tamanho, max_linhas=2):
    palavras = rotulo.split()
    for tamanho_fonte in range(tamanho, 10, -1):
        tipo = fonte_pixel(tamanho_fonte)
        linhas = []
        linha = ""
        for palavra in palavras:
            candidato = (linha + " " + palavra).strip()
            if linha and medir_espacado(tipo, candidato) > largura_maxima:
                linhas.append(linha)
                linha = palavra
            else:
                linha = candidato
        if linha:
            linhas.append(linha)
        if len(linhas) <= max_linhas and all(medir_espacado(tipo, l) <= largura_maxima for l in linhas):
            break

    altura_linha = tipo.get_linesize()
    y_inicio = centro[1] - (len(linhas) - 1) * altura_linha / 2
    for i, linha in enumerate(linhas):
        texto = renderizar_espacado(tipo, linha, (245, 248, 255))
        tela.blit(texto, texto.get_rect(center=(centro[0], int(y_inicio + i * altura_linha))))


# ==================================================
# DESENHAR CARROS E CARDS
# ==================================================

def desenhar_carros(tela, selecao, mouse):
    import tela_carros
    tela_carros.desenhar(tela, selecao, mouse, sys.modules[__name__])


def _estatisticas_sessao(selecao):
    valores = {
        "corridas": 0, "vitorias": 0, "derrotas": 0,
        "perguntas_respondidas": 0, "perguntas_corretas": 0,
        "perguntas_erradas": 0, "perguntas_esgotadas": 0,
        "creditos_perguntas": 0,
    }
    valores.update(selecao.setdefault("estatisticas", {}))
    selecao["estatisticas"] = valores
    return valores


def _desenhar_painel(tela, linhas):
    painel = pygame.Rect(375, 125, 600, 405)
    camada = pygame.Surface(painel.size, pygame.SRCALPHA)
    camada.fill((3, 8, 28, 220))
    tela.blit(camada, painel)
    pygame.draw.rect(tela, (60, 215, 255), painel, 2, border_radius=8)
    for i, linha in enumerate(linhas):
        tipo = fonte_pixel(16)
        texto = renderizar_espacado(tipo, linha, (238, 242, 255))
        tela.blit(texto, (410, 160 + i * 38))


def _desenhar_estatisticas(tela, selecao):
    import tela_estatisticas
    tela_estatisticas.desenhar(tela, selecao)


def _dados_desafios(selecao):
    import tela_desafios
    return tela_desafios._dados(selecao)


def _desenhar_desafios(tela, selecao, mouse):
    import tela_desafios
    tela_desafios.desenhar(tela, selecao, mouse, escala_pulso)


# ==================================================
# DESENHAR TELA DE ESCOLHA
# ==================================================

def desenhar_escolher_carro(tela, mouse, selecao):
    tela.blit(fundo, (0, 0))
    tela.blit(painel_lateral, (0, 0))
    tela.blit(
        logo_lateral,
        logo_lateral.get_rect(center=(110, 100))
    )

    modo = ("estatisticas" if selecao.get("vendo_estatisticas", False)
            else "desafios" if selecao.get("vendo_desafios", False)
            else "pistas" if selecao.get("selecionando_pista", False)
            else "personalizar" if selecao["personalizando"] else "carros")
    cabecalho = {"pistas": cabecalho_pistas, "personalizar": cabecalho_personalizar,
                 "estatisticas": cabecalho_estatisticas, "desafios": cabecalho_desafios,
                 "carros": texto_escolha}[modo]

    # Texto ESCOLHA SEU CARRO mais para cima
    cabecalho_pos = (610, 90) if modo != "carros" else (610, 75)
    tela.blit(cabecalho, cabecalho.get_rect(center=cabecalho_pos))

    for nome in ordem_menu:
        img = imagens_menu[nome]
        pos = posicoes_menu[nome]
        hover = img.get_rect(center=pos).collidepoint(mouse)
        ativo = ((nome == "PISTAS" and modo == "pistas") or
                 (nome == "PERSONALIZAR" and modo == "personalizar") or
                 (nome == "ESTATISTICAS" and modo == "estatisticas") or
                 (nome == "DESAFIOS" and modo == "desafios"))
        escala = (1.06 if hover else 1.0) * escala_pulso(nome.lower())
        img_hover = pygame.transform.smoothscale(
            img, (int(img.get_width() * escala), int(img.get_height() * escala))
        )
        tela.blit(img_hover, img_hover.get_rect(center=(pos[0], pos[1] - (2 if hover else 0))))
        if ativo:
            brilho = pygame.Surface(img_hover.get_size(), pygame.SRCALPHA)
            brilho.fill((255, 255, 255, 60))
            tela.blit(brilho, img_hover.get_rect(center=pos))

    # O saldo acompanha a escala e o deslocamento do botão CREDITOS.
    saldo = str(selecao.get("creditos", 0))
    for tamanho in range(19, 9, -1):
        fonte_saldo = fonte_pixel(tamanho)
        if fonte_saldo.size(saldo)[0] <= 43:
            break
    imagem_saldo = renderizar_espacado(fonte_saldo, saldo, (255, 219, 75))
    botao_creditos = imagens_menu["CREDITOS"]
    centro_botao = posicoes_menu["CREDITOS"]
    mouse_no_botao = botao_creditos.get_rect(center=centro_botao).collidepoint(mouse)
    escala_creditos = (1.06 if mouse_no_botao else 1.0) * escala_pulso("creditos")
    if escala_creditos != 1.0:
        imagem_saldo = pygame.transform.smoothscale(
            imagem_saldo,
            (max(1, int(imagem_saldo.get_width() * escala_creditos)),
             max(1, int(imagem_saldo.get_height() * escala_creditos)))
        )
    deslocamento_y = 2 if mouse_no_botao else 0
    centro_saldo = (
        centro_botao[0] + (61 - centro_botao[0]) * escala_creditos,
        centro_botao[1] - deslocamento_y
            + (centro_botao[1] - centro_botao[1]) * escala_creditos,
    )
    tela.blit(imagem_saldo, imagem_saldo.get_rect(center=centro_saldo))

    if modo == "pistas":
        import tela_pistas
        tela_pistas.desenhar(tela, selecao, mouse, sys.modules[__name__])

    elif modo == "personalizar":
        import tela_personalizar
        tela_personalizar.desenhar(tela, selecao, mouse, sys.modules[__name__])
    elif modo == "estatisticas":
        _desenhar_estatisticas(tela, selecao)
    elif modo == "desafios":
        _desenhar_desafios(tela, selecao, mouse)
    else:
        desenhar_carros(tela, selecao, mouse)

    # BOTÃO INICIAR CORRIDA - mais para cima e para a direita
    if modo not in ("estatisticas", "desafios"):
        desenhar_hover(
            tela,
            botao_iniciar,
            (835, 540),
            mouse,
            1.08 * escala_pulso("iniciar")
        )


# ==================================================
# VERIFICAR CLIQUES
# ==================================================

def verificar_clique(posicao, selecao):
    for nome in ordem_menu:
        retangulo = imagens_menu[nome].get_rect(
            center=posicoes_menu[nome]
        )
        if retangulo.collidepoint(posicao):
            registrar_pulso(nome.lower())
            if nome == "PERSONALIZAR":
                selecao["personalizando"] = not selecao["personalizando"]
                selecao["selecionando_pista"] = False
                selecao["vendo_estatisticas"] = False
                selecao["vendo_desafios"] = False
                return selecao, None
            elif nome == "PISTAS":
                selecao["selecionando_pista"] = not selecao.get("selecionando_pista", False)
                selecao["personalizando"] = False
                selecao["vendo_estatisticas"] = False
                selecao["vendo_desafios"] = False
                return selecao, None
            elif nome == "VOLTAR":
                return selecao, "inicio"
            elif nome == "CREDITOS":
                # O botão já está na interface; a tela de créditos pode ser
                # implementada depois sem alterar o desenho do menu.
                return selecao, None
            elif nome == "ESTATISTICAS":
                selecao["vendo_estatisticas"] = not selecao.get("vendo_estatisticas", False)
                selecao["vendo_desafios"] = False
                selecao["personalizando"] = False
                selecao["selecionando_pista"] = False
                return selecao, None
            elif nome == "DESAFIOS":
                selecao["vendo_desafios"] = not selecao.get("vendo_desafios", False)
                selecao["vendo_estatisticas"] = False
                selecao["personalizando"] = False
                selecao["selecionando_pista"] = False
                return selecao, None
            return selecao, None

    if selecao.get("vendo_estatisticas") or selecao.get("vendo_desafios"):
        if selecao.get("vendo_desafios"):
            import tela_desafios
            tela_desafios.tratar_clique(posicao, selecao, registrar_pulso)
        return selecao, None

    if selecao.get("selecionando_pista", False):
        import tela_pistas
        if tela_pistas.tratar_clique(posicao, selecao, sys.modules[__name__]):
            return selecao, None

    if selecao["personalizando"]:
        import tela_personalizar
        if tela_personalizar.tratar_clique(posicao, selecao, sys.modules[__name__]):
            return selecao, None

    elif not selecao.get("selecionando_pista", False):
        import tela_carros
        if tela_carros.tratar_clique(posicao, selecao, sys.modules[__name__]):
            return selecao, None

    # Área de clique acompanha a nova posição do botão
    retangulo_iniciar = botao_iniciar.get_rect(
        center=(835, 540)
    )

    if retangulo_iniciar.collidepoint(posicao):
        registrar_pulso("iniciar")
        return selecao, "corrida"

    return selecao, None


def fonte_pixel(tamanho):
    return carregar_fonte_pixel("assets/pixely[1].ttf", tamanho)
