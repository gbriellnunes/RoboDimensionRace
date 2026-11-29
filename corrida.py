import colorsys
import math
import random
import pygame
from texto_ui import (
    fonte_pixel as carregar_fonte_pixel,
    quebrar_linhas,
    renderizar_espacado,
)

LARGURA, ALTURA = 1000, 600
DISTANCIA_PISTA = 6000.0
DISTANCIA_PORTAL = 6150.0
ESCALA_MUNDO = 0.68
FAIXAS_Y = [330, 403, 470]
NOMES_PISTAS = {
    "pista_80": "ANOS 80",
    "pista_oeste": "VELHO OESTE",
    "pista_cidade": "CIDADE FUTURISTA",
    "pista_alienigena": "PLANETA ALIENIGENA",
}
ARQUIVOS_PISTAS = {chave: f"assets/{chave}.png" for chave in NOMES_PISTAS}
ITENS = ("credito", "boost", "escudo", "oleo", "pergunta", "bomba")
PERGUNTAS = [
 ("Qual é o maior país do mundo em extensão territorial?", ["Canadá", "China", "Rússia", "Estados Unidos"], 2, 2),
 ("Qual é a capital da Austrália?", ["Sydney", "Melbourne", "Canberra", "Brisbane"], 2, 2),
 ("Qual destes países não faz fronteira com o Brasil?", ["Peru", "Chile", "Bolívia", "Colômbia"], 1, 2),
 ("Qual é o rio mais extenso do mundo, segundo a medição tradicionalmente adotada?", ["Nilo", "Amazonas", "Yangtzé", "Mississippi"], 0, 3),
 ("Em qual continente está localizado o Deserto do Saara?", ["Ásia", "África", "Oceania", "América"], 1, 2),
 ("Qual elemento químico possui o símbolo Au?", ["Prata", "Alumínio", "Ouro", "Cobre"], 2, 2),
 ("Qual órgão produz insulina no corpo humano?", ["Fígado", "Pâncreas", "Rim", "Estômago"], 1, 3),
 ("Qual planeta possui o maior número de luas conhecidas atualmente?", ["Júpiter", "Saturno", "Netuno", "Urano"], 1, 4),
 ("Qual é a velocidade aproximada da luz no vácuo?", ["150 mil km/s", "200 mil km/s", "300 mil km/s", "500 mil km/s"], 2, 3),
 ("Qual gás é o principal responsável pelo efeito estufa causado pelas atividades humanas?", ["Oxigênio", "Nitrogênio", "Dióxido de carbono", "Hélio"], 2, 3),
 ("Em que ano ocorreu a Proclamação da República no Brasil?", ["1822", "1888", "1889", "1891"], 2, 2),
 ("Qual civilização construiu Machu Picchu?", ["Maia", "Asteca", "Inca", "Egípcia"], 2, 2),
 ("Quem foi o primeiro homem a pisar na Lua?", ["Yuri Gagarin", "Buzz Aldrin", "Neil Armstrong", "Michael Collins"], 2, 2),
 ("Qual acontecimento marcou o início da Primeira Guerra Mundial?", ["Invasão da Polônia", "Assassinato do arquiduque Francisco Ferdinando", "Revolução Russa", "Queda do Muro de Berlim"], 1, 4),
 ("Qual país foi governado por Napoleão Bonaparte?", ["Alemanha", "Itália", "França", "Espanha"], 2, 2),
 ("Qual filme venceu o Oscar de Melhor Filme em 2020?", ["1917", "Coringa", "Parasita", "Era Uma Vez em... Hollywood"], 2, 3),
 ("Qual é o reino fictício onde se passa grande parte de Frozen?", ["Nárnia", "Arendelle", "Agrabah", "Corona"], 1, 2),
 ("Qual série apresenta a cidade fictícia de Hawkins?", ["Dark", "The Walking Dead", "Stranger Things", "Riverdale"], 2, 2),
 ("Qual banda lançou Bohemian Rhapsody?", ["The Beatles", "Queen", "Pink Floyd", "The Rolling Stones"], 1, 2),
 ("Qual país venceu a primeira Copa do Mundo de Futebol, em 1930?", ["Brasil", "Argentina", "Itália", "Uruguai"], 3, 3),
 ("Quantos jogadores de cada equipe começam uma partida oficial de vôlei em quadra?", ["5", "6", "7", "8"], 1, 2),
 ("Em qual esporte é utilizado o termo birdie?", ["Golfe", "Tênis", "Beisebol", "Badminton"], 0, 3),
 ("Qual atleta brasileiro é conhecido como o Rei do Futebol?", ["Ronaldo Fenômeno", "Romário", "Pelé", "Zico"], 2, 2),
 ("Quantos anéis aparecem no símbolo dos Jogos Olímpicos?", ["4", "5", "6", "7"], 1, 2),
 ("Qual escritor brasileiro escreveu Dom Casmurro?", ["José de Alencar", "Machado de Assis", "Carlos Drummond de Andrade", "Graciliano Ramos"], 1, 3),
 ("Qual é a moeda oficial do Japão?", ["Won", "Yuan", "Iene", "Ringgit"], 2, 2),
 ("Qual destes animais é um mamífero que põe ovos?", ["Canguru", "Ornitorrinco", "Golfinho", "Morcego"], 1, 3),
 ("Qual idioma tem mais falantes nativos no mundo?", ["Inglês", "Espanhol", "Hindi", "Mandarim"], 3, 3),
 ("Como se chama o processo pelo qual plantas produzem alimento usando luz solar?", ["Respiração celular", "Fermentação", "Fotossíntese", "Transpiração"], 2, 3),
]
CORES_ITENS = {
    "credito": (255, 212, 75), "boost": (255, 145, 50),
    "escudo": (67, 228, 255), "oleo": (150, 100, 230),
}


def fonte(tamanho):
    return carregar_fonte_pixel("assets/pixely[1].ttf", tamanho)


def iniciar(selecao):
    rota = [selecao.get("pista", "pista_80")]
    rota.extend(pista for pista in NOMES_PISTAS if pista not in rota)
    modelos_bots = [modelo for modelo in ("AZUL", "VERMELHO", "VERDE")
                    if modelo != selecao["modelo"]]
    jogador = _criar_carro("jogador", selecao["modelo"], selecao["cor"], 148, 1)
    jogador["creditos"] = selecao.get("creditos", 0)
    bots = [
        _criar_carro("rival_1", modelos_bots[0], None, 135, 0),
        _criar_carro("rival_2", modelos_bots[1], None, 144, 2),
    ]
    estado = {
        "rota": rota, "etapa": 0, "pista": rota[0],
        "fundo": None, "scroll": 0.0, "cena_congelada": False,
        "camera_progresso_congelada": None,
        "jogador": jogador, "todos_bots": bots[:],
        "bots": bots[:], "carros": [jogador] + bots[:],
        "itens": [], "countdown": 3.0, "morto": False, "vencedor": None,
        "ambient_x": -200, "ambient_y": 155, "ambient_proximo": 4.0,
        "ambient_ativo": False, "ambient_tempo": 0.0,
        "notificacoes": [], "pergunta_atual": None, "resultado_pergunta": None,
        "tempo_pergunta": 10.0, "resposta_pendente": None,
        "perguntas_respondidas": 0, "perguntas_corretas": 0,
        "perguntas_erradas": 0, "perguntas_esgotadas": 0,
        "creditos_perguntas": 0, "som_moeda_pendente": False,
        "sons_pendentes": [],
        "pistas_vencidas": selecao.setdefault("pistas_vencidas", set()),
        "vitorias_pistas": {carro["id"]: 0 for carro in [jogador] + bots},
        "vencedores_pista": [], "tempo_primeira_chegada": None,
        "tempo_pista": 0.0, "jogador_cruzou_portal": False,
        "explosao_bomba": None,
        "som_contagem_etapa": None,
    }
    estado["nomes_pontuacao"] = {
        carro["id"]: ("VOCÊ" if carro["id"] == "jogador" else carro["modelo"])
        for carro in [jogador] + bots
    }
    estado["vitorias_pistas"] = {identificador: 0 for identificador in estado["nomes_pontuacao"]}
    _carregar_pista(estado)
    return estado


def _criar_carro(identificador, modelo, cor, velocidade, faixa):
    from escolher_carro import opcoes
    familia = modelo.upper()
    if cor not in opcoes[familia]:
        cor = list(opcoes[familia])[0]
    arquivo, _ = opcoes[familia][cor]
    imagem = pygame.image.load(f"assets/carro_{familia.lower()}/{arquivo}.png").convert_alpha()
    imagem = pygame.transform.smoothscale(imagem, (133, 49))
    return {
        "id": identificador, "modelo": familia, "imagem": imagem,
        "imagem_boost": _ajustar_saturacao(imagem, 1.75),
        "imagem_oleo": _colorizar_oleo(imagem),
        "faixa": faixa, "progresso": 0.0, "velocidade_base": velocidade,
        "velocidade_base_original": velocidade,
        "velocidade": velocidade, "boost": 0.0, "oleo": 0.0,
        "escudo": 0.0, "aceleracao": 0.0, "recarga": 0.0,
        "proxima_aceleracao": random.uniform(2.0, 4.0),
        "proxima_decisao": random.uniform(0.5, 1.4),
        "creditos": 0, "oleos_atingidos": set(), "colisoes": 0,
        "colisao_timer": 0.0,
    }


def _ajustar_saturacao(imagem, fator):
    resultado = imagem.copy()
    largura, altura = resultado.get_size()
    for x in range(largura):
        for y in range(altura):
            r, g, b, alpha = resultado.get_at((x, y))
            h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
            nr, ng, nb = colorsys.hsv_to_rgb(h, min(1.0, s * fator), v)
            resultado.set_at((x, y), (int(nr * 255), int(ng * 255), int(nb * 255), alpha))
    return resultado


def _colorizar_oleo(imagem):
    resultado = imagem.copy()
    largura, altura = resultado.get_size()
    for x in range(largura):
        for y in range(altura):
            r, g, b, alpha = resultado.get_at((x, y))
            resultado.set_at((x, y), (min(255, int(r * 0.75 + 70)),
                                      int(g * 0.38), int(b * 0.38), alpha))
    return resultado


def _carregar_pista(estado):
    estado["pista"] = estado["rota"][estado["etapa"]]
    # Rivais que atravessaram o portal reaparecem na nova pista.
    estado["bots"] = estado["todos_bots"][:]
    estado["carros"] = [estado["jogador"]] + estado["bots"]
    imagem = pygame.image.load(ARQUIVOS_PISTAS[estado["pista"]]).convert()
    estado["fundo"] = pygame.transform.smoothscale(imagem, (LARGURA, ALTURA))
    estado["itens"] = _criar_itens(estado["etapa"])
    estado["scroll"] = 0.0
    estado["ambient_ativo"] = False
    estado["ambient_x"] = -200
    estado["ambient_proximo"] = random.uniform(3.0, 7.0)
    estado["notificacoes"] = []
    estado["cena_congelada"] = False
    estado["camera_progresso_congelada"] = None
    estado["vencedores_pista"] = []
    estado["tempo_primeira_chegada"] = None
    estado["tempo_pista"] = 0.0
    estado["jogador_cruzou_portal"] = False
    fator_dificuldade = 1.0 + 0.08 * estado["etapa"]
    for carro in estado["carros"]:
        carro["velocidade_base"] = carro["velocidade_base_original"] * fator_dificuldade
        carro["velocidade"] = carro["velocidade_base"]
        faixa_inicial = {"jogador": 1, "rival_1": 0, "rival_2": 2}[carro["id"]]
        carro.update({
            "progresso": 0.0, "faixa": faixa_inicial, "boost": 0.0,
            "oleo": 0.0, "escudo": 0.0, "aceleracao": 0.0,
            "recarga": 0.0, "colisao_timer": 0.0,
            "oleos_atingidos": set(), "fora_da_pista": False,
        })


def _criar_itens(etapa=0):
    itens = []
    # Cada pista recebe vários perigos garantidos, além dos itens sorteados.
    posicoes = random.sample(range(600, int(DISTANCIA_PISTA) - 350, 300), 3)
    tipos = ["pergunta", "credito", random.choices(
        ("boost", "escudo", "oleo", "bomba"),
        weights=(3, 3, 2 + etapa, 1 + etapa), k=1
    )[0]]
    for distancia, tipo in zip(posicoes, tipos):
        itens.append({"id": len(itens), "tipo": tipo, "distancia": float(distancia),
                      "faixa": random.randrange(3), "coletado": False, "atingidos": set()})

    quantidade_obstaculos = 6 + etapa * 2
    quantidade_bombas = 2 + etapa
    posicoes_obstaculos = random.sample(
        range(550, int(DISTANCIA_PISTA) - 350, 200), quantidade_obstaculos
    )
    for indice, distancia in enumerate(posicoes_obstaculos):
        tipo = "bomba" if indice < quantidade_bombas else "oleo"
        itens.append({"id": len(itens), "tipo": tipo, "distancia": float(distancia),
                      "faixa": random.randrange(3), "coletado": False, "atingidos": set()})

    distancia = 650.0
    tipos_aleatorios = ("credito", "boost", "escudo", "oleo", "pergunta", "bomba")
    pesos_itens = (4, 3, 3, 2 + etapa, 2, 1 + etapa * 1.5)
    passo_minimo = max(260, 390 - etapa * 35)
    passo_maximo = max(passo_minimo + 90, 650 - etapa * 30)
    while distancia < DISTANCIA_PISTA - 300:
        itens.append({"id": len(itens), "tipo": random.choices(tipos_aleatorios, weights=pesos_itens, k=1)[0],
                      "distancia": distancia + random.uniform(-80, 80),
                      "faixa": random.randrange(3), "coletado": False, "atingidos": set()})
        distancia += random.uniform(passo_minimo, passo_maximo)
    return sorted(itens, key=lambda item: item["distancia"])


def tratar_evento(evento, estado):
    if evento.type != pygame.KEYDOWN:
        return None
    if estado.get("resultado_pergunta"):
        if evento.key == pygame.K_SPACE:
            estado["resultado_pergunta"] = None
        return None
    if estado.get("pergunta_atual"):
        return None
    if estado["morto"] or estado["vencedor"]:
        if evento.key == pygame.K_r:
            return "reiniciar"
        if evento.key == pygame.K_ESCAPE:
            return "escolha_carro"
    elif evento.key == pygame.K_ESCAPE:
        return "escolha_carro"
    elif estado["countdown"] > 0:
        return None
    elif evento.key == pygame.K_UP:
        _mudar_faixa(estado, estado["jogador"], -1)
    elif evento.key == pygame.K_DOWN:
        _mudar_faixa(estado, estado["jogador"], 1)
    return None


def tratar_clique(posicao, estado):
    if not estado.get("pergunta_atual") or estado.get("resposta_pendente") is not None:
        return
    from escolher_carro import registrar_pulso
    for indice, retangulo in enumerate(_retangulos_respostas()):
        if retangulo.collidepoint(posicao):
            registrar_pulso(("resposta", indice))
            estado["resposta_pendente"] = {"indice": indice, "inicio": pygame.time.get_ticks()}
            return


def _responder_pergunta(estado, alternativa):
    pergunta = estado["pergunta_atual"]
    estado["perguntas_respondidas"] += 1
    if alternativa == pergunta[2]:
        estado["sons_pendentes"].append("resposta_correta")
        estado["jogador"]["creditos"] += pergunta[3]
        estado["perguntas_corretas"] += 1
        estado["creditos_perguntas"] += pergunta[3]
        _notificar(estado, estado["jogador"], f"CORRETO! +{pergunta[3]} CRÉDITOS")
        resultado = f"RESPOSTA CERTA! +{pergunta[3]} CRÉDITOS"
    else:
        estado["sons_pendentes"].append("resposta_errada")
        estado["perguntas_erradas"] += 1
        _notificar(estado, estado["jogador"], "RESPOSTA INCORRETA!")
        resultado = "RESPOSTA ERRADA!"
    estado["resultado_pergunta"] = resultado
    estado["pergunta_atual"] = None


def _retangulos_respostas():
    return [pygame.Rect(105, 255, 375, 74), pygame.Rect(520, 255, 375, 74),
            pygame.Rect(105, 341, 375, 74), pygame.Rect(520, 341, 375, 74)]


def _mudar_faixa(estado, carro, passo):
    nova = carro["faixa"] + passo
    if 0 <= nova < len(FAIXAS_Y):
        carro["faixa"] = nova


def atualizar(estado, dt, teclas):
    if estado["morto"] or estado["vencedor"]:
        return
    dt = min(dt, 0.05)
    if estado.get("pergunta_atual"):
        resposta_pendente = estado.get("resposta_pendente")
        if resposta_pendente is not None:
            if pygame.time.get_ticks() - resposta_pendente["inicio"] >= 210:
                _responder_pergunta(estado, resposta_pendente["indice"])
                estado["resposta_pendente"] = None
            return
        estado["tempo_pergunta"] = max(0.0, estado["tempo_pergunta"] - dt)
        if estado["tempo_pergunta"] <= 0:
            estado["pergunta_atual"] = None
            estado["resultado_pergunta"] = "TEMPO ESGOTADO!"
            estado["perguntas_respondidas"] += 1
            estado["perguntas_esgotadas"] += 1
        return
    if estado.get("resultado_pergunta"):
        return
    if estado["countdown"] > 0:
        estado["countdown"] = max(0.0, estado["countdown"] - dt)
        _atualizar_ambiente(estado, dt)
        return

    jogador = estado["jogador"]
    acelerando = teclas[pygame.K_SPACE]
    if acelerando and jogador["aceleracao"] <= 0 and jogador["recarga"] <= 0:
        jogador["aceleracao"] = 0.9
        jogador["recarga"] = 2.65

    progresso_anterior = {carro["id"]: carro["progresso"] for carro in estado["carros"]}
    tempo_pista_anterior = estado["tempo_pista"]
    for carro in estado["carros"]:
        _atualizar_carro(estado, carro, dt)

    _processar_itens(estado)
    if estado["morto"]:
        return

    estado["tempo_pista"] += dt

    if (not estado["cena_congelada"]
            and _x_na_tela(estado, DISTANCIA_PISTA) <= LARGURA - 150):
        estado["cena_congelada"] = True
        estado["camera_progresso_congelada"] = jogador["progresso"]
    if not estado["cena_congelada"]:
        estado["scroll"] = (estado["scroll"] + jogador["velocidade"] * dt * 1.45) % (LARGURA * 2)
        _atualizar_ambiente(estado, dt)

    etapa_final = estado["etapa"] == len(estado["rota"]) - 1
    limite_chegada = DISTANCIA_PISTA if etapa_final else DISTANCIA_PORTAL
    chegadas = _registrar_chegadas_pista(
        estado, progresso_anterior, tempo_pista_anterior, dt, limite_chegada
    )

    if not etapa_final:
        # Rivais que atravessam o portal saem da corrida; o jogador segue para a pista seguinte.
        ids_que_cruzaram = {identificador for identificador, _ in chegadas}
        if ids_que_cruzaram:
            estado["bots"] = [bot for bot in estado["bots"] if bot["id"] not in ids_que_cruzaram]
            estado["carros"] = [estado["jogador"]] + estado["bots"]

    if etapa_final and estado["tempo_primeira_chegada"] is not None \
            and estado["tempo_pista"] >= estado["tempo_primeira_chegada"] + 0.025:
        maior_placar = max(estado["vitorias_pistas"].values())
        lideres = [identificador for identificador, vitorias in estado["vitorias_pistas"].items()
                   if vitorias == maior_placar]
        estado["vencedores_corrida"] = lideres
        placar = " | ".join(
            f"{estado['nomes_pontuacao'][identificador]} {estado['vitorias_pistas'][identificador]}"
            for identificador in estado["nomes_pontuacao"]
        )
        estado["resumo_placar"] = f"PLACAR: {placar}"
        if len(lideres) > 1:
            estado["vencedor"] = "EMPATE NA CORRIDA!"
        elif lideres[0] == "jogador":
            estado["vencedor"] = "VOCÊ VENCEU A CORRIDA!"
            estado["sons_pendentes"].append("ganhou")
        else:
            estado["vencedor"] = f"{estado['nomes_pontuacao'][lideres[0]]} VENCEU A CORRIDA!"
    elif not etapa_final and jogador["progresso"] >= DISTANCIA_PORTAL:
        estado["jogador_cruzou_portal"] = True

    if (not etapa_final and estado["jogador_cruzou_portal"]
            and estado["tempo_primeira_chegada"] is not None
            and estado["tempo_pista"] >= estado["tempo_primeira_chegada"] + 0.025):
        if "jogador" in estado["vencedores_pista"]:
            estado["pistas_vencidas"].add(estado["pista"])
            estado["sons_pendentes"].append("proximo_nivel")
        estado["etapa"] += 1
        _carregar_pista(estado)
        estado["countdown"] = 3.0

    estado["notificacoes"] = [item for item in estado["notificacoes"]
                              if item["tempo"] > dt]
    for item in estado["notificacoes"]:
        item["tempo"] -= dt


def _atualizar_carro(estado, carro, dt):
    for efeito in ("boost", "oleo", "escudo", "aceleracao", "recarga", "colisao_timer"):
        carro[efeito] = max(0.0, carro[efeito] - dt)

    if carro["id"] != "jogador":
        _decidir_bot(estado, carro, dt)

    bonus_boost = 48 if carro["boost"] > 0 else 0
    bonus_aceleracao = 66 if carro["aceleracao"] > 0 else 0
    multiplicador_oleo = 0.48 if carro["oleo"] > 0 else 1.0
    carro["velocidade"] = (carro["velocidade_base"] + bonus_boost + bonus_aceleracao) * multiplicador_oleo
    # Rivais têm variação de ritmo para parecerem competidores sem serem perfeitos.
    carro["progresso"] += carro["velocidade"] * dt


def _registrar_chegadas_pista(estado, progresso_anterior, tempo_anterior, dt, limite):
    chegadas = []
    for carro in estado["carros"]:
        anterior = progresso_anterior[carro["id"]]
        atual = carro["progresso"]
        if anterior < limite <= atual and atual > anterior:
            fracao = (limite - anterior) / (atual - anterior)
            chegadas.append((carro["id"], tempo_anterior + fracao * dt))

    if not chegadas:
        return []

    if estado["tempo_primeira_chegada"] is None:
        primeira_hora = min(hora for _, hora in chegadas)
        estado["tempo_primeira_chegada"] = primeira_hora
        estado["vencedores_pista"] = []

    empatados = [identificador for identificador, hora in chegadas
                 if abs(hora - estado["tempo_primeira_chegada"]) <= 0.025]
    for identificador in empatados:
        if identificador not in estado["vencedores_pista"]:
            estado["vencedores_pista"].append(identificador)
            estado["vitorias_pistas"][identificador] += 1
    if "jogador" in estado["vencedores_pista"]:
        estado["pistas_vencidas"].add(estado["pista"])
    return chegadas


def _decidir_bot(estado, bot, dt):
    bot["proxima_aceleracao"] -= dt
    if bot["proxima_aceleracao"] <= 0 and bot["aceleracao"] <= 0:
        bot["aceleracao"] = random.uniform(0.65, 1.15)
        bot["proxima_aceleracao"] = random.uniform(3.2, 5.8)

    bot["proxima_decisao"] -= dt
    if bot["proxima_decisao"] > 0:
        return
    bot["proxima_decisao"] = random.uniform(0.65, 1.5)
    faixa_atual = bot["faixa"]
    pontuacoes = []
    for faixa in range(3):
        score = random.uniform(0, 1.2)
        for item in estado["itens"]:
            delta = item["distancia"] - bot["progresso"]
            if item["coletado"] or item["faixa"] != faixa or not (0 <= delta <= 310):
                continue
            score += 2.0 if item["tipo"] not in ("oleo", "bomba") else -2.5
        for outro in estado["carros"]:
            if outro is bot or outro["faixa"] != faixa:
                continue
            if abs(outro["progresso"] - bot["progresso"]) < 230:
                score -= 2.8
        if faixa == faixa_atual:
            score += 0.3
        pontuacoes.append(score)
    melhor = max(range(3), key=pontuacoes.__getitem__)
    # Pequena chance de escolha imperfeita para os rivais.
    if random.random() < 0.22:
        melhor = random.randrange(3)
    bot["faixa"] = melhor


def _processar_itens(estado):
    for item in estado["itens"]:
        for carro in estado["carros"]:
            delta = abs(item["distancia"] - carro["progresso"])
            if item["tipo"] == "bomba":
                if (carro["id"] != "jogador" or carro["id"] in item["atingidos"]
                        or delta >= 48 or carro["faixa"] != item["faixa"]):
                    continue
                item["atingidos"].add(carro["id"])
                estado["sons_pendentes"].append("som_bomba")
                if carro["escudo"] > 0:
                    carro["escudo"] = 0.0
                    _notificar(estado, carro, "ESCUDO BLOQUEOU A BOMBA!")
                else:
                    estado["morto"] = True
                    estado["sons_pendentes"].append("som_erro")
                    estado["explosao_bomba"] = {
                        "x": _x_na_tela(estado, carro["progresso"]),
                        "y": FAIXAS_Y[carro["faixa"]],
                    }
                    return
                continue
            if item["tipo"] == "oleo":
                if delta < 48 and carro["faixa"] == item["faixa"] and carro["id"] not in item["atingidos"]:
                    item["atingidos"].add(carro["id"])
                    if carro["id"] == "jogador":
                        estado["sons_pendentes"].append("som_oleo")
                    if carro["escudo"] > 0:
                        carro["escudo"] = 0.0
                        _notificar(estado, carro, "ESCUDO BLOQUEOU O ÓLEO!")
                    else:
                        carro["oleo"] = max(carro["oleo"], 2.8)
                        _notificar(estado, carro, "ÓLEO! VELOCIDADE REDUZIDA")
            elif not item["coletado"] and delta < 48 and carro["faixa"] == item["faixa"]:
                item["coletado"] = True
                if item["tipo"] == "pergunta" and carro["id"] == "jogador":
                    estado["sons_pendentes"].append("som_pergunta")
                    estado["pergunta_atual"] = random.choice(PERGUNTAS)
                    estado["tempo_pergunta"] = 10.0
                elif item["tipo"] == "credito" and carro["id"] == "jogador":
                    carro["creditos"] += 1
                    estado["som_moeda_pendente"] = True
                    _notificar(estado, carro, "+1 CRÉDITO")
                elif item["tipo"] == "boost":
                    carro["boost"] = max(carro["boost"], 3.5)
                    if carro["id"] == "jogador":
                        estado["sons_pendentes"].append("som_boost")
                    _notificar(estado, carro, "BOOST ATIVO")
                elif item["tipo"] == "escudo":
                    carro["escudo"] = max(carro["escudo"], 5.0)
                    if carro["id"] == "jogador":
                        estado["sons_pendentes"].append("som_escudo")
                    _notificar(estado, carro, "ESCUDO ATIVO")


def _processar_colisoes(estado):
    carros = estado["carros"]
    for i, a in enumerate(carros):
        for b in carros[i + 1:]:
            if a["faixa"] != b["faixa"] or abs(a["progresso"] - b["progresso"]) > 60:
                continue
            if a["colisao_timer"] > 0 or b["colisao_timer"] > 0:
                continue
            a["colisao_timer"] = b["colisao_timer"] = 1.1
            if a["escudo"] <= 0 and a["id"] == "jogador":
                estado["morto"] = True
                return
            if b["escudo"] <= 0 and b["id"] == "jogador":
                estado["morto"] = True
                return
            # Escudo bloqueia o choque; sem ele os rivais perdem velocidade.
            if a["id"] != "jogador" and a["escudo"] <= 0:
                a["oleo"] = max(a["oleo"], 1.6)
                a["colisoes"] += 1
            if b["id"] != "jogador" and b["escudo"] <= 0:
                b["oleo"] = max(b["oleo"], 1.6)
                b["colisoes"] += 1


def _notificar(estado, carro, mensagem):
    if carro["id"] == "jogador":
        estado["notificacoes"].append({"texto": mensagem, "tempo": 1.7})


def _atualizar_ambiente(estado, dt):
    pista = estado["pista"]
    tipo_ambiente = "gaivota" if pista == "pista_oeste" else "nave" if pista == "pista_alienigena" else None
    if tipo_ambiente is None:
        estado["ambient_ativo"] = False
        return
    if estado["ambient_ativo"]:
        estado["ambient_x"] -= (165 if tipo_ambiente == "gaivota" else 125) * dt
        estado["ambient_tempo"] += dt
        if estado["ambient_x"] < -140:
            estado["ambient_ativo"] = False
            estado["ambient_proximo"] = random.uniform(4.0, 9.0)
    else:
        estado["ambient_proximo"] -= dt
        if estado["ambient_proximo"] <= 0:
            estado["ambient_ativo"] = True
            estado["ambient_x"] = LARGURA + 80
            estado["ambient_y"] = random.randint(135, 225)


def desenhar(tela, estado, mouse=None):
    _desenhar_pista(tela, estado)
    if estado["ambient_ativo"]:
        nome = "gaivota.png" if estado["pista"] == "pista_oeste" else "nave.png"
        tamanho = (82, 48) if nome == "gaivota.png" else (68, 60)
        personagem = _sprite(nome, tamanho)
        y = int(estado["ambient_y"] + math.sin(estado["ambient_tempo"] * 3) * 12)
        tela.blit(personagem, personagem.get_rect(center=(int(estado["ambient_x"]), y)))

    _desenhar_itens(tela, estado)
    _desenhar_chegada_portal(tela, estado)
    for carro in estado["bots"] + [estado["jogador"]]:
        x = _x_na_tela(estado, carro["progresso"])
        if -150 < x < LARGURA + 80:
            if carro["boost"] > 0:
                imagem = carro["imagem_boost"]
            elif carro["oleo"] > 0:
                imagem = carro["imagem_oleo"]
            else:
                imagem = carro["imagem"]
            if carro["escudo"] > 0:
                _desenhar_escudo(tela, x, FAIXAS_Y[carro["faixa"]])
            tela.blit(imagem, imagem.get_rect(center=(int(x), FAIXAS_Y[carro["faixa"]])))

    if estado.get("explosao_bomba"):
        _desenhar_explosao(tela, estado["explosao_bomba"])

    _desenhar_hud(tela, estado)
    if estado.get("pergunta_atual"):
        _desenhar_pergunta(tela, estado["pergunta_atual"], estado["tempo_pergunta"], mouse)
    elif estado.get("resultado_pergunta"):
        _desenhar_resultado_pergunta(tela, estado["resultado_pergunta"])
    if estado["countdown"] > 0:
        valor = min(3, max(1, int(estado["countdown"] + 0.99)))
        texto = "VAI!" if estado["countdown"] < 0.3 else str(valor)
        _overlay(tela, texto, "PREPARE-SE")
    elif estado["morto"] and estado.get("explosao_bomba"):
        _overlay_explosao(tela)
    elif estado["morto"]:
        _overlay(tela, "VOCÊ BATEU!", "R: TENTAR DE NOVO    ESC: VOLTAR")
    elif estado["vencedor"]:
        _overlay(tela, estado["vencedor"],
                 estado.get("resumo_placar", "R: CORRER DE NOVO    ESC: VOLTAR"))
    elif estado["notificacoes"]:
        _overlay_notificacao(tela, estado["notificacoes"][-1]["texto"])


_CACHE_SPRITES = {}


def _sprite(nome, tamanho):
    chave = (nome, tamanho)
    if chave not in _CACHE_SPRITES:
        imagem = pygame.image.load(f"assets/{nome}").convert_alpha()
        _CACHE_SPRITES[chave] = pygame.transform.smoothscale(imagem, tamanho)
    return _CACHE_SPRITES[chave]


def _desenhar_explosao(tela, posicao):
    explosao = _sprite("explosao.png", (110, 110))
    tela.blit(explosao, explosao.get_rect(center=(int(posicao["x"]), posicao["y"])))


def _overlay_explosao(tela):
    camada = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
    camada.fill((0, 0, 0, 24))
    tela.blit(camada, (0, 0))
    painel = pygame.Rect(175, 208, 650, 178)
    fundo_painel = pygame.Surface(painel.size, pygame.SRCALPHA)
    fundo_painel.fill((7, 12, 27, 150))
    tela.blit(fundo_painel, painel.topleft)
    pygame.draw.rect(tela, (255, 100, 55), painel, 3, border_radius=16)
    _texto_espacado(tela, "VOCE EXPLODIU", fonte(42), (255, 218, 120), 500, 260, 3)
    _texto(tela, "R: TENTAR DE NOVO    ESC: VOLTAR", fonte(14),
           (245, 245, 255), 500, 333, centro=True)


def _texto_espacado(tela, conteudo, tipo, cor, centro_x, y, espacamento):
    conteudo = str(conteudo)
    larguras = [tipo.size(letra)[0] for letra in conteudo]
    largura_total = sum(larguras) + espacamento * max(0, len(conteudo) - 1)
    x = centro_x - largura_total // 2
    for letra, largura in zip(conteudo, larguras):
        if letra != " ":
            imagem = tipo.render(letra, True, cor)
            tela.blit(imagem, (x, y - imagem.get_height() // 2))
        x += largura + espacamento


def _desenhar_pista(tela, estado):
    inicio = -int(estado["scroll"])
    for indice in range(-1, 5):
        x = inicio + indice * LARGURA
        tela.blit(estado["fundo"], (x, 0))


def _desenhar_itens(tela, estado):
    tamanhos = {"credito": (39, 39), "boost": (43, 43), "escudo": (42, 42),
                "oleo": (49, 43), "pergunta": (54, 54), "bomba": (50, 50)}
    for item in estado["itens"]:
        if item["coletado"] and item["tipo"] != "oleo":
            continue
        x = _x_na_tela(estado, item["distancia"])
        if -60 < x < LARGURA + 60:
            arquivo = "caixa_perguntas.png" if item["tipo"] == "pergunta" else item["tipo"] + ".png"
            imagem = _sprite(arquivo, tamanhos[item["tipo"]])
            tela.blit(imagem, imagem.get_rect(center=(int(x), FAIXAS_Y[item["faixa"]])))


def _desenhar_chegada_portal(tela, estado):
    jogador = estado["jogador"]
    x_linha = _x_na_tela(estado, DISTANCIA_PISTA)

    if -80 < x_linha < LARGURA + 80:
        linha = _sprite("linha_de_chegada.png", (42, 200))
        tela.blit(linha, linha.get_rect(topleft=(int(x_linha), 310)))

    if estado["etapa"] < len(estado["rota"]) - 1:
        x_portal = _x_na_tela(estado, DISTANCIA_PORTAL)
        if -100 < x_portal < LARGURA + 100:
            portal = _sprite("portal.png", (110, 190))
            tela.blit(portal, portal.get_rect(center=(int(x_portal), 397)))


def _x_na_tela(estado, progresso):
    progresso_camera = estado.get("camera_progresso_congelada")
    if progresso_camera is None:
        progresso_camera = estado["jogador"]["progresso"]
    x_camera = min(500.0, 150.0 + progresso_camera * 0.07)
    return x_camera + (progresso - progresso_camera) * ESCALA_MUNDO


def _desenhar_hud(tela, estado):
    camada = pygame.Surface((LARGURA, 104), pygame.SRCALPHA)
    camada.fill((0, 0, 0, 155))
    tela.blit(camada, (0, 0))
    pygame.draw.line(tela, (70, 225, 255), (0, 104), (LARGURA, 104), 2)
    _texto(tela, NOMES_PISTAS[estado["pista"]], fonte(17), (100, 240, 255), 18, 13)
    painel_creditos = _sprite("creditos.png", (160, 42))
    tela.blit(painel_creditos, (14, 58))
    saldo = str(estado["jogador"]["creditos"])
    tipo_saldo = fonte(16)
    while (tipo_saldo.size(saldo)[0] + len(saldo) > 34
           and tipo_saldo.get_height() > 10):
        tipo_saldo = fonte(tipo_saldo.get_height() - 1)
    imagem_saldo = renderizar_espacado(tipo_saldo, saldo, (255, 219, 75))
    tela.blit(imagem_saldo, imagem_saldo.get_rect(center=(40, 79)))
    _texto(tela, f"VELOCIDADE {int(estado['jogador']['velocidade']):03d}", fonte(12), (220, 245, 255), 460, 17)
    distancia_restante = max(0, int(DISTANCIA_PISTA - estado["jogador"]["progresso"]))
    _texto(tela, f"CHEGADA {distancia_restante:04d}m", fonte(12), (255, 230, 150), 460, 47)
    progresso = min(1.0, estado["jogador"]["progresso"] / DISTANCIA_PISTA)
    pygame.draw.rect(tela, (20, 28, 55), (460, 76, 260, 12), border_radius=6)
    pygame.draw.rect(tela, (75, 230, 255), (460, 76, int(260 * progresso), 12), border_radius=6)
    ativos = []
    for nome, rotulo in (("boost", "BOOST"), ("escudo", "ESCUDO"), ("oleo", "ÓLEO")):
        if estado["jogador"][nome] > 0:
            ativos.append(f"{rotulo} {estado['jogador'][nome]:.0f}s")
    if estado["jogador"]["aceleracao"] > 0:
        ativos.append("TURBO CURTO")
    texto_ativos = " | ".join(ativos) if ativos else "ESPAÇO: ACELERAR"
    _texto(tela, texto_ativos, fonte(10), (255, 255, 255), 735, 76)


def _desenhar_pergunta(tela, pergunta, tempo_restante, mouse=None):
    from escolher_carro import escala_pulso
    camada = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
    camada.fill((0, 0, 0, 205))
    tela.blit(camada, (0, 0))
    painel = pygame.Rect(65, 82, 870, 440)
    pygame.draw.rect(tela, (10, 18, 45), painel, border_radius=12)
    pygame.draw.rect(tela, (75, 230, 255), painel, 3, border_radius=12)
    _texto(tela, "DESAFIO! RESPONDA PARA GANHAR CRÉDITOS", fonte(18), (100, 240, 255), 500, 119, centro=True)
    cor_tempo = (255, 105, 115) if tempo_restante <= 3 else (255, 225, 105)
    segundos = max(1, math.ceil(tempo_restante))
    _texto(tela, f"TEMPO: {segundos:02d}", fonte(14), cor_tempo, 500, 156, centro=True)
    fonte_pergunta = fonte(15)
    linhas_pergunta = quebrar_linhas(pergunta[0], fonte_pergunta, 800)
    _texto_multilinha(tela, linhas_pergunta, fonte_pergunta, (255, 255, 255), 500, 205)
    for i, (alternativa, retangulo) in enumerate(zip(pergunta[1], _retangulos_respostas())):
        hover = mouse is not None and retangulo.collidepoint(mouse)
        escala = (1.06 if hover else 1.0) * escala_pulso(("resposta", i))
        exibido = pygame.Rect(0, 0, int(retangulo.width * escala), int(retangulo.height * escala))
        exibido.center = retangulo.center
        cor_fundo = (28, 62, 112) if hover else (18, 35, 75)
        pygame.draw.rect(tela, cor_fundo, exibido, border_radius=8)
        pygame.draw.rect(tela, (100, 235, 255) if hover else (75, 180, 230), exibido, 2, border_radius=8)
        texto = f"{chr(65+i)}) {alternativa}"
        tamanho = max(9, int(14 * escala))
        tipo = fonte(tamanho)
        linhas_resposta = quebrar_linhas(texto, tipo, exibido.width - 28)
        _texto_multilinha(tela, linhas_resposta, tipo, (255, 225, 145),
                          exibido.centerx, exibido.centery)
    _texto(tela, "CLIQUE EM UMA ALTERNATIVA", fonte(12), (200, 215, 240), 500, 473, centro=True)


def _texto_multilinha(tela, linhas, tipo, cor, centro_x, centro_y):
    altura_linha = tipo.get_linesize()
    y = centro_y - (len(linhas) - 1) * altura_linha / 2
    for indice, linha in enumerate(linhas):
        _texto(tela, linha, tipo, cor, centro_x, int(y + indice * altura_linha), centro=True)


def _desenhar_resultado_pergunta(tela, resultado):
    camada = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
    camada.fill((0, 0, 0, 210))
    tela.blit(camada, (0, 0))
    painel = pygame.Rect(155, 205, 690, 190)
    pygame.draw.rect(tela, (10, 18, 45), painel, border_radius=12)
    pygame.draw.rect(tela, (75, 230, 255), painel, 3, border_radius=12)
    cor = (115, 255, 145) if resultado.startswith("RESPOSTA CERTA") else (255, 125, 145)
    _texto(tela, resultado, fonte(20), cor, 500, 270, centro=True)
    _texto(tela, "ESPAÇO PARA CONTINUAR", fonte(12), (235, 240, 255), 500, 330, centro=True)


def _desenhar_escudo(tela, x, y):
    halo = pygame.Surface((166, 83), pygame.SRCALPHA)
    pygame.draw.ellipse(halo, (70, 235, 255, 45), halo.get_rect())
    pygame.draw.ellipse(halo, (90, 245, 255, 220), halo.get_rect(), 3)
    tela.blit(halo, halo.get_rect(center=(int(x), y)))


def _overlay(tela, titulo, subtitulo):
    camada = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
    camada.fill((0, 0, 0, 158))
    tela.blit(camada, (0, 0))
    tamanho = 46 if titulo in ("1", "2", "3", "VAI!") else 20
    cor = (100, 245, 255) if tamanho > 30 else (255, 115, 145)
    _texto(tela, titulo, fonte(tamanho), cor, 500, 260, centro=True)
    _texto(tela, subtitulo, fonte(12), (240, 245, 255), 500, 325, centro=True)


def _overlay_notificacao(tela, texto):
    banner = pygame.Surface((480, 38), pygame.SRCALPHA)
    banner.fill((0, 0, 0, 165))
    tela.blit(banner, banner.get_rect(center=(500, 128)))
    _texto(tela, texto, fonte(13), (255, 238, 125), 500, 128, centro=True)


def _texto(tela, conteudo, tipo, cor, x, y, centro=False):
    imagem = renderizar_espacado(tipo, conteudo, cor)
    rect = imagem.get_rect()
    if centro:
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)
    tela.blit(imagem, rect)
