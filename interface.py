import pygame
import random
import math
import sys
from texto_ui import fonte_pixel as carregar_fonte_pixel, renderizar_espacado

# ============================================================
# VIAGEM DIMENSIONAL
# Jogo de corrida em Pygame - requer: pip install pygame
# ============================================================

pygame.init()

LARGURA, ALTURA = 1180, 760
TELA = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Viagem Dimensional")
RELOGIO = pygame.time.Clock()

# Cores
FUNDO = (10, 12, 32)
PAINEL = (20, 25, 57)
PAINEL_CLARO = (31, 39, 79)
BRANCO = (242, 245, 255)
CINZA = (160, 170, 205)
CIANO = (67, 225, 255)
ROXO = (165, 105, 255)
ROSA = (255, 91, 173)
VERDE = (92, 242, 157)
AMARELO = (255, 211, 92)
VERMELHO = (255, 93, 106)
AZUL = (75, 155, 255)

FONTE = carregar_fonte_pixel("assets/pixely[1].ttf", 22)
FONTE_M = carregar_fonte_pixel("assets/pixely[1].ttf", 28)
FONTE_G = carregar_fonte_pixel("assets/pixely[1].ttf", 43)
FONTE_P = carregar_fonte_pixel("assets/pixely[1].ttf", 17)

ROBOS = [
    {"nome": "NOVA", "cor": VERMELHO},
    {"nome": "QUANTUM", "cor": VERDE},
    {"nome": "COSMO", "cor": AZUL},
]
CHEGADA = 30

PERGUNTAS = [
    ("Qual é o maior planeta do Sistema Solar?", ["Terra", "Júpiter", "Saturno", "Marte"], 1),
    ("Em que ano ocorreu a Proclamação da República no Brasil?", ["1822", "1888", "1889", "1891"], 2),
    ("Qual é o maior oceano do planeta?", ["Atlântico", "Índico", "Ártico", "Pacífico"], 3),
    ("Qual elemento químico é representado pela letra O?", ["Ouro", "Oxigênio", "Ósmio", "Prata"], 1),
    ("Qual país tem a maior população atualmente?", ["Índia", "Estados Unidos", "Brasil", "Japão"], 0),
    ("Quem escreveu Dom Casmurro?", ["José de Alencar", "Carlos Drummond", "Machado de Assis", "Monteiro Lobato"], 2),
    ("Qual é a capital do Canadá?", ["Toronto", "Vancouver", "Ottawa", "Montreal"], 2),
    ("Quantos lados tem um hexágono?", ["5", "6", "7", "8"], 1),
    ("Qual destes animais é um mamífero que põe ovos?", ["Golfinho", "Ornitorrinco", "Morcego", "Coala"], 1),
    ("Em qual continente fica o Egito?", ["Ásia", "Europa", "África", "Oceania"], 2),
    ("Qual é o resultado de 9 x 8?", ["63", "72", "81", "64"], 1),
    ("Qual destes é um bioma brasileiro?", ["Savana africana", "Tundra", "Caatinga", "Taiga"], 2),
]

# Estado do jogo
estado = "menu"       # menu, escolha, jogo, pergunta, fim
jogador = 0
posicoes = [0, 0, 0]
bonus = {}
rodada = 1
vez = 0
dado = 1
animando_dado = False
tempo_animacao = 0
mensagem = "Escolha seu explorador e atravesse os portais!"
mensagem_cor = CIANO
pergunta_atual = None
resposta_feedback = ""
estatisticas = {"perguntas": 0, "acertos": 0, "creditos": 0}
historico = []
vencedor = None
botoes = {}
estrelas = [(random.randrange(LARGURA), random.randrange(ALTURA),
             random.choice([1, 1, 1, 2])) for _ in range(100)]


def texto(superficie, conteudo, fonte, cor, x, y, centro=False):
    img = renderizar_espacado(fonte, conteudo, cor)
    rect = img.get_rect()
    if centro:
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)
    superficie.blit(img, rect)
    return rect


def botao(nome, rect, rotulo, cor=ROXO, habilitado=True):
    botoes[nome] = pygame.Rect(rect)
    r = botoes[nome]
    cor_atual = cor if habilitado else (75, 78, 100)
    pygame.draw.rect(TELA, cor_atual, r, border_radius=13)
    pygame.draw.rect(TELA, (220, 225, 255), r, 2, border_radius=13)
    texto(TELA, rotulo, FONTE_M, BRANCO, r.centerx, r.centery, True)


def fundo_espacial():
    TELA.fill(FUNDO)
    # Nebulosas suaves
    pygame.draw.circle(TELA, (27, 20, 67), (120, 120), 190)
    pygame.draw.circle(TELA, (19, 45, 76), (1060, 590), 230)
    pygame.draw.circle(TELA, (45, 20, 75), (850, 80), 130)
    for x, y, raio in estrelas:
        pygame.draw.circle(TELA, (100 + raio * 35, 115 + raio * 30, 180 + raio * 25),
                           (x, y), raio)


def painel(rect, cor=PAINEL):
    pygame.draw.rect(TELA, cor, rect, border_radius=18)
    pygame.draw.rect(TELA, (70, 85, 145), rect, 2, border_radius=18)


def desenhar_portal(x, y, escala=1):
    for i in range(5):
        raio = int((44 - i * 6) * escala)
        pygame.draw.ellipse(TELA, (int(70 + i * 22), int(70 + i * 12), 255),
                            (x - raio, y - int(raio * 1.35), raio * 2, int(raio * 2.7)), 3)
    pygame.draw.ellipse(TELA, (15, 20, 55),
                        (x - int(22 * escala), y - int(30 * escala),
                         int(44 * escala), int(60 * escala)))


def criar_bonus():
    casas = random.sample(range(2, CHEGADA), 12)
    tipos = [1, 1, 1, 1, 3, 3, 3, 3, 7, 7, 7, 7]
    random.shuffle(tipos)
    return dict(zip(casas, tipos))


def iniciar_jogo(escolha):
    global jogador, posicoes, bonus, rodada, vez, estado, mensagem
    global mensagem_cor, vencedor, historico, estatisticas, dado
    jogador = escolha
    posicoes = [0, 0, 0]
    bonus = criar_bonus()
    rodada = 1
    vez = 0
    dado = 1
    vencedor = None
    historico = []
    estatisticas = {"perguntas": 0, "acertos": 0, "creditos": 0}
    estado = "jogo"
    mensagem = "Sua nave está pronta. Clique em LANÇAR DADO!"
    mensagem_cor = CIANO


def caminho_casas():
    # Caminho sinuoso com 30 posições, da esquerda para a direita e voltando.
    pontos = []
    margem_x, margem_y = 90, 185
    largura = 700
    altura = 390
    for i in range(CHEGADA + 1):
        linha = i // 10
        coluna = i % 10
        if linha % 2 == 1:
            coluna = 9 - coluna
        x = margem_x + coluna * (largura / 9)
        y = margem_y + linha * (altura / 3)
        # Pequeno deslocamento para dar sensação de trilha dimensional
        y += math.sin(i * 0.8) * 13
        pontos.append((int(x), int(y)))
    return pontos


PONTOS = caminho_casas()


def desenhar_trilha():
    # Linha de energia ligando as casas
    pygame.draw.lines(TELA, (45, 65, 125), False, PONTOS, 13)
    pygame.draw.lines(TELA, (80, 190, 235), False, PONTOS, 3)

    for i, (x, y) in enumerate(PONTOS):
        if i == 0:
            cor = VERDE
        elif i == CHEGADA:
            cor = AMARELO
        elif i in bonus:
            cor = {1: CIANO, 3: ROSA, 7: AMARELO}[bonus[i]]
        else:
            cor = (76, 91, 145)
        pygame.draw.circle(TELA, (10, 14, 39), (x, y), 19)
        pygame.draw.circle(TELA, cor, (x, y), 15, 3)
        if i in bonus:
            texto(TELA, f"+{bonus[i]}", FONTE_P, BRANCO, x, y, True)
        elif i == 0:
            texto(TELA, "S", FONTE_P, BRANCO, x, y, True)
        elif i == CHEGADA:
            texto(TELA, "F", FONTE_P, BRANCO, x, y, True)
        else:
            texto(TELA, str(i), FONTE_P, CINZA, x, y, True)


def desenhar_naves():
    # Desloca os três marcadores para que não fiquem exatamente sobrepostos.
    deslocamentos = [(-10, -10), (10, -10), (0, 12)]
    for indice, robo in enumerate(ROBOS):
        x, y = PONTOS[posicoes[indice]]
        dx, dy = deslocamentos[indice]
        x += dx
        y += dy
        pygame.draw.circle(TELA, (5, 8, 25), (x, y), 13)
        pygame.draw.circle(TELA, robo["cor"], (x, y), 10)
        pygame.draw.circle(TELA, BRANCO, (x, y), 10, 2)
        # Pequena ponta de nave
        pygame.draw.polygon(TELA, BRANCO,
                            [(x, y - 7), (x - 4, y + 4), (x + 4, y + 4)])


def desenhar_dado(valor, x, y):
    rect = pygame.Rect(x - 35, y - 35, 70, 70)
    pygame.draw.rect(TELA, (235, 240, 255), rect, border_radius=13)
    pygame.draw.rect(TELA, CIANO, rect, 3, border_radius=13)
    posicoes_pontos = {
        1: [(0, 0)],
        2: [(-16, -16), (16, 16)],
        3: [(-16, -16), (0, 0), (16, 16)],
        4: [(-16, -16), (16, -16), (-16, 16), (16, 16)],
        5: [(-16, -16), (16, -16), (0, 0), (-16, 16), (16, 16)],
    }
    for dx, dy in posicoes_pontos[valor]:
        pygame.draw.circle(TELA, (30, 38, 80), (x + dx, y + dy), 5)


def desenhar_menu():
    fundo_espacial()
    desenhar_portal(250, 360, 2.2)
    desenhar_portal(930, 360, 2.2)
    texto(TELA, "VIAGEM", FONTE_G, BRANCO, LARGURA // 2, 190, True)
    texto(TELA, "DIMENSIONAL", FONTE_G, CIANO, LARGURA // 2, 245, True)
    texto(TELA, "Uma corrida por universos desconhecidos", FONTE, CINZA,
          LARGURA // 2, 310, True)
    botao("comecar", (440, 410, 300, 68), "INICIAR JORNADA", ROXO)
    texto(TELA, "30 portais  •  dados  •  desafios  •  bônus cósmicos",
          FONTE_P, BRANCO, LARGURA // 2, 520, True)
    texto(TELA, "Use o mouse para jogar", FONTE_P, CINZA,
          LARGURA // 2, 555, True)


def desenhar_escolha():
    fundo_espacial()
    texto(TELA, "ESCOLHA SUA NAVE", FONTE_G, BRANCO, LARGURA // 2, 115, True)
    texto(TELA, "Você será o explorador que tentará chegar primeiro ao portal final.",
          FONTE, CINZA, LARGURA // 2, 175, True)
    opcoes = [
        ("nova", 180, VERMELHO, "NOVA", "Exploradora escarlate"),
        ("quantum", 470, VERDE, "QUANTUM", "Viajante esmeralda"),
        ("cosmo", 760, AZUL, "COSMO", "Navegador cósmico"),
    ]
    for chave, x, cor, nome, subtitulo in opcoes:
        painel((x, 270, 240, 250))
        desenhar_portal(x + 120, 365, 1.0)
        pygame.draw.circle(TELA, cor, (x + 120, 365), 13)
        texto(TELA, nome, FONTE_M, cor, x + 120, 430, True)
        texto(TELA, subtitulo, FONTE_P, CINZA, x + 120, 463, True)
        botao(chave, (x + 25, 545, 190, 55), "ESCOLHER", cor)
    texto(TELA, "Os outros dois exploradores serão controlados pelo computador.",
          FONTE_P, CINZA, LARGURA // 2, 640, True)


def desenhar_jogo():
    fundo_espacial()
    texto(TELA, "VIAGEM DIMENSIONAL", FONTE_M, CIANO, 35, 25)
    texto(TELA, f"RODADA {rodada}", FONTE, BRANCO, 35, 65)

    # Área da trilha
    painel((25, 115, 820, 540))
    desenhar_trilha()
    desenhar_naves()

    # Painel lateral
    painel((870, 115, 285, 540))
    texto(TELA, "EXPLORADORES", FONTE_M, BRANCO, 895, 140)
    for i, robo in enumerate(ROBOS):
        y = 195 + i * 55
        pygame.draw.circle(TELA, robo["cor"], (908, y + 10), 10)
        nome = robo["nome"] + (" (VOCÊ)" if i == jogador else "")
        texto(TELA, nome, FONTE_P, BRANCO, 930, y)
        texto(TELA, f"{posicoes[i]}/{CHEGADA}", FONTE_P, CINZA, 1080, y)

    pygame.draw.line(TELA, (70, 85, 145), (895, 370), (1130, 370), 2)
    texto(TELA, "SEU STATUS", FONTE_M, BRANCO, 895, 390)
    texto(TELA, f"Créditos: {estatisticas['creditos']}", FONTE_P, AMARELO, 895, 435)
    texto(TELA, f"Perguntas: {estatisticas['perguntas']}", FONTE_P, CINZA, 895, 465)
    texto(TELA, f"Acertos: {estatisticas['acertos']}", FONTE_P, VERDE, 895, 495)
    texto(TELA, "BÔNUS", FONTE_M, BRANCO, 895, 535)
    texto(TELA, "+1 avança 1 casa", FONTE_P, CIANO, 895, 570)
    texto(TELA, "+3 exige desafio", FONTE_P, ROSA, 895, 595)
    texto(TELA, "+7 avança 7 casas", FONTE_P, AMARELO, 895, 620)

    # Barra de ação
    painel((25, 675, 1130, 65))
    texto(TELA, mensagem, FONTE_P, mensagem_cor, 45, 697)
    if estado == "jogo" and vez == jogador and not animando_dado:
        botao("lancar", (850, 685, 275, 45), "LANÇAR DADO", ROXO)
    elif estado == "jogo" and vez != jogador:
        texto(TELA, "O computador está viajando...", FONTE_P, AMARELO, 865, 697)


def desenhar_pergunta():
    desenhar_jogo()
    # Escurece o fundo e abre o painel da pergunta
    camada = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
    camada.fill((3, 5, 20, 205))
    TELA.blit(camada, (0, 0))
    painel((220, 145, 740, 470), (25, 30, 72))
    texto(TELA, "PORTAL DE DESAFIO", FONTE_G, ROSA, LARGURA // 2, 195, True)
    texto(TELA, "Responda corretamente para receber +8 casas!", FONTE, BRANCO,
          LARGURA // 2, 250, True)
    pergunta, alternativas, correta = pergunta_atual
    # Quebra a pergunta em linhas curtas
    palavras = pergunta.split()
    linhas, linha = [], ""
    for palavra in palavras:
        teste = (linha + " " + palavra).strip()
        if FONTE.size(teste)[0] > 630:
            linhas.append(linha)
            linha = palavra
        else:
            linha = teste
    if linha:
        linhas.append(linha)
    for i, trecho in enumerate(linhas):
        texto(TELA, trecho, FONTE_M, BRANCO, LARGURA // 2, 300 + i * 34, True)

    for i, alternativa in enumerate(alternativas):
        col = i % 2
        row = i // 2
        x = 280 + col * 330
        y = 405 + row * 75
        botao(f"resp_{i}", (x, y, 300, 55),
              f"{'ABCD'[i]}) {alternativa}", (76, 95, 170))
    if resposta_feedback:
        texto(TELA, resposta_feedback, FONTE_M, VERDE if "correta" in resposta_feedback.lower()
              else ROSA, LARGURA // 2, 570, True)


def desenhar_fim():
    fundo_espacial()
    desenhar_portal(590, 270, 2.0)
    texto(TELA, "JORNADA CONCLUÍDA!", FONTE_G, AMARELO, LARGURA // 2, 100, True)
    if vencedor == jogador:
        resultado = "VOCÊ FOI O PRIMEIRO A ATRAVESSAR!"
        cor = VERDE
    elif vencedor is None:
        resultado = "A jornada terminou."
        cor = BRANCO
    else:
        resultado = f"{ROBOS[vencedor]['nome']} chegou primeiro!"
        cor = ROBOS[vencedor]["cor"]
    texto(TELA, resultado, FONTE_M, cor, LARGURA // 2, 390, True)
    texto(TELA, f"Rodadas: {rodada}     Créditos: {estatisticas['creditos']}",
          FONTE, BRANCO, LARGURA // 2, 445, True)
    texto(TELA, f"Perguntas: {estatisticas['perguntas']}     Acertos: {estatisticas['acertos']}",
          FONTE, CINZA, LARGURA // 2, 480, True)
    botao("novamente", (440, 555, 300, 65), "JOGAR NOVAMENTE", ROXO)
    botao("sair_fim", (500, 640, 180, 48), "SAIR", (75, 90, 145))


def aplicar_movimento(indice, movimento):
    global mensagem, mensagem_cor, estado, pergunta_atual, resposta_feedback
    posicoes[indice] = min(CHEGADA, posicoes[indice] + movimento)
    nome = ROBOS[indice]["nome"]
    mensagem = f"{nome} avançou {movimento} casa(s)!"
    mensagem_cor = ROBOS[indice]["cor"]
    if posicoes[indice] in bonus:
        tipo = bonus[posicoes[indice]]
        bonus.pop(posicoes[indice])
        historico.append(f"{nome} encontrou um portal de bônus +{tipo}.")
        if tipo == 1:
            posicoes[indice] = min(CHEGADA, posicoes[indice] + 1)
            mensagem = f"{nome} encontrou um portal +1 e avançou mais uma casa!"
            mensagem_cor = CIANO
        elif tipo == 7:
            posicoes[indice] = min(CHEGADA, posicoes[indice] + 7)
            mensagem = f"{nome} encontrou um portal +7! Salto dimensional!"
            mensagem_cor = AMARELO
        elif tipo == 3:
            if indice == jogador:
                pergunta_atual = random.choice(PERGUNTAS)
                resposta_feedback = ""
                estatisticas["perguntas"] += 1
                estado = "pergunta"
                mensagem = "Um portal de desafio apareceu!"
                mensagem_cor = ROSA
                return
            else:
                posicoes[indice] = min(CHEGADA, posicoes[indice] + 3)
                mensagem = f"{nome} recebeu o bônus +3!"
                mensagem_cor = ROSA

    if posicoes[indice] >= CHEGADA:
        terminar_jogo(indice)


def terminar_jogo(indice):
    global vencedor, estado
    vencedor = indice
    estado = "fim"


def finalizar_vez():
    global vez, rodada, mensagem, mensagem_cor, estado
    if estado != "jogo":
        return
    # Passa ao próximo explorador; após o último, começa nova rodada.
    if vez == 2:
        vez = 0
        rodada += 1
    else:
        vez += 1
    if vez != jogador:
        # O computador joga automaticamente após uma pequena pausa lógica.
        jogar_computador()


def jogar_computador():
    global vez, rodada, mensagem, mensagem_cor
    # Cada adversário joga até chegar a vez do jogador novamente.
    while vez != jogador and estado == "jogo":
        movimento = random.randint(1, 5)
        aplicar_movimento(vez, movimento)
        if estado != "jogo":
            return
        # O adversário seguinte joga na mesma sequência.
        if vez == 2:
            vez = 0
            rodada += 1
        else:
            vez += 1
    if estado == "jogo":
        mensagem = "Sua vez! Clique em LANÇAR DADO."
        mensagem_cor = CIANO


def responder(indice_resposta):
    global estado, mensagem, mensagem_cor, pergunta_atual, resposta_feedback
    correta = pergunta_atual[2]
    if indice_resposta == correta:
        estatisticas["acertos"] += 1
        estatisticas["creditos"] += 1
        posicoes[jogador] = min(CHEGADA, posicoes[jogador] + 8)
        mensagem = "Resposta correta! Você ganhou +8 casas e 1 crédito."
        mensagem_cor = VERDE
        historico.append("Jogador acertou o desafio e ganhou +8 casas.")
    else:
        mensagem = f"Resposta incorreta! A resposta era {'ABCD'[correta]}."
        mensagem_cor = ROSA
        historico.append("Jogador errou o desafio e perdeu o bônus +3.")
    pergunta_atual = None
    resposta_feedback = ""
    estado = "jogo"
    if posicoes[jogador] >= CHEGADA:
        terminar_jogo(jogador)
    else:
        finalizar_vez()


def evento_clique(pos):
    global estado, animando_dado, tempo_animacao, dado
    if estado == "menu":
        if botoes.get("comecar") and botoes["comecar"].collidepoint(pos):
            estado = "escolha"
    elif estado == "escolha":
        for i, chave in enumerate(["nova", "quantum", "cosmo"]):
            if botoes.get(chave) and botoes[chave].collidepoint(pos):
                iniciar_jogo(i)
                break
    elif estado == "jogo":
        if vez == jogador and botoes.get("lancar") and botoes["lancar"].collidepoint(pos):
            animando_dado = True
            tempo_animacao = pygame.time.get_ticks()
    elif estado == "pergunta":
        for i in range(4):
            if botoes.get(f"resp_{i}") and botoes[f"resp_{i}"].collidepoint(pos):
                responder(i)
                break
    elif estado == "fim":
        if botoes.get("novamente") and botoes["novamente"].collidepoint(pos):
            estado = "escolha"
        elif botoes.get("sair_fim") and botoes["sair_fim"].collidepoint(pos):
            pygame.quit()
            sys.exit()


def main():
    global animando_dado, dado, mensagem, mensagem_cor
    rodando = True
    while rodando:
        RELOGIO.tick(60)

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False
            elif evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                evento_clique(evento.pos)
            elif evento.type == pygame.KEYDOWN and evento.key == pygame.K_ESCAPE:
                if estado in ("jogo", "pergunta", "fim"):
                    # ESC volta ao menu inicial
                    global_estado = "menu"
                    # Reinicia sem encerrar a janela
                    globals()["estado"] = global_estado
        botoes.clear()

        if estado == "menu":
            desenhar_menu()
        elif estado == "escolha":
            desenhar_escolha()
        elif estado == "jogo":
            if animando_dado:
                agora = pygame.time.get_ticks()
                dado = random.randint(1, 5)
                desenhar_jogo()
                desenhar_dado(dado, 990, 330)
                if agora - tempo_animacao > 950:
                    animando_dado = False
                    movimento = dado
                    aplicar_movimento(jogador, movimento)
                    if estado == "jogo":
                        finalizar_vez()
            else:
                desenhar_jogo()
                desenhar_dado(dado, 990, 330)
        elif estado == "pergunta":
            desenhar_pergunta()
        elif estado == "fim":
            desenhar_fim()

        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
