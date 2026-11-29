
import pygame
import sys
from pathlib import Path

pygame.init()

# Configuração da tela
LARGURA = 1000
ALTURA = 600

janela = pygame.display.set_mode((1000, 600), pygame.RESIZABLE)
pygame.display.set_caption("Robo Dimension Race")

# Importar depois de criar a janela
import telainicial
import escolher_carro
import corrida

# Superfície virtual
tela = pygame.Surface((LARGURA, ALTURA))

relogio = pygame.time.Clock()

# Música de fundo: cada tema começa no trecho indicado e repete enquanto ativo.
TRILHAS = {
    "geral": ("assets/trilha_sonora_geral.mp3", 14),
    "pista_80": ("assets/trilha_sonora_80.mp3", 3),
    "pista_oeste": ("assets/trilha_sonora_oeste.mp3", 4),
    "pista_cidade": ("assets/trilha_sonora_cidade.mp3", 13),
    "pista_alienigena": ("assets/trilha_sonora_alienigena.mp3", 0),
}
trilha_atual = None
som_contagem = pygame.mixer.Sound("assets/contagem_regressiva.mp3")
som_perguntas = pygame.mixer.Sound("assets/perguntas.mp3")
som_coleta_moedas = pygame.mixer.Sound("assets/coleta_moedas.mp3")
canal_contagem = pygame.mixer.Channel(0)
canal_pergunta = pygame.mixer.Channel(1)
canal_coleta = pygame.mixer.Channel(2)
pygame.mixer.set_num_channels(max(16, pygame.mixer.get_num_channels()))
EVENTO_CONTAGEM = pygame.USEREVENT + 1
ARQUIVOS_EFEITOS = {
    "ganhou": ("ganhou", "som_ganhou"),
    "clique": ("clique", "som_clique"),
    "resposta_correta": ("resposta_correta", "som_resposta_correta"),
    "resposta_errada": ("resposta_errada", "som_resposta_errada"),
    "som_bomba": ("som_bomba", "bomba"),
    "som_erro": ("som_erro", "erro"),
    "som_oleo": ("som_oleo", "oleo"),
    "som_pergunta": ("som_pergunta", "pergunta"),
    "som_escudo": ("som_escudo", "escudo"),
    "proximo_nivel": ("proximo_nivel",),
    "som_boost": ("som_boost", "boost"),
}
efeitos_sonoros = {}
_canais_efeitos = {
    nome: pygame.mixer.Channel(3 + indice)
    for indice, nome in enumerate(ARQUIVOS_EFEITOS)
}
for _canal in _canais_efeitos.values():
    _canal.set_volume(1.0)


def tocar_efeito(nome):
    som = efeitos_sonoros.get(nome)
    if som is None:
        for base in ARQUIVOS_EFEITOS.get(nome, ()):
            arquivo = next((Path("assets") / f"{base}.{ext}" for ext in ("mp3", "wav", "ogg")
                            if (Path("assets") / f"{base}.{ext}").is_file()), None)
            if arquivo:
                try:
                    som = pygame.mixer.Sound(str(arquivo))
                    som.set_volume(1.0)
                    efeitos_sonoros[nome] = som
                except pygame.error as erro:
                    print(f"Não foi possível carregar {arquivo}: {erro}")
                break
    if som is not None:
        _canais_efeitos[nome].play(som)
pergunta_som_ativa = False
pergunta_audio_latch = False
etapa_contagem_tocada = None


def atualizar_trilha(chave):
    global trilha_atual
    if chave == trilha_atual:
        return
    arquivo, inicio = TRILHAS[chave]
    pygame.mixer.music.set_volume(0.25)
    pygame.mixer.music.load(arquivo)
    pygame.mixer.music.play(-1, start=inicio)
    trilha_atual = chave

# Controle das telas
tela_atual = "inicio"

# Carro escolhido
selecao = {
    "modelo": "AZUL",
    "cor": "azul",
    "personalizando": False,
    "pista": "pista_80",
    "selecionando_pista": False,
    "creditos": 0,
    "desbloquear_compras": False,
}

estado_corrida = None

executando = True

while executando:

    dt = relogio.tick(60) / 1000

    # Posição do mouse adaptada à tela virtual
    mouse_real = pygame.mouse.get_pos()

    mouse = (
        int(mouse_real[0] * LARGURA / janela.get_width()),
        int(mouse_real[1] * ALTURA / janela.get_height())
    )

    for evento in pygame.event.get():

        if evento.type == EVENTO_CONTAGEM:
            if (tela_atual == "corrida" and estado_corrida
                    and estado_corrida.get("countdown", 0) > 0
                    and (id(estado_corrida), estado_corrida.get("etapa"))
                    == etapa_contagem_tocada):
                canal_contagem.play(som_contagem)
            continue

        if evento.type == pygame.QUIT:
            executando = False

        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_ESCAPE:
                if tela_atual == "corrida" and estado_corrida:
                    acao = corrida.tratar_evento(evento, estado_corrida)
                    if acao == "escolha_carro":
                        selecao["creditos"] = estado_corrida["jogador"]["creditos"]
                        tela_atual = "escolher_carro"
                    elif acao == "reiniciar":
                        selecao["creditos"] = estado_corrida["jogador"]["creditos"]
                        estado_corrida = corrida.iniciar(selecao)
                elif tela_atual == "inicio" and telainicial.painel_atual:
                    telainicial.fechar_painel()
                else:
                    executando = False

            elif tela_atual == "corrida" and estado_corrida:
                continuar_apos_resposta = (
                    evento.key == pygame.K_SPACE
                    and bool(estado_corrida.get("resultado_pergunta"))
                )
                acao = corrida.tratar_evento(evento, estado_corrida)
                if continuar_apos_resposta:
                    pygame.mixer.music.unpause()
                if acao == "escolha_carro":
                    selecao["creditos"] = estado_corrida["jogador"]["creditos"]
                    tela_atual = "escolher_carro"
                elif acao == "reiniciar":
                    selecao["creditos"] = estado_corrida["jogador"]["creditos"]
                    estado_corrida = corrida.iniciar(selecao)

        if evento.type == pygame.MOUSEBUTTONDOWN:
            if evento.button == 1:
                tocar_efeito("clique")

                posicao = (
                    int(evento.pos[0] * LARGURA / janela.get_width()),
                    int(evento.pos[1] * ALTURA / janela.get_height())
                )

                if tela_atual == "inicio":
                    acao_inicio = telainicial.verificar_clique(posicao)
                    if acao_inicio == "iniciar":
                        tela_atual = "escolher_carro"
                    elif acao_inicio == "alternar_compras":
                        selecao["desbloquear_compras"] = not selecao["desbloquear_compras"]
                    elif acao_inicio == "alternar_tela":
                        tela_cheia = not telainicial.tela_cheia
                        telainicial.definir_tela_cheia(tela_cheia)
                        if tela_cheia:
                            display_info = pygame.display.Info()
                            janela = pygame.display.set_mode(
                                (display_info.current_w, display_info.current_h), pygame.FULLSCREEN
                            )
                        else:
                            janela = pygame.display.set_mode((LARGURA, ALTURA), pygame.RESIZABLE)

                elif tela_atual == "escolher_carro":

                    selecao, proxima_tela = (
                        escolher_carro.verificar_clique(
                            posicao,
                            selecao
                        )
                    )

                    if proxima_tela == "inicio":
                        tela_atual = "inicio"

                    elif proxima_tela == "corrida":
                        estado_corrida = corrida.iniciar(selecao)
                        tela_atual = "corrida"

                elif tela_atual == "corrida" and estado_corrida:
                    corrida.tratar_clique(posicao, estado_corrida)

    # O clique na alternativa encerra o áudio da pergunta imediatamente.
    if (estado_corrida
            and estado_corrida.get("resposta_pendente") is not None):
        canal_pergunta.stop()
        pygame.mixer.music.pause()
        pergunta_som_ativa = False

    # Desenhar a tela atual
    if tela_atual == "inicio":

        telainicial.desenhar_inicio(tela, mouse, selecao["desbloquear_compras"])

    elif tela_atual == "escolher_carro":

        escolher_carro.desenhar_escolher_carro(
            tela,
            mouse,
            selecao
        )

    elif tela_atual == "corrida":
        corrida.atualizar(estado_corrida, dt, pygame.key.get_pressed())
        terminou = estado_corrida["morto"] or estado_corrida["vencedor"]
        if terminou and not estado_corrida.get("estatistica_registrada"):
            estatisticas = selecao.setdefault("estatisticas", {})
            campos = ("corridas", "vitorias", "derrotas", "perguntas_respondidas",
                      "perguntas_corretas", "perguntas_erradas", "perguntas_esgotadas",
                      "creditos_perguntas")
            for campo in campos:
                estatisticas.setdefault(campo, 0)
            estatisticas["corridas"] += 1
            venceu = str(estado_corrida["vencedor"] or "").startswith("VOCÊ VENCEU")
            estatisticas["vitorias" if venceu else "derrotas"] += 1
            for campo in campos[3:]:
                estatisticas[campo] += estado_corrida.get(campo, 0)
            estado_corrida["estatistica_registrada"] = True
        corrida.desenhar(tela, estado_corrida, mouse)

    em_corrida = tela_atual == "corrida" and estado_corrida
    chave_contagem = ((id(estado_corrida), estado_corrida["etapa"]) if em_corrida else None)
    em_contagem = bool(em_corrida and estado_corrida["countdown"] > 0)
    if em_contagem:
        if estado_corrida.get("som_contagem_etapa") != estado_corrida["etapa"]:
            estado_corrida["som_contagem_etapa"] = estado_corrida["etapa"]
            etapa_contagem_tocada = chave_contagem
            pygame.mixer.music.stop()
            trilha_atual = None
            canal_contagem.stop()
            pygame.time.set_timer(EVENTO_CONTAGEM, 0)
            pygame.time.set_timer(EVENTO_CONTAGEM, 1, loops=1)
    else:
        canal_contagem.stop()
        if not (em_corrida and (estado_corrida.get("musica_parada_vitoria")
                                or estado_corrida.get("musica_parada_derrota"))):
            chave_trilha = estado_corrida["pista"] if em_corrida else "geral"
            atualizar_trilha(chave_trilha)

    if em_corrida and estado_corrida.get("pergunta_atual"):
        if not pergunta_audio_latch:
            pergunta_audio_latch = True
            if estado_corrida.get("resposta_pendente") is None:
                pygame.mixer.music.pause()
                canal_pergunta.play(som_perguntas)
                pergunta_som_ativa = True
        if (estado_corrida.get("resposta_pendente") is not None
                and pergunta_som_ativa):
            canal_pergunta.stop()
            pygame.mixer.music.unpause()
            pergunta_som_ativa = False
        elif pergunta_som_ativa and not canal_pergunta.get_busy():
            pygame.mixer.music.unpause()
            pergunta_som_ativa = False
    elif pergunta_audio_latch:
        if pergunta_som_ativa and canal_pergunta.get_busy():
            pass  # Se o tempo esgotar, deixe o áudio terminar antes de retomar a trilha.
        else:
            if pergunta_som_ativa:
                pygame.mixer.music.unpause()
            pergunta_som_ativa = False
            pergunta_audio_latch = False

    if em_corrida and estado_corrida.get("som_moeda_pendente"):
        canal_coleta.play(som_coleta_moedas)
        estado_corrida["som_moeda_pendente"] = False
    if em_corrida:
        for nome in estado_corrida["sons_pendentes"]:
            if nome == "ganhou":
                pygame.mixer.music.stop()
                trilha_atual = None
                estado_corrida["musica_parada_vitoria"] = True
            elif nome == "som_erro":
                pygame.mixer.music.stop()
                trilha_atual = None
                estado_corrida["musica_parada_derrota"] = True
            tocar_efeito(nome)
        estado_corrida["sons_pendentes"].clear()

    # Redimensionar para a janela
    tela_redimensionada = pygame.transform.scale(
        tela,
        janela.get_size()
    )

    janela.blit(tela_redimensionada, (0, 0))

    pygame.display.flip()

pygame.quit()
sys.exit()
