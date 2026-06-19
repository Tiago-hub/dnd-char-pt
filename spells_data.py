# spells_data.py - Magias do Livro do Jogador D&D 5e (níveis 0 a 2) em português
MAGIAS = {
    # ============ TRUQUES (Nível 0) ============
    "Ataque Certeiro": {
        "nivel": 0,
        "escola": "Adivinhação",
        "conjuracao": "1 ação",
        "alcance": "9 metros",
        "componentes": "S",
        "duracao": "Concentração, até 1 rodada",
        "classes": ["Feiticeiro", "Mago"],
        "descricao": "Você estende a mão e aponta o dedo para um alvo no alcance. Sua magia lhe concede uma breve intuição sobre as defesas do alvo. Na sua próxima rodada, você tem vantagem na primeira jogada de ataque contra o alvo, desde que a magia não tenha terminado."
    },
    "Consertar": {
        "nivel": 0,
        "escola": "Transmutação",
        "conjuracao": "1 minuto",
        "alcance": "Toque",
        "componentes": "V, S, M (duas pedras-ímã)",
        "duracao": "Instantânea",
        "classes": ["Bardo", "Bruxo", "Clérigo", "Druida", "Feiticeiro", "Mago"],
        "descricao": "Este truque repara uma única fissura ou rasgo em um objeto que você toca, como um elo de corrente quebrado, duas metades de uma chave partida, uma capa rasgada ou um odre vazando. A fissura ou rasgo não pode ter mais de 30 centímetros em qualquer dimensão, e você deve tocar o objeto. O dano é reparado, mas a magia não pode restaurar itens mágicos ou construtos."
    },
    "Globos de Luz": {
        "nivel": 0,
        "escola": "Evocação",
        "conjuracao": "1 ação",
        "alcance": "36 metros",
        "componentes": "V, S, M (fósforo ou vagalume)",
        "duracao": "1 hora",
        "classes": ["Bardo", "Clérigo", "Druida", "Feiticeiro", "Mago"],
        "descricao": "Você cria até quatro esferas de luz, que lembram tochas, e as faz flutuar dentro do alcance. Elas emitem luz plena em um raio de 6 metros e penumbra por mais 6 metros. Você pode, com uma ação bônus, mover as esferas até 18 metros. As esferas se apagam se ultrapassarem o alcance da magia."
    },
    "Luz": {
        "nivel": 0,
        "escola": "Evocação",
        "conjuracao": "1 ação",
        "alcance": "Toque",
        "componentes": "V, M (vagalume ou musgo fosforescente)",
        "duracao": "1 hora",
        "classes": ["Bardo", "Bruxo", "Clérigo", "Feiticeiro", "Mago"],
        "descricao": "Você toca um objeto que não tenha mais de 3 metros em sua maior dimensão. Até a magia terminar, o objeto emite luz plena em um raio de 6 metros e penumbra por mais 6 metros. A luz pode ser colorida como você quiser. Coberto completamente por algo opaco, o efeito é bloqueado. A magia termina se você conjurá-la novamente ou dispensá-la com uma ação."
    },
    "Mãos Mágicas": {
        "nivel": 0,
        "escola": "Conjuração",
        "conjuracao": "1 ação",
        "alcance": "9 metros",
        "componentes": "V, S",
        "duracao": "1 minuto",
        "classes": ["Bardo", "Bruxo", "Feiticeiro", "Mago"],
        "descricao": "Uma mão espectral flutuante aparece em um ponto que você escolher dentro do alcance. A mão dura pela duração ou até ser dispensada. Ela pode manipular um objeto, abrir uma porta ou recipiente destrancado, guardar ou pegar um item de um recipiente aberto ou derramar o conteúdo de um frasco. A mão não pode atacar, ativar itens mágicos ou carregar mais de 4,5 kg."
    },
    "Mensagem": {
        "nivel": 0,
        "escola": "Transmutação",
        "conjuracao": "1 ação",
        "alcance": "36 metros",
        "componentes": "V, S, M (um pedaço de fio de cobre)",
        "duracao": "1 rodada",
        "classes": ["Bardo", "Bruxo", "Feiticeiro", "Mago"],
        "descricao": "Você aponta o dedo para uma criatura no alcance e sussurra uma mensagem. O alvo (e só ele) ouve a mensagem e pode responder com um sussurro que só você ouve. A magia pode atravessar barreiras sólidas se você conhece o alvo e sabe que ele está além da barreira. O silêncio mágico, 30 cm de pedra, 2,5 cm de metal comum, uma fina lâmina de chumbo ou 90 cm de madeira ou terra bloqueiam a magia."
    },
    "Proteção Contra Lâminas": {
        "nivel": 0,
        "escola": "Abjuração",
        "conjuracao": "1 ação",
        "alcance": "Toque",
        "componentes": "V, S, M (uma luva de metal)",
        "duracao": "1 rodada",
        "classes": ["Clérigo", "Druida"],
        "descricao": "Você toca uma criatura voluntária. Até o início do seu próximo turno, ela recebe resistência a dano de concussão, cortante e perfurante de armas não mágicas."
    },
    "Rajada de Veneno": {
        "nivel": 0,
        "escola": "Conjuração",
        "conjuracao": "1 ação",
        "alcance": "3 metros",
        "componentes": "V, S",
        "duracao": "Instantânea",
        "classes": ["Bruxo", "Feiticeiro", "Mago"],
        "descricao": "Você cospe uma baforada de veneno em um cone de 3 metros. As criaturas na área devem fazer um teste de resistência de Constituição; se falharem, sofrem 1d12 de dano de veneno."
    },
    "Raio de Fogo": {
        "nivel": 0,
        "escola": "Evocação",
        "conjuracao": "1 ação",
        "alcance": "36 metros",
        "componentes": "V, S",
        "duracao": "Instantânea",
        "classes": ["Bruxo", "Feiticeiro", "Mago"],
        "descricao": "Você arremessa um projétil flamejante contra uma criatura ou objeto no alcance. Faça um ataque à distância com magia. Se acertar, o alvo sofre 1d10 de dano de fogo. Um objeto inflamável atingido por esta magia pega fogo se não estiver sendo vestido ou carregado."
    },
    "Resistência": {
        "nivel": 0,
        "escola": "Abjuração",
        "conjuracao": "1 ação",
        "alcance": "Toque",
        "componentes": "V, S, M (um manto em miniatura)",
        "duracao": "Concentração, até 1 minuto",
        "classes": ["Clérigo", "Druida"],
        "descricao": "Você toca uma criatura voluntária. Uma vez antes da magia terminar, o alvo pode rolar um d4 e adicionar o número rolado a um teste de resistência de sua escolha. Ele pode rolar o d4 antes ou depois de fazer o teste."
    },
    "Salpicar Ácido": {
        "nivel": 0,
        "escola": "Evocação",
        "conjuracao": "1 ação",
        "alcance": "18 metros",
        "componentes": "V, S",
        "duracao": "Instantânea",
        "classes": ["Feiticeiro", "Mago"],
        "descricao": "Você arremessa uma bolha de ácido. Escolha uma criatura no alcance ou duas criaturas a até 1,5 metro uma da outra. Um alvo deve passar em um teste de resistência de Destreza ou sofrer 1d6 de dano de ácido."
    },
    "Toque Chocante": {
        "nivel": 0,
        "escola": "Evocação",
        "conjuracao": "1 ação",
        "alcance": "Toque",
        "componentes": "V, S",
        "duracao": "Instantânea",
        "classes": ["Bruxo", "Feiticeiro", "Mago"],
        "descricao": "Eletricidade emana de suas mãos para causar um choque em uma criatura que você tenta tocar. Faça um ataque corpo a corpo com magia. Você tem vantagem se o alvo estiver usando armadura de metal. Se acertar, o alvo sofre 1d8 de dano de raio e não pode realizar reações até o início do próximo turno dele."
    },
    "Zombaria Viciosa": {
        "nivel": 0,
        "escola": "Encantamento",
        "conjuracao": "1 ação",
        "alcance": "18 metros",
        "componentes": "V",
        "duracao": "Instantânea",
        "classes": ["Bardo"],
        "descricao": "Você insulta uma criatura no alcance com palavras carregadas de magia. O alvo deve fazer um teste de resistência de Sabedoria. Se falhar, sofre 1d4 de dano psíquico e tem desvantagem no primeiro ataque que fizer antes do fim do próximo turno dele."
    },

    # ============ MAGIAS DE 1º NÍVEL ============
    "Curar Ferimentos": {
        "nivel": 1,
        "escola": "Evocação",
        "conjuracao": "1 ação",
        "alcance": "Toque",
        "componentes": "V, S",
        "duracao": "Instantânea",
        "classes": ["Bardo", "Clérigo", "Druida", "Paladino", "Patrulheiro"],
        "descricao": "Uma criatura que você toca recupera uma quantidade de pontos de vida igual a 1d8 + seu modificador de atributo de conjuração. Esta magia não funciona em mortos-vivos ou construtos."
    },
    "Dardo de Ácido": {
        "nivel": 1,
        "escola": "Evocação",
        "conjuracao": "1 ação",
        "alcance": "27 metros",
        "componentes": "V, S, M (uma folha de hera e um ácido)",
        "duracao": "Instantânea",
        "classes": ["Feiticeiro", "Mago"],
        "descricao": "Um dardo verde brilhante de ácido voa em direção a um alvo dentro do alcance, explodindo em um líquido corrosivo. Faça um ataque à distância com magia. Se acertar, o alvo sofre 4d4 de dano de ácido imediatamente e 2d4 de dano de ácido no final do próximo turno dele."
    },
    "Dormência": {
        "nivel": 1,
        "escola": "Encantamento",
        "conjuracao": "1 ação",
        "alcance": "27 metros",
        "componentes": "V, S, M (uma pitada de areia fina, pétalas de rosa ou um grilo)",
        "duracao": "1 minuto",
        "classes": ["Bardo", "Bruxo", "Feiticeiro", "Mago"],
        "descricao": "Jogue um punhado de areia ou pétalas no ar. Criaturas em uma área de 6 metros de raio, centrada num ponto à sua escolha dentro do alcance, devem ser bem-sucedidas num teste de resistência de Sabedoria ou caem inconscientes até a magia terminar, sofrerem dano ou alguém usar uma ação para sacudi-las ou esbofeteá-las."
    },
    "Escudo Arcano": {
        "nivel": 1,
        "escola": "Abjuração",
        "conjuracao": "1 reação, que você pode realizar quando for atingido por um ataque ou alvo da magia Mísseis Mágicos",
        "alcance": "Pessoal",
        "componentes": "V, S",
        "duracao": "1 rodada",
        "classes": ["Bruxo", "Feiticeiro", "Mago"],
        "descricao": "Uma barreira invisível de força mágica aparece e protege você. Até o início do seu próximo turno, você recebe +5 na CA, incluindo contra o ataque que desencadeou a reação, e você não sofre dano de Mísseis Mágicos."
    },
    "Fogo das Fadas": {
        "nivel": 1,
        "escola": "Evocação",
        "conjuracao": "1 ação",
        "alcance": "18 metros",
        "componentes": "V",
        "duracao": "Concentração, até 1 minuto",
        "classes": ["Bardo", "Druida"],
        "descricao": "Cada objeto ou criatura em um cubo de 6 metros dentro do alcance é contornado por luz azul, verde ou violeta (sua escolha). Qualquer criatura na área deve fazer um teste de resistência de Destreza; se falhar, fica banhada pela luz. Pela duração, objetos e criaturas afetadas emitem luz plena num raio de 3 metros e não podem se beneficiar de invisibilidade. Qualquer ataque feito contra uma criatura ou objeto afetado tem vantagem."
    },
    "Mísseis Mágicos": {
        "nivel": 1,
        "escola": "Evocação",
        "conjuracao": "1 ação",
        "alcance": "36 metros",
        "componentes": "V, S",
        "duracao": "Instantânea",
        "classes": ["Bruxo", "Feiticeiro", "Mago"],
        "descricao": "Você cria três dardos brilhantes de energia mágica. Cada dardo atinge uma criatura à sua escolha que você possa ver dentro do alcance. Um dardo causa 1d4+1 de dano de energia. Os dardos atingem simultaneamente e podem ser direcionados a uma ou várias criaturas."
    },
    "Névoa Obscurecente": {
        "nivel": 1,
        "escola": "Conjuração",
        "conjuracao": "1 ação",
        "alcance": "36 metros",
        "componentes": "V, S",
        "duracao": "Concentração, até 1 hora",
        "classes": ["Bruxo", "Clérigo", "Druida", "Feiticeiro", "Mago"],
        "descricao": "Você cria uma esfera de névoa com 6 metros de raio centrada num ponto dentro do alcance. A névoa se espalha, dobrando esquinas. A área é fortemente obscurecida e perdura pela duração ou até um vento moderado (pelo menos 16 km/h) dispersá-la."
    },
    "Perdição": {
        "nivel": 1,
        "escola": "Encantamento",
        "conjuracao": "1 ação",
        "alcance": "9 metros",
        "componentes": "V, S, M (uma gota de sangue)",
        "duracao": "Concentração, até 1 minuto",
        "classes": ["Bardo", "Bruxo", "Clérigo"],
        "descricao": "Até três criaturas à sua escolha, que você possa ver dentro do alcance, devem fazer um teste de resistência de Carisma. Sempre que um alvo que falhou fizer uma jogada de ataque ou teste de resistência antes da magia terminar, ele deve rolar um d4 e subtrair o número obtido da jogada."
    },
    "Raio Adoecido": {
        "nivel": 1,
        "escola": "Necromancia",
        "conjuracao": "1 ação",
        "alcance": "18 metros",
        "componentes": "V, S",
        "duracao": "Instantânea",
        "classes": ["Bruxo", "Clérigo", "Feiticeiro", "Mago"],
        "descricao": "Um raio de energia enegrecida voa em direção a uma criatura dentro do alcance. Faça um ataque à distância com magia. Se acertar, o alvo sofre 2d8 de dano necrótico e deve fazer um teste de resistência de Constituição; se falhar, fica envenenado até o final do seu próximo turno."
    },
    "Servo Invisível": {
        "nivel": 1,
        "escola": "Conjuração (ritual)",
        "conjuracao": "1 ação",
        "alcance": "18 metros",
        "componentes": "V, S, M (um pedaço de barbante e um pouco de madeira)",
        "duracao": "1 hora",
        "classes": ["Bardo", "Bruxo", "Feiticeiro", "Mago"],
        "descricao": "Uma força invisível, sem forma, surge em um ponto à sua escolha dentro do alcance e realiza tarefas simples, conforme você ordenar. O servo pode buscar coisas, limpar, remendar, dobrar roupas, acender fogo, servir comida, abrir uma porta destrancada, etc. Ele não pode atacar e tem CA 10, 1 ponto de vida e Força 2. Se ele se afastar mais de 18 metros de você, a magia termina."
    },

    # ============ MAGIAS DE 2º NÍVEL ============
    "Arma Espiritual": {
        "nivel": 2,
        "escola": "Evocação",
        "conjuracao": "1 ação bônus",
        "alcance": "18 metros",
        "componentes": "V, S",
        "duracao": "1 minuto",
        "classes": ["Bardo", "Clérigo"],
        "descricao": "Você cria uma arma espectral flutuante dentro do alcance. Quando a conjura, você pode fazer um ataque corpo a corpo com magia contra uma criatura a 1,5 metro da arma. Se atingir, causa 1d8 + seu modificador de atributo de conjuração de dano de energia. Como ação bônus nos turnos seguintes, você pode mover a arma até 6 metros e repetir o ataque contra a mesma criatura ou outra."
    },
    "Esfera Flamejante": {
        "nivel": 2,
        "escola": "Evocação",
        "conjuracao": "1 ação",
        "alcance": "18 metros",
        "componentes": "V, S, M (um pedaço de sebo, enxofre e pó de ferro)",
        "duracao": "Concentração, até 1 minuto",
        "classes": ["Druida", "Feiticeiro", "Mago"],
        "descricao": "Uma esfera de fogo de 1,5 metro de diâmetro surge num espaço desocupado dentro do alcance. Você pode usar uma ação bônus para mover a esfera até 9 metros e fazê-la colidir com uma criatura. Essa criatura deve fazer um teste de resistência de Destreza; se falhar, sofre 2d6 de dano de fogo. Se passar, sofre metade. A esfera incendeia objetos inflamáveis que não estejam sendo vestidos ou carregados."
    },
    "Invisibilidade": {
        "nivel": 2,
        "escola": "Ilusão",
        "conjuracao": "1 ação",
        "alcance": "Toque",
        "componentes": "V, S, M (um cílio embrulhado em goma-arábica)",
        "duracao": "Concentração, até 1 hora",
        "classes": ["Bardo", "Bruxo", "Feiticeiro", "Mago"],
        "descricao": "Uma criatura que você toca se torna invisível até a magia terminar. Qualquer coisa que a criatura esteja vestindo ou carregando fica invisível enquanto estiver em seu corpo. A magia termina para um alvo que atacar ou conjurar uma magia."
    },
    "Mente Cristalina": {
        "nivel": 2,
        "escola": "Adivinhação",
        "conjuracao": "1 ação",
        "alcance": "Toque",
        "componentes": "V, S, M (um fio de cristal ou vidro)",
        "duracao": "8 horas",
        "classes": ["Bardo", "Clérigo", "Druida", "Patrulheiro", "Feiticeiro", "Mago"],
        "descricao": "Você toca uma criatura voluntária e lhe concede visão na escuridão (incluindo escuridão mágica) com alcance de 18 metros, além de vantagem em testes de Sabedoria (Percepção) e Inteligência (Investigação) para encontrar armadilhas, passagens secretas e coisas similares."
    },
    "Passo das Sombras": {
        "nivel": 2,
        "escola": "Conjuração",
        "conjuracao": "1 ação bônus",
        "alcance": "Pessoal",
        "componentes": "V",
        "duracao": "Instantânea",
        "classes": ["Bruxo", "Feiticeiro", "Mago", "Patrulheiro"],
        "descricao": "Você é envolvido por névoa prateada e se teletransporta instantaneamente para um espaço desocupado que você possa ver, a até 9 metros de distância. Imediatamente após o teleporte, você tem vantagem no primeiro ataque corpo a corpo que fizer antes do fim do turno."
    },
    "Raio Ardente": {
        "nivel": 2,
        "escola": "Evocação",
        "conjuracao": "1 ação",
        "alcance": "36 metros",
        "componentes": "V, S",
        "duracao": "Instantânea",
        "classes": ["Feiticeiro", "Mago"],
        "descricao": "Você cria três raios de fogo e os arremessa contra alvos dentro do alcance. Você pode mirar em um ou vários alvos. Faça um ataque à distância com magia para cada raio. Se acertar, o alvo sofre 2d6 de dano de fogo."
    },
    "Restauração Menor": {
        "nivel": 2,
        "escola": "Abjuração",
        "conjuracao": "1 ação",
        "alcance": "Toque",
        "componentes": "V, S",
        "duracao": "Instantânea",
        "classes": ["Clérigo", "Druida", "Paladino", "Patrulheiro"],
        "descricao": "Você toca uma criatura e pode terminar uma doença ou uma condição que a esteja afetando. A condição pode ser cegueira, surdez, paralisia ou veneno."
    },
    "Silêncio": {
        "nivel": 2,
        "escola": "Ilusão (ritual)",
        "conjuracao": "1 ação",
        "alcance": "36 metros",
        "componentes": "V, S",
        "duracao": "Concentração, até 10 minutos",
        "classes": ["Bardo", "Clérigo"],
        "descricao": "Você cria uma esfera de silêncio absoluto com 6 metros de raio, centrada num ponto à sua escolha dentro do alcance. Pela duração, nenhum som pode ser criado ou passar pela área. Criaturas dentro da área são imunes a dano trovejante e não podem ser alvo de magias que exijam componentes verbais."
    },
    "Sugestão": {
        "nivel": 2,
        "escola": "Encantamento",
        "conjuracao": "1 ação",
        "alcance": "9 metros",
        "componentes": "V, M (uma língua de cobra e um pedaço de favo de mel)",
        "duracao": "Concentração, até 8 horas",
        "classes": ["Bardo", "Bruxo", "Clérigo", "Feiticeiro", "Mago"],
        "descricao": "Você sugere um curso de atividade (limitado a uma ou duas frases) a uma criatura que você possa ver e que possa ouvi-lo e entendê-lo. A criatura deve fazer um teste de resistência de Sabedoria. Se falhar, ela seguirá a sugestão da melhor forma possível. A sugestão não pode ser obviamente perigosa ou autodestrutiva."
    },
    "Visão no Escuro": {
        "nivel": 2,
        "escola": "Transmutação",
        "conjuracao": "1 ação",
        "alcance": "Toque",
        "componentes": "V, S, M (uma pitada de cenoura seca ou um olho de ágata)",
        "duracao": "8 horas",
        "classes": ["Bardo", "Bruxo", "Clérigo", "Druida", "Feiticeiro", "Mago", "Patrulheiro"],
        "descricao": "Você toca uma criatura voluntária e concede a ela a capacidade de enxergar na escuridão. Pela duração, a criatura tem visão no escuro com alcance de 18 metros."
    }
}

# ========== DESCRIÇÕES DAS CARACTERÍSTICAS ==========
# Adicione este dicionário ao final do spells_data.py
DESCRICOES_CARACTERISTICAS = {
    # ---------- Raciais ----------
    "Visão no Escuro": "Você enxerga na penumbra a até 18 metros como se fosse luz plena, e em escuridão total como se fosse penumbra. Não consegue discernir cores, apenas tons de cinza.",
    "Sentidos Aguçados": "Você tem proficiência na perícia Percepção.",
    "Ancestral Feérico": "Você tem vantagem em testes de resistência contra ser enfeitiçado e não pode ser colocado para dormir por magia.",
    "Transe": "Elfos não dormem. Em vez disso, meditam profundamente por 4 horas, recebendo os mesmos benefícios de um sono de 8 horas. Durante o transe, você permanece semiconsciente.",
    "Pés Ligeiros": "Seu deslocamento base é de 10,5 metros. Você pode se esconder mesmo quando estiver obscurecido apenas por folhagem, chuva forte, neve caindo, névoa ou outros fenômenos naturais.",
    "Versatilidade: +1 em todos os atributos": "Seus valores de atributo aumentam em +1 cada um.",
    "Resiliência Anã": "Você tem vantagem em testes de resistência contra venenos e resistência a dano de veneno.",
    "Treinamento Anão": "Você tem proficiência em machados de batalha, machadinhas, martelos leves e martelos de guerra.",
    "Treinamento com Armaduras": "Você tem proficiência com armaduras leves e médias.",
    "Tenacidade Anã": "Seu máximo de pontos de vida aumenta em 1 ponto por nível de personagem.",
    "Sortudo": "Quando você obtém um 1 no dado de uma jogada de ataque, teste de habilidade ou teste de resistência, pode rolar o dado novamente e usar o novo resultado.",
    "Corajoso": "Você tem vantagem em testes de resistência contra ser amedrontado.",
    "Agilidade Halfling": "Você pode se mover através do espaço de qualquer criatura que seja de tamanho maior que o seu.",
    "Furtividade Natural": "Você pode tentar se esconder mesmo quando estiver atrás de uma criatura de tamanho maior que o seu.",
    "Resiliência dos Robustos": "Você tem vantagem em testes de resistência contra venenos e resistência a dano de veneno.",
    "Ameaçador": "Você tem proficiência na perícia Intimidação.",
    "Resistência Implacável": "Quando você é reduzido a 0 pontos de vida mas não morto de imediato, pode voltar a 1 ponto de vida. Este recurso não pode ser usado novamente até terminar um descanso longo.",
    "Ataques Selvagens": "Quando você atinge um ataque crítico com uma arma corpo a corpo, pode rolar um dos dados de dano da arma uma vez adicional e adicionar ao dano extra do crítico.",
    "Arma de Sopro": "Você pode usar sua ação para exalar energia destrutiva. A raça determina o tamanho, forma e tipo de dano (ex: cone de fogo). Criaturas na área devem fazer um teste de resistência; se falharem, sofrem 2d6 de dano do tipo correspondente, ou metade com sucesso. O dano aumenta para 3d6 no 6º nível, 4d6 no 11º e 5d6 no 16º. Você deve terminar um descanso curto ou longo para usar novamente.",
    "Resistência a Dano": "Você tem resistência ao tipo de dano associado à sua ancestralidade dracônica (ex: fogo, frio, etc.).",
    "Astúcia Gnômica": "Você tem vantagem em todos os testes de resistência de Inteligência, Sabedoria e Carisma contra magia.",
    "Falar com Bestas Pequenas": "Você pode se comunicar de maneira simples com bestas de tamanho Pequeno ou menor.",
    "Engenhosidade de Artífice": "Você tem proficiência em ferramentas de artesão (ferramentas de joalheiro, ferreiro, etc.) e pode criar pequenos dispositivos mecânicos.",
    "Resistência Infernal": "Você tem resistência a dano de fogo.",
    "Magia Infernal": "Você conhece o truque Taumaturgia. No 3º nível, pode conjurar Repreensão Infernal como magia de 2º nível uma vez por descanso longo. No 5º nível, pode conjurar Escuridão uma vez por descanso longo. Carisma é seu atributo de conjuração para essas magias.",
    "Magia": "Você pode conjurar magias druídicas. (Habilidade de conjuração do Druida.)",

    # ---------- Classes - Bárbaro ----------
    "Fúria": "Durante seu turno, você pode entrar em fúria como ação bônus. Enquanto está em fúria, você recebe vantagem em testes de Força e testes de resistência de Força; +2 de bônus nas jogadas de dano de ataques corpo a corpo usando Força; resistência a dano de concussão, cortante e perfurante. A fúria dura 1 minuto. Termina se você ficar inconsciente ou se terminar seu turno sem ter atacado uma criatura hostil ou sofrido dano desde seu último turno. Você pode usar Fúria 2 vezes, recuperando os usos ao terminar um descanso longo.",
    "Defesa sem Armadura": "Enquanto você não estiver usando armadura, sua Classe de Armadura é igual a 10 + seu modificador de Destreza + seu modificador de Constituição. Você pode usar um escudo e ainda receber este benefício.",
    "Ataque Descuidado": "A partir do 2º nível, você pode decidir atacar descuidadamente. Quando faz seu primeiro ataque no seu turno, você pode decidir atacar descuidadamente. Isso lhe concede vantagem em jogadas de ataque corpo a corpo usando Força durante este turno, mas jogadas de ataque contra você têm vantagem até seu próximo turno.",
    "Sentido de Perigo": "A partir do 2º nível, você tem sentidos aguçados para pressentir o perigo. Você tem vantagem em testes de resistência de Destreza contra efeitos que você possa ver, como armadilhas e magias. Para receber este benefício, você não pode estar cego, surdo ou incapacitado.",
    "Caminho Primitivo": "No 3º nível, você escolhe um caminho primitivo que define a natureza de sua fúria: Caminho do Berserker ou Caminho do Guerreiro Totêmico (entre outros). Esta escolha lhe concede características no 3º, 6º, 10º e 14º níveis.",
    "Caminho do Berserker": "Você segue um caminho de fúria descontrolada, entrando em um frenesi que amplifica seus ataques. (Detalhes completos no Livro do Jogador.)",
    "Caminho do Guerreiro Totêmico": "Adota espíritos animais como totens, recebendo bônus variados de acordo com o animal escolhido. (Detalhes completos no Livro do Jogador.)",
    # ---------- Bardo ----------
    "Inspiração de Bardo": "Você pode usar uma ação bônus para inspirar uma criatura que não seja você a até 18 metros. A criatura ganha um dado de Inspiração de Bardo (d6). Uma vez, nos próximos 10 minutos, a criatura pode rolar esse dado e adicionar o resultado a uma jogada de ataque, teste de habilidade ou teste de resistência. Você tem um número de usos igual ao seu modificador de Carisma (mínimo 1). Recupera após um descanso longo.",
    "Versatilidade": "No 2º nível, você pode adicionar metade do seu bônus de proficiência (arredondado para baixo) em qualquer teste de habilidade que não inclua seu bônus de proficiência.",
    "Colégio de Bardo": "No 3º nível, você escolhe um Colégio de Bardo: do Conhecimento ou da Bravura. Esta escolha lhe concede características adicionais.",
    "Colégio do Conhecimento": "Busca o conhecimento universal, adquirindo perícias extras e podendo usar suas palavras para atordoar. (Detalhes completos no Livro do Jogador.)",
    "Colégio da Bravura": "Valoriza a bravura em combate, inspirando aliados e tornando-se mais resistente. (Detalhes completos no Livro do Jogador.)",
    # ---------- Bruxo ----------
    "Patrono Sobrenatural": "No 1º nível, você escolhe um patrono: O Arquifada, O Corruptor ou O Grande Antigo. Cada um concede características especiais.",
    "Magia de Pacto": "Você pode conjurar magias arcanas fornecidas pelo seu patrono. Sua capacidade de magia segue as regras de Pacto (espaços de magia que recupera em descanso curto).",
    "Invocações Sobrenaturais": "No 2º nível, você adquire duas invocações sobrenaturais à sua escolha, como Visão do Diabo, Explosão Repelente, etc.",
    "Dádiva do Pacto": "No 3º nível, seu patrono concede uma dádiva especial: um familiar aprimorado, uma arma mágica ou um grimório extra.",
    "O Arquifada": "Pacto com uma entidade feérica, concedendo ilusões e controle mental. (Detalhes completos no Livro do Jogador.)",
    "O Corruptor": "Pacto com um ser corruptor, espalhando doença e maldições. (Detalhes completos no Livro do Jogador.)",
    "O Grande Antigo": "Pacto com uma entidade alienígena, recebendo poderes psíquicos e perturbadores. (Detalhes completos no Livro do Jogador.)",
    # ---------- Clérigo ----------
    "Domínio Divino": "No 1º nível, você escolhe um domínio relacionado à sua divindade: Vida, Guerra, Luz, entre outros. Cada um concede magias e poderes.",
    "Canalizar Divindade": "Você pode usar seu poder divino para canalizar a energia de seu domínio. Você tem um número de usos igual ao mostrado na tabela do Clérigo (1 no 2º nível). Recupera após um descanso curto ou longo.",
    "Domínio da Vida": "Foco em cura e preservação da vida, com magias que restauram e protegem. (Detalhes completos no Livro do Jogador.)",
    "Domínio da Guerra": "Deidade da guerra concede poder marcial e magias ofensivas. (Detalhes completos no Livro do Jogador.)",
    "Domínio da Luz": "Manipula luz divina para queimar inimigos e iluminar as trevas. (Detalhes completos no Livro do Jogador.)",
    # ---------- Druida ----------
    "Magia": "Você pode conjurar magias druídicas. A partir do 2º nível, você ganha a capacidade de recuperar espaços de magia com um descanso curto (Recuperação Natural?).",
    "Forma Selvagem": "A partir do 2º nível, você pode usar sua ação para assumir a forma de uma besta que você já tenha visto. Você pode usar esta característica duas vezes, recuperando após um descanso curto ou longo. As formas disponíveis são limitadas pelo seu nível (CR 1/4 inicialmente).",
    "Círculo Druídico": "No 2º nível, você escolhe um círculo: da Terra ou da Lua. Esta escolha concede características adicionais.",
    "Círculo da Terra": "Conecta-se com a terra, recebendo magias adicionais e recuperando espaços de magia. (Detalhes completos no Livro do Jogador.)",
    "Círculo da Lua": "Especializa-se na forma selvagem, transformando-se em bestas mais poderosas. (Detalhes completos no Livro do Jogador.)",
    # ---------- Feiticeiro ----------
    "Origem Feiticeira": "No 1º nível, você escolhe uma origem para sua magia inata: Linhagem Dracônica ou Magia Selvagem. Esta escolha concede características adicionais.",
    "Pontos de Feitiçaria": "Você tem uma reserva de pontos de feitiçaria igual ao seu nível de feiticeiro (2 pontos no 2º nível). Você pode gastar pontos para criar espaços de magia ou usar Metamagia.",
    "Fonte de Magia": "No 2º nível, você pode transformar pontos de feitiçaria em espaços de magia adicionais e vice‑versa.",
    "Metamagia": "No 3º nível, você ganha a habilidade de distorcer suas magias com duas opções de Metamagia (como Magia Acelerada, Magia Cuidadosa, etc.).",
    "Linhagem Dracônica": "Sangue de dragão concede resistências, asas e poder elemental. (Detalhes completos no Livro do Jogador.)",
    "Magia Selvagem": "Magia caótica que pode desencadear efeitos imprevisíveis a cada conjuração. (Detalhes completos no Livro do Jogador.)",
    # ---------- Guerreiro ----------
    "Estilo de Luta": "Você escolhe um estilo de luta: Arquearia, Defesa, Duelo, Combate com Armas Grandes, Combate com Duas Armas, Proteção. Cada um concede bônus específicos.",
    "Segundo Fôlego": "Você tem um poço limitado de vigor que pode usar para se recuperar. Usando uma ação bônus, você pode recuperar pontos de vida iguais a 1d10 + seu nível de guerreiro. Deve terminar um descanso curto ou longo para usar novamente.",
    "Surto de Ação": "A partir do 2º nível, você pode usar uma ação adicional no seu turno. Este recurso pode ser usado uma vez e recupera após um descanso curto ou longo.",
    "Arquétipo Marcial": "No 3º nível, você escolhe um arquétipo: Campeão, Mestre de Batalha ou Cavaleiro Arcano. Esta escolha lhe concede características adicionais.",
    "Campeão": "Foco em ataques críticos aprimorados e resistência física. (Detalhes completos no Livro do Jogador.)",
    "Mestre de Batalha": "Usa manobras de combate para controlar o campo de batalha. (Detalhes completos no Livro do Jogador.)",
    "Cavaleiro Arcano": "Combina combate marcial com magia, protegendo aliados com escudos arcanos. (Detalhes completos no Livro do Jogador.)",
    # ---------- Ladino ----------
    "Especialização": "No 1º nível, você escolhe duas perícias nas quais você é proficiente (ou uma perícia e ferramentas de ladrão) e duplica seu bônus de proficiência para quaisquer testes de habilidade que usar essas perícias.",
    "Ataque Furtivo (1d6)": "Uma vez por turno, você pode causar 1d6 de dano adicional a uma criatura que você atinge com um ataque que tenha vantagem, ou se outro inimigo da criatura estiver a 1,5 metro dela e você não tiver desvantagem. O dano extra aumenta conforme seu nível de ladino.",
    "Gíria de Ladrão": "Você aprendeu a linguagem secreta dos ladrões, permitindo ocultar mensagens em conversas aparentemente normais.",
    "Ação Ardilosa": "A partir do 2º nível, você pode usar uma ação bônus para Disparada, Desengajar ou Esconder-se.",
    "Arquétipo de Ladino": "No 3º nível, você escolhe um arquétipo: Ladrão, Assassino ou Trapaceiro Arcano. Esta escolha lhe concede características adicionais.",
    "Ladrão": "Especialista em roubo e agilidade, com escalada rápida e ataques furtivos. (Detalhes completos no Livro do Jogador.)",
    "Assassino": "Infiltração e eliminação silenciosa, com venenos e golpes letais. (Detalhes completos no Livro do Jogador.)",
    "Trapaceiro Arcano": "Mistura ladinagem com magia arcana, usando truques e ilusões. (Detalhes completos no Livro do Jogador.)",
    # ---------- Mago ----------
    "Recuperação Arcana": "Uma vez por dia, quando termina um descanso curto, você pode recuperar espaços de magia combinados cuja soma de níveis seja igual ou menor que metade do seu nível de mago (arredondado para cima). Por exemplo, um mago de 3º nível pode recuperar até 2 níveis de espaços de magia (seja um espaço de 2º nível ou dois de 1º nível).",
    "Tradição Arcana": "No 2º nível, você escolhe uma tradição arcana: Escola de Evocação, Escola de Necromancia, Escola de Adivinhação, etc. Esta escolha concede características adicionais.",
    "Tradição Arcana (aprimoramento)": "No 3º nível, sua tradição arcana concede benefícios mais poderosos.",
    "Escola de Evocação": "Especialista em magias de dano elemental, como fogo e raio. (Detalhes completos no Livro do Jogador.)",
    "Escola de Necromancia": "Controla a morte e os mortos-vivos, drenando vida e criando servos. (Detalhes completos no Livro do Jogador.)",
    "Escola de Adivinhação": "Enxerga o futuro, ganhando dados de premonição e visões. (Detalhes completos no Livro do Jogador.)",
    # ---------- Monge ----------
    "Artes Marciais": "Você pode usar Destreza em vez de Força para jogadas de ataque e dano com armas de monge e ataques desarmados. Seu dado de dano de artes marciais começa em d4 e aumenta com o nível.",
    "Ki": "A partir do 2º nível, você tem uma reserva de energia mística (ki) igual ao seu nível de monge. Você pode gastar ki para realizar ataques extras (Rajada de Golpes), esquivar (Defesa Paciente), disparar (Passo do Vento) etc. Recupera após descanso curto ou longo.",
    "Movimento sem Armadura": "A partir do 2º nível, seu deslocamento aumenta em 3 metros enquanto você não estiver usando armadura ou escudo. Aumenta em níveis posteriores.",
    "Tradição Monástica": "No 3º nível, você escolhe uma tradição: Caminho da Mão Aberta, Caminho das Sombras ou Caminho dos Quatro Elementos.",
    "Caminho da Mão Aberta": "Artes marciais puras, com golpes que derrubam e atordoam. (Detalhes completos no Livro do Jogador.)",
    "Caminho das Sombras": "Discípulo das sombras, teleportando-se e ficando invisível. (Detalhes completos no Livro do Jogador.)",
    "Caminho dos Quatro Elementos": "Manipula os elementos, conjurando rajadas de ar e fogo. (Detalhes completos no Livro do Jogador.)",
    # ---------- Paladino ----------
    "Sentido Divino": "Você pode usar uma ação para abrir seus sentidos para detectar o mal. Até o final do seu próximo turno, você sabe a localização de qualquer celeste, corruptor ou morto-vivo a até 18 metros que não esteja atrás de cobertura total. Você também detecta a presença de qualquer lugar ou objeto que tenha sido consagrado ou profanado. Pode usar um número de vezes igual a 1 + seu modificador de Carisma. Recupera após um descanso longo.",
    "Imposição de Mãos": "Você tem um reservatório de cura que pode tocar para curar ferimentos. A reserva tem um total de pontos de vida igual a 5 × seu nível de paladino. Você pode gastar 5 pontos para curar uma doença ou veneno. Recupera após um descanso longo.",
    "Estilo de Luta": "No 2º nível, você adota um estilo de luta: Defesa, Duelo, Combate com Armas Grandes, Proteção.",
    "Magia Divina": "A partir do 2º nível, você pode conjurar magias divinas do paladino.",
    "Destruição Divina": "Quando você atinge uma criatura com um ataque corpo a corpo, você pode gastar um espaço de magia para causar dano radiante extra (2d8 para espaço de 1º nível, +1d8 por nível adicional, até 5d8). Se o alvo for um corruptor ou morto-vivo, o dano extra aumenta em 1d8.",
    "Juramento Sagrado": "No 3º nível, você faz um juramento: Devoção, Vingança ou dos Anciãos. Cada um concede características.",
    "Juramento de Devoção": "Jura lealdade à justiça, protegendo os fracos e banindo o mal. (Detalhes completos no Livro do Jogador.)",
    "Juramento de Vingança": "Busca punir os malfeitores a qualquer custo, com poderes de caçador. (Detalhes completos no Livro do Jogador.)",
    "Juramento dos Anciãos": "Protege a luz e a vida, usando magia de proteção e cura. (Detalhes completos no Livro do Jogador.)",
    # ---------- Patrulheiro ----------
    "Inimigo Favorito": "Você escolhe um tipo de criatura como inimigo favorito (ex: bestas, orcs). Você tem vantagem em testes de Sabedoria (Sobrevivência) para rastrear seu inimigo favorito e em testes de Inteligência para recordar informações sobre ele.",
    "Explorador Natural": "Você escolhe um tipo de terreno natural (ex: floresta). Quando em seu terreno favorito, você recebe vários benefícios, como: viagem em ritmo acelerado sem penalidade, não se perder, permanecer alerta enquanto realiza outras atividades, etc.",
    "Arquétipo de Patrulheiro": "No 3º nível, você escolhe um arquétipo: Caçador ou Mestre das Feras. Esta escolha lhe concede características adicionais.",
    "Caçador": "Especialista em eliminar ameaças específicas, com ataques múltiplos e armadilhas. (Detalhes completos no Livro do Jogador.)",
    "Mestre das Feras": "Forma um vínculo com uma criatura animal, que luta ao seu lado. (Detalhes completos no Livro do Jogador.)",
}