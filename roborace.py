import random

# ==========================================
# CONFIGURAÇÕES DO JOGO
# ==========================================

ROBOS = ["Vermelho", "Verde", "Azul"]
CHEGADA = 30

CUSTO_TURBO = 3
CUSTO_ESCUDO = 2
CUSTO_RECUPERACAO = 2


# ==========================================
# PERGUNTAS DE CONHECIMENTOS GERAIS
# ==========================================

PERGUNTAS = [
    {
        "pergunta": "Qual é o maior planeta do Sistema Solar?",
        "a": "Terra",
        "b": "Júpiter",
        "c": "Saturno",
        "d": "Marte",
        "resposta": "b"
    },
    {
        "pergunta": "Em que ano ocorreu a Proclamação da República no Brasil?",
        "a": "1822",
        "b": "1888",
        "c": "1889",
        "d": "1891",
        "resposta": "c"
    },
    {
        "pergunta": "Qual é o maior oceano do planeta?",
        "a": "Atlântico",
        "b": "Índico",
        "c": "Ártico",
        "d": "Pacífico",
        "resposta": "d"
    },
    {
        "pergunta": "Qual é o elemento químico representado pela letra O?",
        "a": "Ouro",
        "b": "Oxigênio",
        "c": "Ósmio",
        "d": "Prata",
        "resposta": "b"
    },
    {
        "pergunta": "Qual país possui a maior população do mundo?",
        "a": "Índia",
        "b": "Estados Unidos",
        "c": "Brasil",
        "d": "Japão",
        "resposta": "a"
    },
    {
        "pergunta": "Quem escreveu Dom Casmurro?",
        "a": "José de Alencar",
        "b": "Carlos Drummond",
        "c": "Machado de Assis",
        "d": "Monteiro Lobato",
        "resposta": "c"
    }
]


# ==========================================
# FUNÇÃO PARA JOGAR O DADO
# ==========================================

def jogar_dado():

    print("\n🎲 Jogando o dado...")

    dado = random.randint(1, 5)

    print("Resultado do dado:", dado)

    return dado


# ==========================================
# SORTEAR AS CASAS DE BÔNUS
# ==========================================

def sortear_bonus():

    casas = random.sample(range(2, CHEGADA), 20)

    tipos_bonus = [1, 1, 1, 3, 3, 3, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7]

    random.shuffle(tipos_bonus)

    bonus = {}

    for i in range(20):
        bonus[casas[i]] = tipos_bonus[i]

    return bonus

# ==========================================
# ESCOLHER O ROBÔ
# ==========================================

def escolher_robo():

    print("\nESCOLHA SEU ROBÔ")

    for i in range(len(ROBOS)):
        print(i + 1, "-", ROBOS[i])

    escolha = int(input("Digite o número do robô: "))

    while escolha < 1 or escolha > 3:

        print("Opção inválida!")

        escolha = int(input("Escolha entre 1 e 3: "))

    return ROBOS[escolha - 1]


# ==========================================
# MOSTRAR AS POSIÇÕES
# ==========================================

def mostrar_posicoes(posicoes):

    print("\n--- POSIÇÕES DOS ROBÔS ---")

    for robo in ROBOS:

        print(robo + ":", posicoes[robo], "/", CHEGADA)


# ==========================================
# MOSTRAR STATUS DO JOGADOR
# ==========================================

def mostrar_status(estatisticas, habilidades):

    print("\n--- STATUS DO JOGADOR ---")

    print("Acertos:", estatisticas["acertos"])
    print("Saldo de créditos:", estatisticas["saldo"])

    print(
        "Turbo disponível:",
        "Sim" if habilidades["turbo"] else "Não"
    )

    print(
        "Escudo disponível:",
        "Sim" if habilidades["escudo"] else "Não"
    )


# ==========================================
# SISTEMA DE COMPRA DE HABILIDADES
# ==========================================

def comprar_habilidades(estatisticas, habilidades, historico):

    while True:

        print("\n========== LOJA DE HABILIDADES ==========")

        print("Seu saldo:", estatisticas["saldo"], "créditos")

        print("\n1 - Turbo (3 créditos)")
        print("2 - Escudo (2 créditos)")
        print("0 - Continuar corrida")

        escolha = input("\nEscolha uma opção: ").strip()

        if escolha == "0":

            print("Continuando a corrida...")
            break

        elif escolha == "1":

            if habilidades["turbo"]:

                print("Você já possui um Turbo!")

            elif estatisticas["saldo"] >= CUSTO_TURBO:

                estatisticas["saldo"] -= CUSTO_TURBO

                estatisticas["creditos_gastos"] += CUSTO_TURBO

                habilidades["turbo"] = True

                estatisticas["turbos_comprados"] += 1

                print("\nTurbo comprado com sucesso!")
                print("Ele acrescentará 3 casas na próxima jogada.")

                historico.append(
                    "Jogador comprou Turbo por 3 créditos."
                )

            else:

                print("Créditos insuficientes para comprar Turbo!")

        elif escolha == "2":

            if habilidades["escudo"]:

                print("Você já possui um Escudo!")

            elif estatisticas["saldo"] >= CUSTO_ESCUDO:

                estatisticas["saldo"] -= CUSTO_ESCUDO

                estatisticas["creditos_gastos"] += CUSTO_ESCUDO

                habilidades["escudo"] = True

                estatisticas["escudos_comprados"] += 1

                print("\nEscudo comprado com sucesso!")
                print("Ele protegerá você contra a perda do bônus +3.")

                historico.append(
                    "Jogador comprou Escudo por 2 créditos."
                )

            else:

                print("Créditos insuficientes para comprar Escudo!")

        else:

            print("Opção inválida!")


# ==========================================
# FAZER PERGUNTA AO JOGADOR
# ==========================================

def fazer_pergunta(estatisticas):

    pergunta = random.choice(PERGUNTAS)

    print("\n*** DESAFIO DE CONHECIMENTOS GERAIS ***")

    print(pergunta["pergunta"])

    print("A)", pergunta["a"])
    print("B)", pergunta["b"])
    print("C)", pergunta["c"])
    print("D)", pergunta["d"])

    resposta = input("Sua resposta: ").lower().strip()

    estatisticas["perguntas"] += 1

    if resposta == pergunta["resposta"]:

        print("\nResposta correta!")
        print("Você ganhou 1 crédito!")

        estatisticas["acertos"] += 1

        estatisticas["saldo"] += 1

        estatisticas["creditos_ganhos"] += 1

        return True

    else:

        print("\nResposta incorreta!")

        print(
            "Resposta correta:",
            pergunta["resposta"].upper()
        )

        estatisticas["erros"] += 1

        return False


# ==========================================
# SISTEMA DE RECUPERAÇÃO
# ==========================================

def recuperar_bonus(estatisticas, historico):

    if estatisticas["saldo"] >= CUSTO_RECUPERACAO:

        print("\nVocê perdeu o bônus +3.")

        print("Deseja utilizar 2 créditos para recuperar o bônus?")

        resposta = input("Digite S para sim ou N para não: ").lower().strip()

        if resposta == "s":

            estatisticas["saldo"] -= CUSTO_RECUPERACAO

            estatisticas["creditos_gastos"] += CUSTO_RECUPERACAO

            estatisticas["recuperacoes_utilizadas"] += 1

            print("\nRecuperação ativada!")

            print("Você recuperou as 3 casas do bônus!")

            historico.append(
                "Jogador utilizou Recuperação por 2 créditos."
            )

            return True

        else:

            print("Você decidiu não utilizar a Recuperação.")

    else:

        print("Você não possui créditos suficientes para Recuperação.")

    return False


# ==========================================
# VERIFICAR E APLICAR BÔNUS
# ==========================================

def verificar_bonus(
    robo,
    posicoes,
    bonus,
    jogador,
    historico,
    estatisticas,
    habilidades
):

    posicao = posicoes[robo]

    if posicao in bonus:

        tipo = bonus[posicao]

        print(
            "\n",
            robo,
            "caiu em uma casa de bônus +" + str(tipo)
        )

        # BÔNUS +1
        if tipo == 1:

            posicoes[robo] += 1

            historico.append(
                robo + " recebeu bônus +1."
            )

        # BÔNUS +7
        elif tipo == 7:

            posicoes[robo] += 7

            historico.append(
                robo + " recebeu bônus +7."
            )

        # BÔNUS +3
        elif tipo == 3:

            if robo == jogador:

                acertou = fazer_pergunta(estatisticas)

                if acertou:

                    posicoes[robo] += 8

                    historico.append(
                        robo + " acertou a pergunta e recebeu +8 casas."
                    )

                else:

                    if habilidades["escudo"]:

                        print("\nSeu Escudo protegeu você!")

                        print("Você manteve o bônus +3.")

                        habilidades["escudo"] = False

                        estatisticas["escudos_utilizados"] += 1

                        posicoes[robo] += 3

                        historico.append(
                            "Jogador utilizou Escudo para proteger o bônus +3."
                        )

                    else:

                        recuperou = recuperar_bonus(
                            estatisticas,
                            historico
                        )

                        if recuperou:

                            posicoes[robo] += 3

                        else:

                            print("Você perdeu o bônus +3.")

                            historico.append(
                                robo + " errou a pergunta e perdeu o bônus +3."
                            )

            else:

                posicoes[robo] += 3

                print(robo, "recebeu bônus +3!")

                historico.append(
                    robo + " recebeu bônus +3."
                )

        # LIMITAR A POSIÇÃO À CHEGADA
        if posicoes[robo] > CHEGADA:

            posicoes[robo] = CHEGADA


# ==========================================
# INICIAR O JOGO
# ==========================================

def jogar():

    print("================================")
    print("          JOGO ROBORACE")
    print("================================")

    jogador = escolher_robo()

    print("\nVocê escolheu o robô", jogador)

    # POSIÇÕES INICIAIS
    posicoes = {}

    for robo in ROBOS:

        posicoes[robo] = 0

    # ESTATÍSTICAS DO JOGADOR
    estatisticas = {
        "perguntas": 0,
        "acertos": 0,
        "erros": 0,
        "saldo": 0,
        "creditos_ganhos": 0,
        "creditos_gastos": 0,
        "turbos_comprados": 0,
        "escudos_comprados": 0,
        "turbos_utilizados": 0,
        "escudos_utilizados": 0,
        "recuperacoes_utilizadas": 0

    }

    # HABILIDADES DO JOGADOR
    habilidades = {

        "turbo": False,
        "escudo": False

    }

    # SORTEAR CASAS DE BÔNUS
    bonus = sortear_bonus()

    print("\nCASAS DE BÔNUS SORTEADAS:")

    for casa in sorted(bonus):

        print(
            "Casa",
            casa,
            "-> +" + str(bonus[casa])
        )

    rodada = 1

    historico = []

    vencedor = None

    print("\nA CORRIDA VAI COMEÇAR!")

    # ======================================
    # INICIAR CORRIDA
    # ======================================

    while vencedor is None:

        print("\n========== RODADA", rodada, "==========")

        for robo in ROBOS:

            print("\nVez do robô:", robo)

            # MOSTRAR STATUS E LOJA DO JOGADOR
            if robo == jogador:

                mostrar_status(estatisticas, habilidades)

                comprar_habilidades(
                    estatisticas,
                    habilidades,
                    historico
                )

            # ESPERAR ANTES DE CADA LANÇAMENTO
            input(
                "Pressione ENTER para jogar o dado..."
            )

            # JOGAR O DADO
            movimento = jogar_dado()

            # APLICAR TURBO
            if robo == jogador and habilidades["turbo"]:

                print("\n🚀 TURBO ATIVADO!")

                print("Você ganhou mais 3 casas!")

                movimento += 3

                habilidades["turbo"] = False

                estatisticas["turbos_comprados"] -= 0

                estatisticas["turbos_utilizados"] = (
                    estatisticas.get("turbos_utilizados", 0) + 1
                )

                historico.append(
                    "Jogador utilizou Turbo (+3 casas)."
                )

            # MOVIMENTAR O ROBÔ
            posicoes[robo] += movimento

            if posicoes[robo] > CHEGADA:

                posicoes[robo] = CHEGADA

            print(
                robo,
                "avançou",
                movimento,
                "casas."
            )

            # VERIFICAR BÔNUS
            verificar_bonus(
                robo,
                posicoes,
                bonus,
                jogador,
                historico,
                estatisticas,
                habilidades
            )

            print(
                "Posição atual:",
                posicoes[robo]
            )

        # MOSTRAR POSIÇÕES
        mostrar_posicoes(posicoes)

        # VERIFICAR VENCEDOR OU EMPATE
        vencedores = []

        for robo in ROBOS:

            if posicoes[robo] >= CHEGADA:

                vencedores.append(robo)

        if len(vencedores) == 1:

            vencedor = vencedores[0]

        elif len(vencedores) > 1:

            vencedor = (
                "Empate entre " + " e ".join(vencedores)
            )

        rodada += 1

    # ======================================
    # RELATÓRIO FINAL
    # ======================================

    print("\n================================")
    print("          FIM DA CORRIDA")
    print("================================")

    if vencedor == jogador:

        print("PARABÉNS! VOCÊ VENCEU!")

    elif jogador in vencedores:

        print("VOCÊ PARTICIPOU DO EMPATE!")

    else:

        print("O vencedor foi:", vencedor)

    print("\nVENCEDOR:", vencedor)

    print("ROBÔ DO JOGADOR:", jogador)

    print("TOTAL DE RODADAS:", rodada - 1)

    # RESULTADO FINAL
    print("\n--- RESULTADO FINAL ---")

    for robo in ROBOS:

        print(
            robo + ":",
            posicoes[robo],
            "casas"
        )

    # DESEMPENHO DO JOGADOR
    print("\n--- DESEMPENHO DO JOGADOR ---")

    print(
        "Perguntas respondidas:",
        estatisticas["perguntas"]
    )

    print(
        "Acertos:",
        estatisticas["acertos"]
    )

    print(
        "Erros:",
        estatisticas["erros"]
    )

    # SISTEMA DE CRÉDITOS
    print("\n--- SISTEMA DE CRÉDITOS ---")

    print("Saldo inicial: 0")

    print(
        "Créditos conquistados:",
        estatisticas["creditos_ganhos"]
    )

    print(
        "Créditos utilizados:",
        estatisticas["creditos_gastos"]
    )

    print(
        "SALDO FINAL:",
        estatisticas["saldo"]
    )

    # HABILIDADES
    print("\n--- HABILIDADES ---")

    print(
        "Turbos comprados:",
        estatisticas["turbos_comprados"]
    )

    print(
        "Turbos utilizados:",
        estatisticas["turbos_utilizados"]
    )

    print(
        "Escudos comprados:",
        estatisticas["escudos_comprados"]
    )

    print(
        "Escudos utilizados:",
        estatisticas["escudos_utilizados"]
    )

    print(
        "Recuperações utilizadas:",
        estatisticas["recuperacoes_utilizadas"]
    )

    print(
        "Turbo disponível:",
        "Sim" if habilidades["turbo"] else "Não"
    )

    print(
        "Escudo disponível:",
        "Sim" if habilidades["escudo"] else "Não"
    )

    # HISTÓRICO DE BÔNUS
    print("\n--- HISTÓRICO DE BÔNUS ---")

    if len(historico) == 0:

        print("Nenhum bônus foi ativado.")

    else:

        for evento in historico:

            print("-", evento)

    print("\nJOGO ENCERRADO!")


# ==========================================
# EXECUTAR O JOGO
# ==========================================

jogar()
