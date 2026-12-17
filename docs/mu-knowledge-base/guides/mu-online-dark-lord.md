---
title: "Dark Lord em MU Online – Skills, Status, Command e Guia"
url: "https://muonline.net/pt/guides/mu-online-dark-lord/"
category: "guides"
updated: "Última atualização: 7 de setembro de 2026"
---

Nesta página: Builds rápidas · História · Status e Linha de Classe · O Status Command · Todas as Skills · Skills de Pergaminhos · Buffs de Party · Master Tree · Horse e Raven · Escada de Cetros · Sets Iniciais · Escada de Sets · Sets Ancient · Capas · Asas · Como Jogar · Perguntas Frequentes · 4ª Skill Tree

# Dark Lord em MU Online – Skills, Status, Command e Guia

O Dark Lord é a única classe em MU Online com um quinto status. Enquanto todos os outros distribuem pontos entre Strength, Agility, Stamina e Energy, ele também tem Command — e Command não é um bônus, é um bloqueio. Sua skill mais forte precisa de 620 Command antes mesmo de poder ser usada. Ele também é a única classe que monta a cavalo, comanda um corvo e dá buff em uma party inteira.

## Builds e status de Dark Lord – resumo rápido

| Build | Prioridade de status | Melhor para |
| --- | --- | --- |
| Command primeiro | Command → Strength → Stamina | Jogo solo e geral |
| Comandante de party | Command → Stamina → Strength | Parties fixas, eventos |
| Raven e cavalo | Command → Strength | Jogadores que querem que os pets importem |

Status-chave: 400 Command – Crown Force, Summon · 500 Command – Divine Force, Divine Aura · 620 Command – Spirit Blast

Também chamado de: DL · LE (Lord Emperor)  |  Mais detalhes: como jogar cada build · pontos de status e fórmulas    O visual de 4ª classe do Dark Lord — renderizado a partir do cliente do jogo da Temporada 21.

## Como o Dark Lord Aparece em Cada Evolução

O modelo base do personagem em cada mudança de classe, renderizado a partir dos próprios arquivos de player do game client — sem nenhuma armadura equipada, para você ver exatamente o que a evolução em si muda.  Dark Lord
Base Lord Emperor
3ª classe Empire Lord
4ª classe

### O Force Emperor no jogo

Os renders acima são os modelos sem equipamento. Este é um Force Emperor de 5ª classe completo — a última evolução do Dark Lord — na tela de seleção de personagem com armadura de endgame, cetro e escudo.   Um Force Emperor nível 1573 na tela de seleção de personagem. Captura de um servidor Season 21.

## História

O Dark Lord é o comandante que MU nunca teve. Enquanto o Blade Knight luta e o Soul Master conjura, o Dark Lord *comanda* — ele chega a cavalo, com um corvo no ombro e um cetro em vez de uma espada, e sua verdadeira arma é a party atrás dele.

Mecanicamente a ficção é exata. Suas habilidades características não são aprendidas com treinadores; elas chegam em pergaminhos, da mesma forma que um comandante recebe ordens por escrito. Seus buffs afetam todos ao redor dele. E o status que governa tudo isso — Command — não existe em nenhuma outra ficha de personagem do jogo.

## Status & Linha de Classes

Assim como o Magic Gladiator, o Dark Lord é uma classe de desbloqueio de conta e ganha 7 pontos de status por nível em vez de 5. Diferente do Magic Gladiator, ele *usa* capacete — seus sets têm as cinco peças completas.

| Propriedade | Dark Lord |
| --- | --- |
| Pontos por nível | 7 (a maioria das classes de 1ª geração: 5) |
| Status único | Command — nenhuma outra classe tem |
| Requisito de desbloqueio | Classe de desbloqueio de conta — oficialmente exige um personagem de nível 250 na conta. A maioria dos servidores privados reduz ou remove isso, então verifique seu servidor. |
| Slot de capacete | Sim — 27 capacetes disponíveis, 23 deles exclusivos do Dark Lord |
| Tipos de arma | Cetros (25 exclusivos), swords, axes, escudos — nunca bows ou staffs |
| Slot das costas | Capas, não asas |
| Pets | Dark Horse e Dark Raven — ambos exclusivos |
| Mudança de classe | Pula a quest de 2ª classe, vai direto para a 3ª classe |

Os arquivos do servidor rastreiam quatro tiers de evolução, e o `Common.ini` define o nível necessário para cada quest de classe — 400 para a 3ª, 800 para a 4ª, 1.200 para a 5ª:

| Tier | Equipamento desbloqueado em |
| --- | --- |
| 1ª — Dark Lord | Tudo até o nível 380 |
| 3ª — Lord Emperor | Nível 400 – 800: Cape of Emperor, sets Bloodangel até Holyangel Lord |
| 4ª | Nível 800 – 1.500: Control Wings, sets Awakening Soul até Lightning Lord |
| 5ª | Nível 1.200+: Cloak of Yeongdo, sets Temple Guard e Imperial Lord |

## O Status Command – O Que Ele Realmente Bloqueia

Command tem três funções: alimenta o Dark Raven, escala os buffs de party dele e funciona como um requisito rígido para suas melhores skills. Essa terceira função é a que mais pega os jogadores desprevenidos. Estes são os valores reais de `ReqCommand` do `SkillList.xml`:

| Skill | Command necessário | Nível | O que faz |
| --- | --- | --- | --- |
| Spirit Blast | 620 | 160 | Sua skill de maior dano (350). Também precisa de 800 Strength — um bloqueio duplo. |
| Divine Force | 500 | 10 | Buff de party. Disponível no nível 10 — mas não com 10 de Command. |
| Divine Aura | 500 | 10 | O outro buff de party, mesmo bloqueio. |
| Crown Force | 400 | 10 | Buff próprio de 60 segundos com cooldown de 3 segundos. |
| Summon | 400 | 98 | Puxa um membro da party até você. |
| Electric Spike | 340 | 92 | 250 de dano a 10 de alcance — o maior alcance que ele tem. |
| Dignity | 300 | 82 | Buff defensivo com cooldown de 10 segundos. |
| Battle Glory | 200 | 66 | Buff de ataque para a party. |
| Fire Scream | 70 | 102 | 180 de dano. O único barato. |

Este é o erro que arruína Dark Lords. Divine Force e Divine Aura aparecem na sua lista de skills no nível 10, o que faz parecer que são habilidades iniciais. Elas precisam de 500 Command. Um jogador que distribui pontos em Strength cedo pode chegar ao nível 200 e ainda não conseguir usar os buffs que são o motivo inteiro de levar um Dark Lord para a party. A master tree devolve Command. Dois nodes existem só no Dark Lord: Adds Command Stat (20 pontos) e Command Attack Increase (10 pontos). O primeiro ajuda a superar o bloqueio de 620 para Spirit Blast; o segundo transforma Command em dano. Nenhuma outra árvore de classe tem qualquer um dos dois.

## Todas as Skills do Dark Lord – Nível, Custo, Alcance e Função

Extraído diretamente da tabela de skills do servidor (arquivos da Season 21), em ordem de desbloqueio: cada skill que a linha do Dark Lord pode aprender desde a criação até a 5ª classe, e para que serve. Lv é o nível do personagem, Req o bloqueio de status, AG o custo de ability gauge, Range em quadrados, CD o cooldown (duração do buff entre colchetes). Utilidades compartilhadas (Stun, Swell Mana, Invisibility, as magias do Crywolf) e skills da master tree não são repetidas aqui.

| Skill | Classe | Lv | Req | Dmg | Mana | AG | Alcance | CD | Aprendida com | O que significa na prática |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Cyclone | Dark Lord | — | — | — | 9 | — | 2 | — | Skill de arma | Buff / utilidade, alcance 2. |
| Defense | Dark Lord | — | — | — | 30 | — | próprio | — | Scroll of Defense | Buff pessoal. |
| Earth-Shake | Dark Lord | — | — | 150 | 0 | 50 | 10 | 10 s | Início | Longo alcance (10) — 150 de dano base por 0 de mana. |
| Falling Slash | Dark Lord | — | — | — | 9 | — | 3 | — | Skill de arma | Buff / utilidade, alcance 3. |
| Fire Blast | Dark Lord | — | — | 150 | 30 | 10 | 6 | — | Início | 150 de dano base por 30 de mana. |
| Force Wave | Dark Lord | — | — | 70 | 10 | — | 4 | — | Skill de arma | 70 de dano base por 10 de mana. |
| Lunge | Dark Lord | — | — | — | 9 | — | 2 | — | Skill de arma | Buff / utilidade, alcance 2. |
| Uppercut | Dark Lord | — | — | — | 8 | — | 2 | — | Skill de arma | Buff / utilidade, alcance 2. |
| Force | Dark Lord | — | ENE 15 | 10 | 10 | — | 4 | — | Orb de skill / scroll / quest | 10 de dano base por 10 de mana. |
| Crown Force | Dark Lord | 10 | ENE 300, CMD 400 | — | 80 | 20 | próprio | 3 s (1 min) | Scroll of Crown Force | Buff pessoal. |
| Blessing of Experience | Dark Lord | 50 | — | — | 5 | — | 8 | — | Orb de skill / scroll / quest | Buff de experiência para a party. |
| Battle Glory | Dark Lord | 66 | STR 200, CMD 200 | — | 40 | 30 | próprio | — | Scroll of Battle Glory | 200 Command. Geralmente seu primeiro buff de party utilizável. |
| Fire Burst | Dark Lord | 74 | ENE 79 | 150 | 8 | — | 6 | — | Scroll of FireBurst | Vem de um pergaminho. 150 de dano, 8 de mana. |
| Dignity | Dark Lord | 82 | ENE 102, CMD 300 | — | 50 | 50 | próprio | 10 s | Orb de skill / scroll / quest | 300 Command. |
| Electric Spike | Dark Lord | 92 | ENE 126, CMD 340 | 250 | 10 | 12 | 10 | 0.5 s | Orb de skill / scroll / quest | 340 Command. Alcance 10. |
| Summon | Dark Lord | 98 | ENE 153, CMD 400 | — | 70 | 30 | próprio | 30 s | Scroll of Summon | 400 Command. Puxa membros da party. |
| Chaotic Diseier | Dark Lord | 100 | ENE 84 | 220 | 12 | 4 | 6 | — | Scroll of Chaotic Diseier | 220 de dano, sem bloqueio de Command. O rei da eficiência. |
| Fire Scream | Dark Lord | 102 | ENE 150, CMD 70 | 180 | 10 | 3 | 6 | — | Scroll of Fire Scream | Apenas 70 Command — o bloqueio mais barato que ele tem. |
| Plasma Storm | Dark Lord | 110 | — | 60 | 50 | 20 | 6 | 1.5 s | Orb de skill / scroll / quest | Farm em área. |
| Archangel's will | Dark Lord | — | — | — | 100 | 150 | próprio | 90 s (30 min) | Skill de item | Buff próprio de 30 minutos com recast de 90 segundos — use antes de sair da cidade. |
| Divine Aura | Lord Emperor | 10 | CMD 500 | — | 100 | — | próprio | 1200 s (3 s) | Skill de 3ª classe | Buff pessoal. |
| Divine Force | Lord Emperor | 10 | CMD 500 | — | 100 | — | próprio | 1200 s (3 s) | Skill de 3ª classe | Buff pessoal. |
| Wind Soul | Lord Emperor | 160 | STR 717 | 130 | 35 | 17 | 6 | — | Scroll of Wind Soul | 130 de dano base por 35 de mana. |
| Spirit Blast | Lord Emperor | 160 | STR 800, CMD 620 | 350 | 35 | 16 | 6 | — | Scroll of Spirit Blast | 350 de dano base por 35 de mana. |
| Wind Soul of Saturation | 5ª classe | 160 | STR 717 | 130 | 38 | 19 | 6 | — | Mudança para 5ª classe | Upgrade de 5ª classe do Wind Soul. |
| Spirit Blast of Anger | 5ª classe | 160 | STR 800, CMD 620 | 350 | 35 | 16 | 6 | — | Mudança para 5ª classe | 350 de dano base por 35 de mana. |

Uma rotação que funciona.Earth-Shake é a abertura — 150 de dano a 10 de alcance por zero mana, mas com bloqueio de 10 segundos, então nunca fique spammando. Preencha com Chaotic Diseier: 220 de dano por 12 de mana e 4 de AG faz dela, de longe, a skill mais eficiente dele, e ela não tem nenhum requisito de Command. Electric Spike é o puxão à distância no alcance 10. Assim que você atingir 620 Command, Spirit Blast substitui Chaotic Diseier como skill de dano.

## Skills de Pergaminhos – Uma Mecânica Só Dele

O Dark Lord não aprende suas habilidades características com um treinador. Elas caem como pergaminhos que você consome, e são marcadas nos arquivos de itens como exclusivas do Dark Lord. Nenhuma outra classe em MU Online adquire skills dessa forma.

| Pergaminho | Ensina | Item level necessário |
| --- | --- | --- |
| Scroll of Fire Burst | Fire Burst | – |
| Scroll of Summon | Summon | – |
| Scroll of Lord Dignity | Dignity | – |
| Scroll of Electric Spark | Electric Spike | – |
| Scroll of Fire Scream | Fire Scream | – |
| Scroll of Chaotic Diseier | Chaotic Diseier | 220 |
| Scroll of Wind Soul | Wind Soul | 400 (3ª classe) |

Compre os pergaminhos e depois cumpra o requisito de Command. Ter o pergaminho e conseguir *usar* a skill são coisas diferentes. O Scroll of Electric Spark ensina uma skill que ainda exige 340 Command; o Scroll of Chaotic Diseier é a exceção, com 0 de Command, por isso Chaotic Diseier é o carro-chefe do Dark Lord durante boa parte do mid game.

## Buffs de Party – Por Que as Parties Querem Um

O Dark Lord é a única classe cujos buffs são o motivo de convidá-lo. Os dois grandes rodam em um cooldown de 20 minutos com duração de 50 minutos — então ficam sempre ativos depois de conjurados, mas um wipe sai caro.

| Buff | Nível | Comando | Mana | Cooldown | Duração |
| --- | --- | --- | --- | --- | --- |
| Divine Force | 10 | 500 | 100 | 1.200.000 ms (20 min) | 3.000 s (50 min) |
| Divine Aura | 10 | 500 | 100 | 1.200.000 ms (20 min) | 3.000 s (50 min) |
| Battle Glory | 66 | 200 | 40 | – | – |
| Crown Force | 10 | 400 | 80 | 3.000 ms | 60.000 ms (60 s) |
| Dignity | 82 | 300 | 50 | 10.000 ms | – |
| Summon | 98 | 400 | 70 | 30.000 ms | – |

Ambos os buffs Divine também ganham um Strengthener de 20 pontos na master tree, e Battle Glory Strengthener e Lord Dignity Strengthener têm limite de 10.

## Master Skill Tree do Dark Lord

A árvore de habilidades mestre no jogo – Determination, Justice e Conquer – ao lado da janela do personagem. Command é o quinto atributo que só o Dark Lord tem. Captura de um servidor Season 21.

67 nodes. A maioria tem limite de 20; alguns poucos têm limite de 10. Vários não existem em nenhum outro lugar do jogo:

### Exclusivos do Dark Lord

| Nó | Máx | Por que importa |
| --- | --- | --- |
| Adds Command Stat | 20 | A única forma de comprar Command com pontos de master. Ajuda a superar o bloqueio de 620. |
| Command Attack Increase | 10 | Transforma Command em dano. Único nessa árvore. |
| Horse Strengthener | 20 | Dá buff no próprio Dark Horse. |
| Emperor Cape Attack PowUp | 20 | A capa como item ofensivo, não só defesa. |
| Emperor Cape Defense PowUp | 20 | A metade defensiva. |
| Spirit Blast Strengthener | 20 | A skill de maior impacto dele. |
| Spirit Critical DMG Probability Increase | 20 | Chance de crítico do Raven. |
| Spirit Excellent DMG Probability Increase | 20 | Chance de excellent do Raven. |
| Spirit Noble | 20 | Escala o Raven. |
| Scepter Strengthener / Mastery | 20 / 20 | A linha de arma dele. |
| Shield Strengthener / Mastery | 20 / 20 | Ele é uma classe de escudo por padrão. |

### Reforçadores de skills

Fire Burst, Fire Scream (mais uma Mastery de 20 pontos), Chaotic Diseier, Electric Spark, Earth-Shake, Divine Force, Divine Aura, Crown Force (10), Lord Dignity (10) e Battle Glory (10).

### Sobrevivência e ofensiva

O bloco compartilhado de sempre: três estágios de Durability Reduction, Defense Increase, Defense Success Rate, Steel Armor, Shield Block, Protection Shield, Vengeance, Maximum Life, Max HP Boost, nodes de SD, Absorb Life, taxas de dano crítico / excellent / duplo, chance de ignorar defesa, Mana Reduction e os quatro nodes de status comuns. Quatro dos 67 nodes dele são sobre os pets e a capa. Horse Strengthener, Spirit Noble e os dois nodes de probabilidade Spirit só compensam se você realmente usa o Dark Horse e o Dark Raven. Se você o joga como um simples lutador de cetro e escudo, está deixando cerca de 80 pontos de master sem fazer nada.

## 4ª Master Skill Tree do Dark Lord (Season 20+)

A janela da 4ª árvore: nós de aprimoramento à esquerda e as opções passivas Skill e Debuff Enhancement à direita. Captura de um servidor Season 21.

A 4ª skill tree da Season 20 substituiu a antiga master tree passiva por ramos específicos de skill. O Dark Lord tem 4 ramos com 4 Enhancement Skills — Chaotic Diseier Strengthener, Wind Soul, Fire Burst Strengthener, Spirit Blast Strengthener — cada um construído em torno de uma *Enhancement Skill* (uma versão melhorada da skill base) com *link nodes* que a modificam, um *debuff proc* (um círculo mágico que surge ao acertar) e passivas que melhoram o debuff. O Grupo 5 traz as skills de finalização compartilhadas Poison Storm, Frozen Slayer, Bloodying Hit. Os pontos vêm dos níveis de master; cada node lista seu limite e o que precisa estar desbloqueado antes. O texto é o tooltip do cliente com o valor por ponto mostrado como N.

### Ramo 1 – Chaotic Diseier Strengthener

| Nó | Tipo | Máx | Requisitos | Efeito |
| --- | --- | --- | --- | --- |
| Chaotic Diseier Enhancement Skill | Enhancement Skill | 20 | Chaotic Diseier Strengthener 10 pts | Aumenta o DMG de Chaotic Diseier em N. |
| DMG Count +1 | Nó de ligação | 15 | 15 pts no ramo | Ataques da skill conectada adicionam 1 de DMG de skill. |
| Increase Additional DMG Rate | Nó de ligação | 20 | — | Ataques da skill conectada aumentam a Additional DMG Rate em N%. |
| Increase Attack Speed | Nó de ligação | 10 | — | Aumenta a velocidade de ataque da skill conectada em N. |
| Aumenta o Alcance | Nó de ligação | 10 | 10 pts no ramo | Aumenta em N tile(s) o alcance de ataque da habilidade conectada. |
| Increase Skill DMG | Nó de ligação | 20 | — | Ataques da skill conectada aumentam o DMG da skill em N. |
| Weapon DMG Increase | Nó de ligação | 20 | — | Aumenta o DMG (Máx/Mín) da arma equipada em N%. |
| Increase chance to create Bleeding Magic Circle | Proc de debuff | 20 | — | Ao atacar com a skill, N% de chance de criar um campo mágico Bleeding. (O campo mágico dura 10 segundos/Cooldown de 20 segundos) Aplica o efeito Bleed (dano adicional) em até 7 alvos. |
| Increase chance to create Chilling Magic Circle | Proc de debuff | 20 | — | Ao atacar com a skill, N% de chance de criar um campo mágico Freezing. (O campo mágico dura 10 segundos/Cooldown de 20 segundos) Aplica o efeito Freeze (lentidão e redução de DEF) em até 7 alvos. |
| Bleeding Damage Enhancement | Passiva | 30 | Increase chance to create Bleeding Magic Circle 10 pts | Aumenta o DMG de sangramento do debuff Bleeding em N. |
| Aumenta a quantidade de alvos do debuff Hemorrhage | Passiva | 20 | Increase chance to create Bleeding Magic Circle 10 pts | Aumenta em N a quantidade de alvos afetados pelo debuff dentro do campo mágico de Bleeding. |
| Aumenta a Taxa de Sucesso do Debuff Hemorrhage | Passiva | 30 | Increase chance to create Bleeding Magic Circle 10 pts | Aumenta em N a chance de sucesso de aplicar o debuff Bleeding. |
| Aumenta o alcance do debuff Hemorrhage | Passiva | 20 | Increase chance to create Bleeding Magic Circle 10 pts | Aumenta em N a área de efeito (AOE) do campo mágico de Bleeding. |
| Aumenta a chance de evoluir para o Hemorrhage Magic Circle | Passiva | 10 | Increase chance to create Bleeding Magic Circle 10 pts | Alvos com Bleeding recebem, a cada segundo, uma chance de sucesso do debuff Severe Bleeding, que aplica os efeitos de Severe Bleeding. O dano de Bleeding é x2 quando o alvo está afetado por Severe Bleeding. |
| Aumento de Dano de Hemorrhage | Passiva | 30 | Aumenta a chance de evoluir para o Hemorrhage Magic Circle 10 pts | Aumenta em N o dano de sangramento (bleeding) do debuff Hemorrhage. |
| Aumenta a quantidade de alvos do debuff Hemorrhage | Passiva | 20 | Aumenta a chance de evoluir para o Hemorrhage Magic Circle 10 pts | Aumenta em N a quantidade de alvos afetados pelo campo mágico de Severe Bleeding. |
| Aumenta a Taxa de Sucesso do Debuff Hemorrhage | Passiva | 30 | Aumenta a chance de evoluir para o Hemorrhage Magic Circle 10 pts | Aumenta em N a chance de sucesso de aplicar o debuff Severe Bleeding. |
| Aumenta a Duração do Bleeding Magic Circle | Passiva | 10 | Aumenta a chance de evoluir para o Hemorrhage Magic Circle 10 pts | Aumenta em N segundo(s) a duração do debuff Bleeding. |
| Chilling Effect Enhancement | Passiva | 30 | Increase chance to create Chilling Magic Circle 10 pts | Aumenta o efeito de redução de DEF do debuff Chilling em N. |
| Increase Freezing debuff target count | Passiva | 20 | Increase chance to create Chilling Magic Circle 10 pts | Aumenta em N o número de alvos afetados pelo debuff dentro do campo mágico Freezing |
| Increase Freezing Debuff Success Rate | Passiva | 30 | Increase chance to create Chilling Magic Circle 10 pts | Aumenta em N a chance de sucesso ao aplicar o debuff Freeze. |
| Increase Freezing debuff range | Passiva | 20 | Increase chance to create Chilling Magic Circle 10 pts | Aumenta a AOE do campo mágico Freezing em N. |
| Increase chance to enhance to Freezing Magic Circle | Passiva | 10 | Increase chance to create Chilling Magic Circle 10 pts | Alvos Frozen recebem uma chance de sucesso do debuff Frostbite a cada segundo, que aplica os efeitos de Frostbite. A velocidade de ataque é reduzida quando afetado por Frostbite. |
| Freezing Damage Increase | Passiva | 30 | Increase chance to enhance to Freezing Magic Circle 10 pts | Aumenta em N% o efeito de redução de velocidade de ataque do debuff Frostbite. |
| Increase Freezing debuff target count | Passiva | 20 | Increase chance to enhance to Freezing Magic Circle 10 pts | Aumenta em N o número de alvos afetados pelo debuff dentro do campo mágico Frostbite. |
| Increase Freezing Debuff Success Rate | Passiva | 30 | Increase chance to enhance to Freezing Magic Circle 10 pts | Aumenta em N a chance de sucesso ao aplicar o debuff Frostbite. |
| Increase Chilling Magic Circle Duration | Passiva | 10 | Increase chance to enhance to Freezing Magic Circle 10 pts | Aumenta a duração do debuff Chilling em N segundo(s). |
| Chance adicional de evoluir para o Hemorrhage Magic Circle | Passiva | 20 | Increase chance to create Bleeding Magic Circle 10 pts | A chance de criar o campo mágico de Bleeding é aumentada em mais N%. |
| Aprimoramento Adicional do Efeito de Hemorrhage | Passiva | 30 | Aumento de Dano de Hemorrhage 10 pts | Aumenta adicionalmente em N o dano de sangramento do debuff Hemorrhage. |
| Aumento da quantidade de alvos do debuff Hemorrhage / Hemorrhage | Passiva | 20 | Aumenta a quantidade de alvos do debuff Hemorrhage 10 pts, Aumenta a quantidade de alvos do debuff Hemorrhage 10 pts | Aumenta em N a quantidade de alvos afetados pelo debuff dentro do campo mágico de Bleeding/Severe Bleeding. |
| Aumenta a Taxa de Sucesso do Debuff Hemorrhage | Passiva | 30 | Aumenta a Taxa de Sucesso do Debuff Hemorrhage 10 pts | Aumenta adicionalmente em N a chance de sucesso de aplicar o debuff Bleeding. |
| Aumenta a Taxa de Sucesso do Debuff Hemorrhage | Passiva | 30 | Aumenta a Taxa de Sucesso do Debuff Hemorrhage 10 pts | Aumenta adicionalmente em N a chance de sucesso de aplicar o debuff Severe Bleeding. |
| Chance adicional de evoluir para o Freezing Magic Circle | Passiva | 20 | Increase chance to create Chilling Magic Circle 10 pts | A chance de criar o campo mágico de Freezing é aumentada em mais N%. |
| Aprimoramento Adicional do Efeito de Freezing | Passiva | 30 | Aumento de Dano de Freezing 10 pts | Aumenta adicionalmente em N% o efeito de redução de velocidade de ataque do debuff Frostbite. |
| Aumento da quantidade de alvos do debuff Freezing / Freezing | Passiva | 20 | Aumenta a quantidade de alvos do debuff Freezing 10 pts, Aumenta a quantidade de alvos do debuff Freezing 10 pts | Aumenta em N a quantidade de alvos afetados pelo debuff dentro do campo mágico de Freezing/Frostbite. |
| Increase Freezing Debuff Success Rate | Passiva | 30 | Aumenta a Taxa de Sucesso do Debuff Freezing 10 pts | Aumenta adicionalmente em N a chance de sucesso de aplicar o debuff Freeze. |
| Increase Freezing Debuff Success Rate | Passiva | 30 | Aumenta a Taxa de Sucesso do Debuff Freezing 10 pts | Aumenta adicionalmente em N a chance de sucesso de aplicar o debuff Frostbite. |

### Ramo 2 – Wind Soul

| Nó | Tipo | Máx | Requisitos | Efeito |
| --- | --- | --- | --- | --- |
| Wind Soul Enhancement Skill | Enhancement Skill | 20 | Wind Soul (aprendida) | Aumenta o DMG de Wind Soul em N. |
| DMG Count +1 | Nó de ligação | 15 | 15 pts no ramo | Ataques da skill conectada adicionam 1 de DMG de skill. |
| Increase Additional DMG Rate | Nó de ligação | 20 | — | Ataques da skill conectada aumentam a Additional DMG Rate em N%. |
| Increase Attack Speed | Nó de ligação | 10 | — | Aumenta a velocidade de ataque da skill conectada em N. |
| Aumenta o Alcance | Nó de ligação | 10 | 10 pts no ramo | Aumenta em N tile(s) o alcance de ataque da habilidade conectada. |
| Increase Skill DMG | Nó de ligação | 20 | — | Ataques da skill conectada aumentam o DMG da skill em N. |
| Weapon DMG Increase | Nó de ligação | 20 | — | Aumenta o DMG (Máx/Mín) da arma equipada em N%. |
| Increase chance to create Chilling Magic Circle | Proc de debuff | 20 | — | Ao atacar com a skill, N% de chance de criar um campo mágico Freezing. (O campo mágico dura 10 segundos/Cooldown de 20 segundos) Aplica o efeito Freeze (lentidão e redução de DEF) em até 7 alvos. |
| Increase chance to create Bleeding Magic Circle | Proc de debuff | 20 | — | Ao atacar com a skill, N% de chance de criar um campo mágico Bleeding. (O campo mágico dura 10 segundos/Cooldown de 20 segundos) Aplica o efeito Bleed (dano adicional) em até 7 alvos. |
| Chilling Effect Enhancement | Passiva | 30 | Increase chance to create Chilling Magic Circle 10 pts | Aumenta o efeito de redução de DEF do debuff Chilling em N. |
| Increase Freezing debuff target count | Passiva | 20 | Increase chance to create Chilling Magic Circle 10 pts | Aumenta em N o número de alvos afetados pelo debuff dentro do campo mágico Freezing |
| Increase Freezing Debuff Success Rate | Passiva | 30 | Increase chance to create Chilling Magic Circle 10 pts | Aumenta em N a chance de sucesso ao aplicar o debuff Freeze. |
| Increase Freezing debuff range | Passiva | 20 | Increase chance to create Chilling Magic Circle 10 pts | Aumenta a AOE do campo mágico Freezing em N. |
| Increase chance to enhance to Freezing Magic Circle | Passiva | 10 | Increase chance to create Chilling Magic Circle 10 pts | Alvos Frozen recebem uma chance de sucesso do debuff Frostbite a cada segundo, que aplica os efeitos de Frostbite. A velocidade de ataque é reduzida quando afetado por Frostbite. |
| Freezing Damage Increase | Passiva | 30 | Increase chance to enhance to Freezing Magic Circle 10 pts | Aumenta em N% o efeito de redução de velocidade de ataque do debuff Frostbite. |
| Increase Freezing debuff target count | Passiva | 20 | Increase chance to enhance to Freezing Magic Circle 10 pts | Aumenta em N o número de alvos afetados pelo debuff dentro do campo mágico Frostbite. |
| Increase Freezing Debuff Success Rate | Passiva | 30 | Increase chance to enhance to Freezing Magic Circle 10 pts | Aumenta em N a chance de sucesso ao aplicar o debuff Frostbite. |
| Increase Chilling Magic Circle Duration | Passiva | 10 | Increase chance to enhance to Freezing Magic Circle 10 pts | Aumenta a duração do debuff Chilling em N segundo(s). |
| Bleeding Damage Enhancement | Passiva | 30 | Increase chance to create Bleeding Magic Circle 10 pts | Aumenta o DMG de sangramento do debuff Bleeding em N. |
| Aumenta a quantidade de alvos do debuff Hemorrhage | Passiva | 20 | Increase chance to create Bleeding Magic Circle 10 pts | Aumenta em N a quantidade de alvos afetados pelo debuff dentro do campo mágico de Bleeding. |
| Aumenta a Taxa de Sucesso do Debuff Hemorrhage | Passiva | 30 | Increase chance to create Bleeding Magic Circle 10 pts | Aumenta em N a chance de sucesso de aplicar o debuff Bleeding. |
| Aumenta o alcance do debuff Hemorrhage | Passiva | 20 | Increase chance to create Bleeding Magic Circle 10 pts | Aumenta em N a área de efeito (AOE) do campo mágico de Bleeding. |
| Aumenta a chance de evoluir para o Hemorrhage Magic Circle | Passiva | 10 | Increase chance to create Bleeding Magic Circle 10 pts | Alvos com Bleeding recebem, a cada segundo, uma chance de sucesso do debuff Severe Bleeding, que aplica os efeitos de Severe Bleeding. O dano de Bleeding é x2 quando o alvo está afetado por Severe Bleeding. |
| Aumento de Dano de Hemorrhage | Passiva | 30 | Aumenta a chance de evoluir para o Hemorrhage Magic Circle 10 pts | Aumenta em N o dano de sangramento (bleeding) do debuff Hemorrhage. |
| Aumenta a quantidade de alvos do debuff Hemorrhage | Passiva | 20 | Aumenta a chance de evoluir para o Hemorrhage Magic Circle 10 pts | Aumenta em N a quantidade de alvos afetados pelo campo mágico de Severe Bleeding. |
| Aumenta a Taxa de Sucesso do Debuff Hemorrhage | Passiva | 30 | Aumenta a chance de evoluir para o Hemorrhage Magic Circle 10 pts | Aumenta em N a chance de sucesso de aplicar o debuff Severe Bleeding. |
| Aumenta a Duração do Bleeding Magic Circle | Passiva | 10 | Aumenta a chance de evoluir para o Hemorrhage Magic Circle 10 pts | Aumenta em N segundo(s) a duração do debuff Bleeding. |
| Chance adicional de evoluir para o Freezing Magic Circle | Passiva | 20 | Increase chance to create Chilling Magic Circle 10 pts | A chance de criar o campo mágico de Freezing é aumentada em mais N%. |
| Aprimoramento Adicional do Efeito de Freezing | Passiva | 30 | Aumento de Dano de Freezing 10 pts | Aumenta adicionalmente em N% o efeito de redução de velocidade de ataque do debuff Frostbite. |
| Aumento da quantidade de alvos do debuff Freezing / Freezing | Passiva | 20 | Aumenta a quantidade de alvos do debuff Freezing 10 pts, Aumenta a quantidade de alvos do debuff Freezing 10 pts | Aumenta em N a quantidade de alvos afetados pelo debuff dentro do campo mágico de Freezing/Frostbite. |
| Increase Freezing Debuff Success Rate | Passiva | 30 | Aumenta a Taxa de Sucesso do Debuff Freezing 10 pts | Aumenta adicionalmente em N a chance de sucesso de aplicar o debuff Freeze. |
| Increase Freezing Debuff Success Rate | Passiva | 30 | Aumenta a Taxa de Sucesso do Debuff Freezing 10 pts | Aumenta adicionalmente em N a chance de sucesso de aplicar o debuff Frostbite. |
| Chance adicional de evoluir para o Hemorrhage Magic Circle | Passiva | 20 | Increase chance to create Bleeding Magic Circle 10 pts | A chance de criar o campo mágico de Bleeding é aumentada em mais N%. |
| Aprimoramento Adicional do Efeito de Hemorrhage | Passiva | 30 | Aumento de Dano de Hemorrhage 10 pts | Aumenta adicionalmente em N o dano de sangramento do debuff Hemorrhage. |
| Aumento da quantidade de alvos do debuff Hemorrhage / Hemorrhage | Passiva | 20 | Aumenta a quantidade de alvos do debuff Hemorrhage 10 pts, Aumenta a quantidade de alvos do debuff Hemorrhage 10 pts | Aumenta em N a quantidade de alvos afetados pelo debuff dentro do campo mágico de Bleeding/Severe Bleeding. |
| Aumenta a Taxa de Sucesso do Debuff Hemorrhage | Passiva | 30 | Aumenta a Taxa de Sucesso do Debuff Hemorrhage 10 pts | Aumenta adicionalmente em N a chance de sucesso de aplicar o debuff Bleeding. |
| Aumenta a Taxa de Sucesso do Debuff Hemorrhage | Passiva | 30 | Aumenta a Taxa de Sucesso do Debuff Hemorrhage 10 pts | Aumenta adicionalmente em N a chance de sucesso de aplicar o debuff Severe Bleeding. |

### Ramo 3 – Fire Burst Strengthener

| Nó | Tipo | Máx | Requisitos | Efeito |
| --- | --- | --- | --- | --- |
| Fire Burst Enhancement Skill | Enhancement Skill | 20 | Fire Burst Strengthener 10 pts | Aumenta o DMG de FireBurst em N. |
| DMG Count +2 | Nó de ligação | 15 | 15 pts no ramo | Ataques da skill conectada adicionam 2 de DMG de skill. |
| Increase Additional DMG Rate | Nó de ligação | 20 | — | Ataques da skill conectada aumentam a Additional DMG Rate em N%. |
| Aumenta o Alcance da Skill | Nó de ligação | 10 | 10 pts no ramo | O alcance de ataque da skill conectada aumenta em N tile(s). |
| Aumenta o Alcance | Nó de ligação | 10 | 10 pts no ramo | Aumenta em N tile(s) o alcance de ataque da habilidade conectada. |
| Increase Skill DMG | Nó de ligação | 20 | — | Ataques da skill conectada aumentam o DMG da skill em N. |
| Weapon DMG Increase | Nó de ligação | 20 | — | Aumenta o DMG (Máx/Mín) da arma equipada em N%. |
| Aumenta a chance de criar Poison Magic Circles | Proc de debuff | 20 | — | Ao atacar com a habilidade, há N% de chance de criar um campo mágico de Poisoning. (O campo mágico dura 10 segundos/Recarga de 20 segundos) Aplica o efeito de Poison (dano ao longo do tempo) em até 7 alvos. |
| Increase chance to create Bleeding Magic Circle | Proc de debuff | 20 | — | Ao atacar com a skill, N% de chance de criar um campo mágico Bleeding. (O campo mágico dura 10 segundos/Cooldown de 20 segundos) Aplica o efeito Bleed (dano adicional) em até 7 alvos. |
| Aprimoramento de Dano de Poison | Passiva | 30 | Aumenta a chance de criar Poison Magic Circles 10 pts | Aumenta em N o dano ao longo do tempo (DoT) de veneno de Poisoning. |
| Aumenta a quantidade de alvos do debuff Poison | Passiva | 20 | Aumenta a chance de criar Poison Magic Circles 10 pts | Aumenta em N a quantidade de alvos afetados pelo debuff dentro do campo mágico de Poisoning. |
| Aumenta a Taxa de Sucesso do Debuff Poison | Passiva | 30 | Aumenta a chance de criar Poison Magic Circles 10 pts | Aumenta em N a chance de sucesso de aplicar o debuff Poisoning. |
| Aumenta o alcance do debuff Poison | Passiva | 20 | Aumenta a chance de criar Poison Magic Circles 10 pts | Aumenta em N a área de efeito (AOE) do campo mágico de Poisoning. |
| Aumenta a chance de evoluir para o Addiction Magic Circle | Passiva | 10 | Aumenta a chance de criar Poison Magic Circles 10 pts | Alvos envenenados recebem, a cada segundo, uma chance de sucesso do debuff Toxic, que aplica os efeitos de Toxic. O dano de Poison é x2 quando o alvo está afetado por Toxic. |
| Aumento de Dano de Addiction | Passiva | 30 | Aumenta a chance de evoluir para o Addiction Magic Circle 10 pts | Aumenta em N o dano ao longo do tempo (DoT) de veneno de Deadly Poison. |
| Aumenta a quantidade de alvos do debuff Poison | Passiva | 20 | Aumenta a chance de evoluir para o Addiction Magic Circle 10 pts | Aumenta em N a quantidade de alvos afetados pelo debuff dentro do campo mágico de Toxic. |
| Aumenta a Taxa de Sucesso do Debuff Poison | Passiva | 30 | Aumenta a chance de evoluir para o Addiction Magic Circle 10 pts | Aumenta em N a chance de sucesso de aplicar o debuff Toxic. |
| Aumenta a Duração do Poison Magic Circle | Passiva | 10 | Aumenta a chance de evoluir para o Addiction Magic Circle 10 pts | Aumenta em N segundo(s) a duração de Poisoning. |
| Bleeding Damage Enhancement | Passiva | 30 | Increase chance to create Bleeding Magic Circle 10 pts | Aumenta o DMG de sangramento do debuff Bleeding em N. |
| Aumenta a quantidade de alvos do debuff Hemorrhage | Passiva | 20 | Increase chance to create Bleeding Magic Circle 10 pts | Aumenta em N a quantidade de alvos afetados pelo debuff dentro do campo mágico de Bleeding. |
| Aumenta a Taxa de Sucesso do Debuff Hemorrhage | Passiva | 30 | Increase chance to create Bleeding Magic Circle 10 pts | Aumenta em N a chance de sucesso de aplicar o debuff Bleeding. |
| Aumenta o alcance do debuff Hemorrhage | Passiva | 20 | Increase chance to create Bleeding Magic Circle 10 pts | Aumenta em N a área de efeito (AOE) do campo mágico de Bleeding. |
| Aumenta a chance de evoluir para o Hemorrhage Magic Circle | Passiva | 10 | Increase chance to create Bleeding Magic Circle 10 pts | Alvos com Bleeding recebem, a cada segundo, uma chance de sucesso do debuff Severe Bleeding, que aplica os efeitos de Severe Bleeding. O dano de Bleeding é x2 quando o alvo está afetado por Severe Bleeding. |
| Aumento de Dano de Hemorrhage | Passiva | 30 | Aumenta a chance de evoluir para o Hemorrhage Magic Circle 10 pts | Aumenta em N o dano de sangramento (bleeding) do debuff Hemorrhage. |
| Aumenta a quantidade de alvos do debuff Hemorrhage | Passiva | 20 | Aumenta a chance de evoluir para o Hemorrhage Magic Circle 10 pts | Aumenta em N a quantidade de alvos afetados pelo campo mágico de Severe Bleeding. |
| Aumenta a Taxa de Sucesso do Debuff Hemorrhage | Passiva | 30 | Aumenta a chance de evoluir para o Hemorrhage Magic Circle 10 pts | Aumenta em N a chance de sucesso de aplicar o debuff Severe Bleeding. |
| Aumenta a Duração do Bleeding Magic Circle | Passiva | 10 | Aumenta a chance de evoluir para o Hemorrhage Magic Circle 10 pts | Aumenta em N segundo(s) a duração do debuff Bleeding. |
| Chance adicional de evoluir para Poison Magic Circles | Passiva | 20 | Aumenta a chance de criar Poison Magic Circles 10 pts | A chance de criar o campo mágico de Poisoning é aumentada em mais N%. |
| Aprimoramento Adicional de Dano de Addiction | Passiva | 30 | Aumento de Dano de Addiction 10 pts | Aumenta adicionalmente em N o dano ao longo do tempo (DoT) de veneno do debuff Deadly Poison. |
| Aumento da quantidade de alvos do debuff Poison / Poison | Passiva | 20 | Aumenta a quantidade de alvos do debuff Poison 10 pts, Aumenta a quantidade de alvos do debuff Poison 10 pts | Aumenta em N a quantidade de alvos afetados pelo debuff dentro do campo mágico de Poisoning/Toxic. |
| Aumenta a Taxa de Sucesso do Debuff Poison | Passiva | 30 | Aumenta a Taxa de Sucesso do Debuff Poison 10 pts | Aumenta adicionalmente em N a chance de sucesso de aplicar o debuff Poisoning. |
| Aumenta a Taxa de Sucesso do Debuff Poison | Passiva | 30 | Aumenta a Taxa de Sucesso do Debuff Poison 10 pts | Aumenta adicionalmente em N a chance de sucesso de aplicar o debuff Toxic. |
| Chance adicional de evoluir para o Hemorrhage Magic Circle | Passiva | 20 | Increase chance to create Bleeding Magic Circle 10 pts | A chance de criar o campo mágico de Bleeding é aumentada em mais N%. |
| Aprimoramento Adicional do Efeito de Hemorrhage | Passiva | 30 | Aumento de Dano de Hemorrhage 10 pts | Aumenta adicionalmente em N o dano de sangramento do debuff Hemorrhage. |
| Aumento da quantidade de alvos do debuff Hemorrhage / Hemorrhage | Passiva | 20 | Aumenta a quantidade de alvos do debuff Hemorrhage 10 pts, Aumenta a quantidade de alvos do debuff Hemorrhage 10 pts | Aumenta em N a quantidade de alvos afetados pelo debuff dentro do campo mágico de Bleeding/Severe Bleeding. |
| Aumenta a Taxa de Sucesso do Debuff Hemorrhage | Passiva | 30 | Aumenta a Taxa de Sucesso do Debuff Hemorrhage 10 pts | Aumenta adicionalmente em N a chance de sucesso de aplicar o debuff Bleeding. |
| Aumenta a Taxa de Sucesso do Debuff Hemorrhage | Passiva | 30 | Aumenta a Taxa de Sucesso do Debuff Hemorrhage 10 pts | Aumenta adicionalmente em N a chance de sucesso de aplicar o debuff Severe Bleeding. |

### Ramo 4 – Spirit Blast Strengthener

| Nó | Tipo | Máx | Requisitos | Efeito |
| --- | --- | --- | --- | --- |
| Spirit Blast Enhancement Skill | Enhancement Skill | 20 | Spirit Blast Strengthener 10 pts | Aumenta o DMG de Spirit Blast em N. |
| DMG Count +1 | Nó de ligação | 15 | 15 pts no ramo | Ataques da skill conectada adicionam 1 de DMG de skill. |
| Increase Additional DMG Rate | Nó de ligação | 20 | — | Ataques da skill conectada aumentam a Additional DMG Rate em N%. |
| Increase Target | Nó de ligação | 10 | 10 pts no ramo | Ataques da skill conectada aumentam em N o número de alvos que recebem o DMG. |
| Aumenta o Alcance | Nó de ligação | 10 | 10 pts no ramo | Aumenta em N tile(s) o alcance de ataque da habilidade conectada. |
| Increase Skill DMG | Nó de ligação | 20 | — | Ataques da skill conectada aumentam o DMG da skill em N. |
| Weapon DMG Increase | Nó de ligação | 20 | — | Aumenta o DMG (Máx/Mín) da arma equipada em N%. |
| Increase chance to create Chilling Magic Circle | Proc de debuff | 20 | — | Ao atacar com a skill, N% de chance de criar um campo mágico Freezing. (O campo mágico dura 10 segundos/Cooldown de 20 segundos) Aplica o efeito Freeze (lentidão e redução de DEF) em até 7 alvos. |
| Increase chance to create Bleeding Magic Circle | Proc de debuff | 20 | — | Ao atacar com a skill, N% de chance de criar um campo mágico Bleeding. (O campo mágico dura 10 segundos/Cooldown de 20 segundos) Aplica o efeito Bleed (dano adicional) em até 7 alvos. |
| Chilling Effect Enhancement | Passiva | 30 | Increase chance to create Chilling Magic Circle 10 pts | Aumenta o efeito de redução de DEF do debuff Chilling em N. |
| Increase Freezing debuff target count | Passiva | 20 | Increase chance to create Chilling Magic Circle 10 pts | Aumenta em N o número de alvos afetados pelo debuff dentro do campo mágico Freezing |
| Increase Freezing Debuff Success Rate | Passiva | 30 | Increase chance to create Chilling Magic Circle 10 pts | Aumenta em N a chance de sucesso ao aplicar o debuff Freeze. |
| Increase Freezing debuff range | Passiva | 20 | Increase chance to create Chilling Magic Circle 10 pts | Aumenta a AOE do campo mágico Freezing em N. |
| Increase chance to enhance to Freezing Magic Circle | Passiva | 10 | Increase chance to create Chilling Magic Circle 10 pts | Alvos Frozen recebem uma chance de sucesso do debuff Frostbite a cada segundo, que aplica os efeitos de Frostbite. A velocidade de ataque é reduzida quando afetado por Frostbite. |
| Freezing Damage Increase | Passiva | 30 | Increase chance to enhance to Freezing Magic Circle 10 pts | Aumenta em N% o efeito de redução de velocidade de ataque do debuff Frostbite. |
| Increase Freezing debuff target count | Passiva | 20 | Increase chance to enhance to Freezing Magic Circle 10 pts | Aumenta em N o número de alvos afetados pelo debuff dentro do campo mágico Frostbite. |
| Increase Freezing Debuff Success Rate | Passiva | 30 | Increase chance to enhance to Freezing Magic Circle 10 pts | Aumenta em N a chance de sucesso ao aplicar o debuff Frostbite. |
| Increase Chilling Magic Circle Duration | Passiva | 10 | Increase chance to enhance to Freezing Magic Circle 10 pts | Aumenta a duração do debuff Chilling em N segundo(s). |
| Bleeding Damage Enhancement | Passiva | 30 | Increase chance to create Bleeding Magic Circle 10 pts | Aumenta o DMG de sangramento do debuff Bleeding em N. |
| Aumenta a quantidade de alvos do debuff Hemorrhage | Passiva | 20 | Increase chance to create Bleeding Magic Circle 10 pts | Aumenta em N a quantidade de alvos afetados pelo debuff dentro do campo mágico de Bleeding. |
| Aumenta a Taxa de Sucesso do Debuff Hemorrhage | Passiva | 30 | Increase chance to create Bleeding Magic Circle 10 pts | Aumenta em N a chance de sucesso de aplicar o debuff Bleeding. |
| Aumenta o alcance do debuff Hemorrhage | Passiva | 20 | Increase chance to create Bleeding Magic Circle 10 pts | Aumenta em N a área de efeito (AOE) do campo mágico de Bleeding. |
| Aumenta a chance de evoluir para o Hemorrhage Magic Circle | Passiva | 10 | Increase chance to create Bleeding Magic Circle 10 pts | Alvos com Bleeding recebem, a cada segundo, uma chance de sucesso do debuff Severe Bleeding, que aplica os efeitos de Severe Bleeding. O dano de Bleeding é x2 quando o alvo está afetado por Severe Bleeding. |
| Aumento de Dano de Hemorrhage | Passiva | 30 | Aumenta a chance de evoluir para o Hemorrhage Magic Circle 10 pts | Aumenta em N o dano de sangramento (bleeding) do debuff Hemorrhage. |
| Aumenta a quantidade de alvos do debuff Hemorrhage | Passiva | 20 | Aumenta a chance de evoluir para o Hemorrhage Magic Circle 10 pts | Aumenta em N a quantidade de alvos afetados pelo campo mágico de Severe Bleeding. |
| Aumenta a Taxa de Sucesso do Debuff Hemorrhage | Passiva | 30 | Aumenta a chance de evoluir para o Hemorrhage Magic Circle 10 pts | Aumenta em N a chance de sucesso de aplicar o debuff Severe Bleeding. |
| Aumenta a Duração do Bleeding Magic Circle | Passiva | 10 | Aumenta a chance de evoluir para o Hemorrhage Magic Circle 10 pts | Aumenta em N segundo(s) a duração do debuff Bleeding. |
| Chance adicional de evoluir para o Freezing Magic Circle | Passiva | 20 | Increase chance to create Chilling Magic Circle 10 pts | A chance de criar o campo mágico de Freezing é aumentada em mais N%. |
| Aprimoramento Adicional do Efeito de Freezing | Passiva | 30 | Aumento de Dano de Freezing 10 pts | Aumenta adicionalmente em N% o efeito de redução de velocidade de ataque do debuff Frostbite. |
| Aumento da quantidade de alvos do debuff Freezing / Freezing | Passiva | 20 | Aumenta a quantidade de alvos do debuff Freezing 10 pts, Aumenta a quantidade de alvos do debuff Freezing 10 pts | Aumenta em N a quantidade de alvos afetados pelo debuff dentro do campo mágico de Freezing/Frostbite. |
| Increase Freezing Debuff Success Rate | Passiva | 30 | Aumenta a Taxa de Sucesso do Debuff Freezing 10 pts | Aumenta adicionalmente em N a chance de sucesso de aplicar o debuff Freeze. |
| Increase Freezing Debuff Success Rate | Passiva | 30 | Aumenta a Taxa de Sucesso do Debuff Freezing 10 pts | Aumenta adicionalmente em N a chance de sucesso de aplicar o debuff Frostbite. |
| Chance adicional de evoluir para o Hemorrhage Magic Circle | Passiva | 20 | Increase chance to create Bleeding Magic Circle 10 pts | A chance de criar o campo mágico de Bleeding é aumentada em mais N%. |
| Aprimoramento Adicional do Efeito de Hemorrhage | Passiva | 30 | Aumento de Dano de Hemorrhage 10 pts | Aumenta adicionalmente em N o dano de sangramento do debuff Hemorrhage. |
| Aumento da quantidade de alvos do debuff Hemorrhage / Hemorrhage | Passiva | 20 | Aumenta a quantidade de alvos do debuff Hemorrhage 10 pts, Aumenta a quantidade de alvos do debuff Hemorrhage 10 pts | Aumenta em N a quantidade de alvos afetados pelo debuff dentro do campo mágico de Bleeding/Severe Bleeding. |
| Aumenta a Taxa de Sucesso do Debuff Hemorrhage | Passiva | 30 | Aumenta a Taxa de Sucesso do Debuff Hemorrhage 10 pts | Aumenta adicionalmente em N a chance de sucesso de aplicar o debuff Bleeding. |
| Aumenta a Taxa de Sucesso do Debuff Hemorrhage | Passiva | 30 | Aumenta a Taxa de Sucesso do Debuff Hemorrhage 10 pts | Aumenta adicionalmente em N a chance de sucesso de aplicar o debuff Severe Bleeding. |

### Grupo 5 – skills de finalização

| Nó | Tipo | Máx | Requisitos | Efeito |
| --- | --- | --- | --- | --- |
| Poison Storm | Enhancement Skill | 10 | 10 pts no ramo | Quando a habilidade Poison Storm é usada em alvos afetados por Toxic, é aplicado um dano de explosão de Toxic. Ao aprimorar as opções adicionais, elas serão aplicadas à habilidade. |
| Frozen Slayer | Enhancement Skill | 10 | 10 pts no ramo | Quando a habilidade Frozen Slayer é usada em alvos afetados por Frostbite, é aplicado um dano de explosão de Frostbite. Ao aprimorar as opções adicionais, elas serão aplicadas à habilidade. |
| Bloodying Hit | Enhancement Skill | 10 | 10 pts no ramo | Quando a habilidade Bleeding Hit é usada em alvos afetados por Severe Bleeding, é aplicado um dano de explosão de Severe Bleeding. Ao aprimorar as opções adicionais, elas serão aplicadas à habilidade. |
| Efeito de Infecção da Explosão de Poison Storm | Passiva | 20 | 10 pts no ramo | Aumenta em N a área de efeito (AOE) da explosão de Poison Storm. |
| Aprimoramento de Dano de Poison Storm | Passiva | 20 | — | Aumenta em N o dano de explosão de Poison Storm. |
| Efeito de Infecção da Explosão de Poison Storm | Passiva | 10 | 10 pts no ramo | O debuff se espalha para N alvos ao redor do alvo atingido por Poison Storm. O estágio do debuff nos alvos afetados aumenta em 1. (Normal > Poison > Toxic) |
| Aprimoramento de Dano de Poison Storm | Passiva | 20 | — | Aumenta adicionalmente em N o dano de explosão de Poison Storm. |
| Efeito de Infecção da Explosão de Frozen Slayer | Passiva | 20 | 10 pts no ramo | Aumenta em N a área de efeito (AOE) da explosão de Frozen Slayer. |
| Aprimoramento de Dano de Frozen Slayer | Passiva | 20 | — | Aumenta em N o dano de explosão de Frozen Slayer. |
| Efeito de Infecção da Explosão de Frozen Slayer | Passiva | 10 | 10 pts no ramo | O debuff se espalha para N alvos ao redor do alvo atingido por Frozen Slayer. O estágio do debuff nos alvos afetados aumenta em 1. (Normal > Frozen > Frostbite) |
| Aprimoramento de Dano de Frozen Slayer | Passiva | 20 | — | Aumenta adicionalmente o dano da explosão de Frozen Slayer em N. |
| Efeito de Infecção da Explosão de Bloodying Hit | Passiva | 20 | 10 pts no ramo | Aumenta a AOE da explosão de Bleeding Hit em N. |
| Aprimoramento de Dano de Bloodying Hit | Passiva | 20 | — | Aumenta o DMG da explosão de Bloodying Hit em N. |
| Efeito de Infecção da Explosão de Bloodying Hit | Passiva | 10 | 10 pts no ramo | O debuff se espalha para N alvos ao redor do alvo atingido por Bleeding Hit. O estágio do debuff nos alvos afetados aumenta em 1. (Normal > Sangramento > Sangramento Severo) |
| Aprimoramento de Dano de Bloodying Hit | Passiva | 20 | — | Aumenta adicionalmente o dano da explosão de Bleeding Hit em N. |

### Ability Cards no Dark Lord

Desde a Season 19 o Dark Lord também encaixa Ability Cards no Ability Enhancement Core. A carta de dano extra Bolt abaixo adiciona dano Bolt às suas habilidades de aprimoramento da 4ª árvore e à habilidade de 5ª classe.   O Ability Enhancement Core e o Ability Cards Book com o tooltip da carta [Extra Damage] Bolt. Captura de um servidor Season 21.

## O Dark Horse e o Dark Raven

Dois pets que mais ninguém pode usar: o Dark Horse, uma montaria blindada invocada com o Dark Horse Horn no nível 218, e o Dark Raven (chamado de Dark Spirit nos arquivos), invocado a partir de um apito. Ambos escalam com Command, e quatro nodes da master tree existem só para fortalecê-los.  Dark Horse Horn
O item de invocação

| Pet | Nível | Invocado por | Suporte na master tree |
| --- | --- | --- | --- |
| Dark Horse | 218 | Dark Horse Horn | Horse Strengthener (20 pts) |
| Dark Raven (Dark Spirit) | – | Apito Dark Spirit | Spirit Noble (20), Spirit Critical DMG Probability (20), Spirit Excellent DMG Probability (20) |

O Raven é um status de dano, não uma decoração. Três nodes de master separados, de 20 pontos cada, existem só para escalá-lo — 60 pontos da sua árvore. Ele ataca de forma independente e seu dano depende de Command, o que é mais um motivo para a build focada em Command ser a real. Na imagem acima: só é mostrado o Dark Horse Horn. O próprio Dark Horse existe no cliente como `Data\Skill\DarkHorse.bmd` — uma montaria blindada azul e dourada — mas seu esqueleto é uma lista de ossos plana que o jogo monta em tempo real, então não pode ser renderizado como uma imagem estática fora do cliente. Os cavalos recoloridos que você talvez já tenha visto em outro lugar são montarias de evento, não pets do Dark Lord. O Dark Raven, da mesma forma, não tem um modelo próprio que possamos renderizar. Preferimos mostrar um item verificado a três imagens erradas.

## A Escada de Cetros

Cetros são a arma exclusiva do Dark Lord — 25 das 73 maças e cetros do jogo são só dele. A escada de mastery vai do Bloodangel em 400 até o Imperial em 1.600.

| Cetro | Nível | Dano | Strength necessária | Grade |
| --- | --- | --- | --- | --- |
| Bloodangel Scepter | 400 | 188–200 | 706 | Mastery 1 |
| Darkangel Scepter | 600 | 223–233 | 740 | Mastery 2 |
| Holyangel Scepter | 800 | 318–330 | 744 | Mastery 3 |
| Soul Scepter | 900 | 403–416 | 753 | Mastery 4 |
| Blue Eye Scepter | 1,000 | 490–504 | 759 | Mastery 5 |
| Silver Heart Scepter | 1,100 | 577–593 | 774 | Mastery 6 |
| Manticore Scepter | 1,200 | 664–682 | 774 | Mastery 7 |
| Brilliant Scepter | 1,300 | 751–771 | 774 | Mastery 8 |
| Apocalypse Scepter | 1,400 | 838–860 | 774 | Mastery 9 |
| Lightning Scepter | 1,500 | 924–948 | 774 | Mastery 10 |
| Temple Guard Scepter | 1,500 | 977–1,001 | 769 | Legendary 1 |
| Imperial Scepter | 1,600 | 1,028–1,052 | 769 | Legendary 2 |

Bloodangel
Lv 400 · 188–200 Darkangel
Lv 600 · 223–233 Holyangel
Lv 800 · 318–330 Soul
Lv 900 · 403–416 Blue Eye
Lv 1.000 · 490–504 Silver Heart
Lv 1.100 · 577–593 Manticore
Lv 1.200 · 664–682 Brilliant
Lv 1.300 · 751–771 Apocalypse
Lv 1.400 · 838–860 Lightning
Lv 1.500 · 924–948 Temple Guard
Lv 1.500 · 977–1.001 Blessed Divine Arch
331–341

### Antes da mastery

| Cetro | Nível | Dano | Strength necessária |
| --- | --- | --- | --- |
| Battle Scepter | – | 41–52 | 171 |
| Master Scepter | – | 57–68 | 231 |
| Great Scepter | – | 74–85 | 293 |
| Lord Scepter | – | 91–102 | 357 |
| Shining Scepter | – | 99–111 | 405 |
| Great Lord Scepter | – | 108–120 | 422 |
| Striker Scepter | – | 112–124 | 427 |
| Absolute Scepter | 380 | 114–132 | 598 |
| Soleil Scepter | 380 | 130–153 | 392 |
| Thunderbolt | 400 | 127–154 | 606 |
| Divine Scepter of Archangel | – | 200–223 | 355 |

Battle Scepter
41–52 Lord Scepter
91–102 Great Lord
108–120 Absolute
Lv 380 · 114–132 Soleil
Lv 380 · 130–153 Thunderbolt
Lv 400 · 127–154 Divine Archangel
200–223  O Soleil supera o Absolute apesar de estarem no mesmo nível. Ambos são desbloqueados em 380, mas o Soleil causa 130–153 contra 114–132 do Absolute *e* exige 392 Strength em vez de 598. Se você vai escolher um cetro antes do 400, é o Soleil — a Strength economizada vai para Command.

## Sets Iniciais – O Que Usar Antes do 400

A própria armadura do Dark Lord abaixo dos tiers de mastery, usada no personagem. Estes são sets de cinco peças — capacete incluído — então os totais abaixo cobrem todos os cinco slots.  Light Plate
91 def Adamantine
124 def Dark Steel
146 def Dark Master
186 def Dark Soul
Lv 150 · 144 def Glorious
166 def Royal
Lv 380 · 220 def Sunlight
Lv 380 · 246 def Ambition
Lv 400 · 265 def  Ambition no 400 é o set de ponte. Ele carrega 265 de defesa total contra os 236 do Bloodangel Lord — então o primeiro set de mastery é na verdade um *downgrade* em defesa bruta. Vale pegar o Bloodangel só pelos slots de opção de mastery e pelo caminho de upgrade; se você é puramente PvE, fique no Ambition até o Darkangel.

## Escada de Sets do Dark Lord – Todos os Tiers Equipados

Os doze tiers de mastery, cada um composto sobre o personagem a partir dos próprios arquivos de modelo do cliente — dez graus de mastery, depois os dois sets Legendary.  Bloodangel
Lv 400 · 236 def Darkangel
Lv 600 · 361 def Holyangel
Lv 800 · 611 def Awakening Soul
Lv 900 · 833 def Blue Eye
Lv 1.000 · 1058 def Silverheart
Lv 1.100 · 1283 def Manticore
Lv 1.200 · 1508 def Brilliant
Lv 1.300 · 1733 def Apocalypse
Lv 1.400 · 1958 def Lightning
Lv 1.500 · 2183 def Temple Guard
Lv 1.500 · 2526 def Imperial
Lv 1.600 · 2642 def

A mesma escada em números, todos os cinco slots:

| Grade | Set | Nível | Helm | Armadura | Pants | Gloves | Boots | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Mastery 1 | Bloodangel Lord | 400 | 44 | 61 | 49 | 39 | 43 | 236 |
| Mastery 2 | Darkangel Lord | 600 | 69 | 86 | 74 | 64 | 68 | 361 |
| Mastery 3 | Holyangel Lord | 800 | 119 | 136 | 124 | 114 | 118 | 611 |
| Mastery 4 | Awakening Soul Lord | 900 | 162 | 181 | 169 | 159 | 162 | 833 |
| Mastery 5 | Blue Eye Lord | 1,000 | 207 | 226 | 214 | 204 | 207 | 1058 |
| Mastery 6 | Silverheart Lord | 1,100 | 252 | 271 | 259 | 249 | 252 | 1283 |
| Mastery 7 | Manticore Lord | 1,200 | 297 | 316 | 304 | 294 | 297 | 1508 |
| Mastery 8 | Brilliant Lord | 1,300 | 342 | 361 | 349 | 339 | 342 | 1733 |
| Mastery 9 | Apocalypse Lord | 1,400 | 387 | 406 | 394 | 384 | 387 | 1958 |
| Mastery 10 | Lightning Lord | 1,500 | 432 | 451 | 439 | 429 | 432 | 2183 |
| Legendary 1 | Temple Guard Lord | 1,500 | 500 | 521 | 508 | 497 | 500 | 2526 |
| Legendary 2 | Imperial Lord | 1,600 | 525 | 546 | 533 | 522 | 516 | 2642 |

Cada passo de mastery adiciona exatamente 225 de defesa a partir do Awakening Soul em diante — a escada é perfeitamente linear. Os dois sets Legendary quebram o padrão: de Lightning para Temple Guard salta 343, o maior upgrade único disponível para ele.

## Capas – Ele Não Usa Asas

O slot das costas do Dark Lord recebe uma capa. A master tree trata isso quase como uma arma, além de armadura, com Emperor Cape Attack PowUp e Emperor Cape Defense PowUp, 20 pontos cada.  Cape of Lord
Lv 150 Cape of Emperor
Lv 400 · 3ª classe Control Wings
Lv 800 · 4ª classe Cloak of Yeongdo
Lv 1.200 · 5ª classe

Uma Small Cape of Lord também está disponível desde o nível 1 como item inicial, e existe um Talisman of Cape of Emperor que outras classes podem carregar, mas não equipar.

## Sets Ancient do Dark Lord

Todos os sets ancient que o Dark Lord pode usar, extraídos dos arquivos de set do servidor. Itens ancient têm exatamente a mesma aparência do set base (um Dragon Helm ancient continua sendo um Dragon Helm), então cada card mostra a armadura base equipada. As opções são desbloqueadas uma de cada vez conforme você equipa mais peças do mesmo set; o bônus de set completo exige todas as peças, incluindo qualquer arma, escudo, anel ou pingente que pertença a ele.     Anonymous Leather Set
4 peças · item level 8 *Small Shield, Leather Helm, Leather Pants, Leather Boots*

- 2 peças – Increase Max. Life +50
- 3 peças – Increase Agility +50
- 4 peças – Increase defense when using shield weapons +25
Set completo

- Increase Damage
Warrior Leather Set
7 peças · item level 10 *Morning Star, Leather Helm, Leather Armor, Leather Pants, Leather Gloves, Leather Boots, Ring of Ice*

- 2 peças – Increase Strength +10
- 3 peças – Increase Skill Damage +10
- 4 peças – Increase Maximum AG +20
- 5 peças – Increase AG Value +5
- 6 peças – Increases Defense +20
- 7 peças – Increase Agility +10
Set completo

- Increases Critical Damage Chance
- Increase Excellent Damage Chance
- Increase Strength
Mist Bronze Set
3 peças · item level 16 *Bronze Helm, Bronze Pants, Bronze Gloves*

- 2 peças – Increases Stamina +20
- 3 peças – Increase Skill Damage +30
Set completo

- Double Damage Chance
- Increase Agility
Hyperion Bronze Set
3 peças · item level 18 *Bronze Armor, Bronze Pants, Bronze Boots*

- 2 peças – Increase Energy +15
- 3 peças – Increase Agility +15
Set completo

- Increase Skill Damage
- Increase Max. Mana
Eplete Scale Set
5 peças · nível de item 28 *Plate Shield, Scale Helm, Scale Armor, Scale Pants, Pendant of Lighting*

- 2 peças – Increase Skill Damage +15
- 3 peças – Increase Attack Rate +50
- 4 peças – Increase Wizardry Damage +5
- 5 peças – Increase Max. Life +50
Set completo

- Increase Maximum AG
- Increases Critical Damage Chance
- Increase Excellent Damage Chance
Berserker Scale Set
5 peças · nível de item 28 *Scale Helm, Scale Armor, Scale Pants, Scale Gloves, Scale Boots*

- 2 peças – Increase Max. Damage +10
- 3 peças – Increase Max. Damage +20
- 4 peças – Increase Max. Damage +30
- 5 peças – Increase Max. Damage +40
Set completo

- Increase Skill Damage
- Increase Strength
Moros Scale Set
5 peças · nível de item 28 *Scale Helm, Scale Armor, Scale Pants, Scale Gloves, Scale Boots*

- 2 peças – Increase Max. Life +30
- 3 peças – Increase Skill Damage +25
- 4 peças – Increases Defense +20
- 5 peças – Double Damage Chance +10
Set completo

- Increases Critical Damage Chance
- Increase Excellent Damage Chance
- Increase Critical Damage
- Increase Excellent Damage
Broy Adamantine Set
4 peças · item level 70 *Adamantine Pants, Adamantine Gloves, Adamantine Boots, Pendant of Ice*

- 2 peças – Increase Damage +20
- 3 peças – Increase Skill Damage +20
- 4 peças – Increase Energy +30
Set completo

- Increases Critical Damage Chance
- Increase Excellent Damage Chance
- Ignore Enemy's Defense
- Increase Command
Agnis Adamantine Set
4 peças · item level 78 *Adamantine Mask, Adamantine Armor, Adamantine Pants, Ring of Poison*

- 2 peças – Double Damage Chance +10
- 3 peças – Increases Defense +40
- 4 peças – Increase Skill Damage +20
Set completo

- Increases Critical Damage Chance
- Increase Excellent Damage Chance
- Increase Critical Damage
- Increase Excellent Damage
Meter Dark Soul Set
5 peças · item level 78 *Dark Soul Helm, Dark Soul Armor, Dark Soul Pants, Dark Soul Gloves, Dark Soul Boots*

- 2 peças – Increase Max. Life +50
- 3 peças – Increases Defense +40
- 4 peças – Double Damage Chance +15
- 5 peças – Increases Critical Damage Chance +15
Set completo

- Increase Excellent Damage Chance
- Increase Critical Damage
- Increase Excellent Damage
- Ignore Enemy's Defense
Khons Dark Steel Set
2 peças · item level 83 *Dark Steel Gloves, Dark Steel Boots*

- 2 peças – Increase Max. Life +200
Set completo

- Increases Critical Damage Chance
- Increase Excellent Damage Chance
Surt Glorious Set
5 peças · item level 105 *Lord Scepter, Glorious Mask, Glorious Armor, Glorious Gloves, Glorious Boots*

- 2 peças – Increase defense when using shield weapons +2
- 3 peças – Increases Defense +20
- 4 peças – Increase Strength +30
- 5 peças – Increase Max. Life +70
Set completo

- Increase Skill Damage
- Increase Critical Damage
- Increases Critical Damage Chance
- Increase Energy

Itens ancient também trazem um bônus de status oculto por tier (Tier I +5, Tier II +10 no status do set) e só podem ser obtidos no Illusion Temple, Blood Castle, Chaos Castle e em drops de chefes.

## Capas e Mantos do Dark Lord

O Dark Lord usa capas em vez de asas. A linha vai da Cape of Lord que um jovem Lord conquista até o Cloak of Yeongdo de nível 1.200:  Cape of Lord
Lv 150 · a clássica capa do Lord Wings of Curse
Lv 150 · 10 def Cloak of Death
Lv 290 · 27 def Cape of Emperor
Lv 400 · 3ª · 45 def Control Wings
Lv 800 · 4ª · 155 def Cloak of Yeongdo
Lv 1.200 · 5ª · 175 def

Uma Small Cape of Lord cobre o nível 1, e ele também pode usar Wings of Conqueror, Wings of Angel e Devil, e as Wings of Power de nível 750. Veja o guia completo de asas para status e crafting.

## Como Jogar de Dark Lord

Existe realmente uma build correta e duas formas de dar um toque diferente a ela. As três partem do mesmo ponto: Command não é opcional.

### 1. Command primeiro — a build que realmente funciona

Suba Command até 400 como sua primeira meta: isso desbloqueia Crown Force e Summon, e te deixa perto dos 500 necessários para Divine Force e Divine Aura. Depois suba até 620 para Spirit Blast. Strength recebe só o que seu cetro exige, e nada mais. É por isso que o Soleil Scepter importa — 392 Strength em vez de 598 libera mais de 200 pontos para Command.

### 2. Comandante de party

Mesma prioridade de status, mas você constrói em torno de uptime: Strengtheners de Divine Force e Divine Aura, Battle Glory Strengthener, Blessing of Experience, e Summon para reposicionar a party. Em um grupo fixo, esse Dark Lord vale mais que qualquer dealer de dano, porque os buffs duram 50 minutos e cobrem todo mundo.

### 3. Raven e cavalo

Command de novo, mas gastando pontos de master em Spirit Noble, nos dois nodes de probabilidade Spirit e em Horse Strengthener — 80 pontos que transformam os pets em uma parte real do seu dano. Exige que os pets estejam realmente nivelados e vivos.

| Build | Prioridade de status | Principais nodes de master | Melhor para |
| --- | --- | --- | --- |
| Command primeiro | Command → Strength → Stamina | Adds Command Stat, Command Attack Increase, Spirit Blast Strengthener | Jogo solo e geral |
| Comandante de party | Command → Stamina → Strength | Strengtheners de Divine Force / Divine Aura / Battle Glory | Parties fixas, eventos |
| Raven e cavalo | Command → Strength | Spirit Noble, crítico / excellent do Spirit, Horse Strengthener | Jogadores que querem que os pets importem |

O maior erro de Dark Lord é tratar Command como um status descartável. Parece um status de estilo porque nada mais no jogo tem um. Mas nove das skills dele não funcionam sem ele, três nodes de master escalam o Raven a partir dele, e um node converte ele diretamente em dano. Um Dark Lord com Strength alta e Command baixo é apenas um Dark Knight ruim que não consegue nem usar uma sword.

## Perguntas Frequentes

### O que é o status Command em MU Online?

Command é um quinto status que só o Dark Lord tem. Ele faz três coisas: bloqueia suas skills, escala os buffs de party dele e alimenta o pet Dark Raven. Nove das skills dele têm um requisito rígido de Command, de Fire Scream em 70 até Spirit Blast em 620.

### Quanto Command um Dark Lord precisa?

400 como primeiro marco (Crown Force e Summon), 500 para Divine Force e Divine Aura, e 620 para Spirit Blast, a skill de maior dano dele. Qualquer coisa abaixo de 200 deixa a maior parte do kit inutilizável.

### Por que não consigo usar Divine Force no nível 10?

Porque ela precisa de 500 Command, não de nível 10. A skill aparece na sua lista no nível 10, o que confunde muitos Dark Lords novos. O nível não é o bloqueio aqui — Command é.

### O Dark Lord usa asas?

Não, ele usa capas. Small Cape of Lord desde o nível 1, Cape of Lord no 150, Cape of Emperor no 400, Control Wings no 800 e Cloak of Yeongdo no 1.200. A master tree tem dois nodes dedicados de 20 pontos para a capa do Emperor.

### Qual arma o Dark Lord usa?

Cetros — 25 das 73 maças e cetros do jogo são exclusivos do Dark Lord. Ele também pode usar algumas swords, axes e escudos, mas nunca bows ou staffs. A master tree tem Scepter Strengthener e Scepter Mastery, com 20 pontos cada.

### Como funcionam os pets do Dark Lord?

O Dark Horse é invocado com o Dark Horse Horn no nível 218 e funciona como montaria; o Dark Raven (chamado de Dark Spirit nos arquivos) é invocado a partir de um apito e ataca por conta própria. Ambos escalam com Command, e quatro nodes da master tree, no total de 80 pontos, existem só para fortalecê-los.

### Por que o Dark Lord aprende skills de pergaminhos?

É uma mecânica exclusiva dele. Fire Burst, Summon, Dignity, Electric Spike, Fire Scream, Chaotic Diseier e Wind Soul chegam como pergaminhos consumíveis marcados como exclusivos do Dark Lord, em vez de serem treinados. Ter o pergaminho ainda não permite usar a skill se seu Command estiver muito baixo.

### Qual a melhor skill do Dark Lord para farm?

Chaotic Diseier no nível 100. Ela causa 220 de dano por 12 de mana e 4 de AG, e é uma das poucas skills fortes sem nenhum requisito de Command. Abra com Earth-Shake, que causa 150 de dano a 10 de alcance por zero mana, mas tem um bloqueio de 10 segundos.

### O primeiro set de mastery é realmente um upgrade?

Não em defesa bruta. O set Ambition no nível 400 dá 265 de defesa total em cinco peças; o Bloodangel Lord dá 236. Vale a pena pegar o Bloodangel pelos slots de opção de mastery e pelo caminho de upgrade, mas um Dark Lord puramente PvE pode ficar no Ambition até o Darkangel.

### Qual o melhor set do Dark Lord?

Imperial Lord no nível 1.600 — 2.642 de defesa em cinco peças. Cada passo de mastery a partir do Awakening Soul adiciona exatamente 225 de defesa, então a escada é linear; a exceção é de Lightning para Temple Guard, que salta 343 e é o maior upgrade único que ele pode fazer.

### O Dark Lord ganha 7 pontos de status por nível?

Sim, assim como o Magic Gladiator. Ele é uma classe de desbloqueio de conta e ganha 7 pontos por nível, enquanto a maioria das classes de primeira geração ganha 5. Ele precisa deles — Command é efetivamente um quinto status para custear.

## Continue Lendo

| Guia | Por que ajuda |
| --- | --- |
| Guia do Magic Gladiator | A outra classe de desbloqueio de conta com 7 pontos por nível. |
| Guia do Dark Knight | A comparação puramente física. |
| Guia do Summoner | Outra classe de suporte relacionada a Command. |
| Guia da Elf | A outra classe de suporte de party. |
| Todos os guias do MU Online | Todo guia de classe, season e sistema. |
