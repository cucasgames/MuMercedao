---
title: "Magic Gladiator de MU Online – Skills, Stats, Builds & Guia"
url: "https://muonline.net/pt/guides/mu-online-magic-gladiator/"
category: "guides"
updated: "Última atualização: 7 de setembro de 2026"
---

Nesta página: Builds rápidas · História · Stats & Linha de Classe · A Regra do Sem Capacete · Todas as Skills · As Três Charges · Master Tree · Escada de Armas · Sets Iniciais · Escada de Sets · Sets Ancient · Asas · Como Jogar · Perguntas Frequentes · 4ª Skill Tree

# Magic Gladiator de MU Online – Skills, Stats, Builds & Guia

O Magic Gladiator é o híbrido de MU Online: o braço de espada de um Dark Knight encaixado na lista de magias de um Dark Wizard, em um único personagem que ganha 7 pontos de status por nível em vez dos 5 de costume. Ele paga por isso de duas formas — começa travado até outro personagem alcançar o nível 220, e nunca pode usar um capacete.

## Builds e status de Magic Gladiator – resumo rápido

| Build | Status principal | Arma |
| --- | --- | --- |
| Físico de duas mãos | Força | Magic Two-Handed Sword |
| Uma mão e escudo | Força | Magic Sword + escudo |
| Mago de cajado | Energia | Magic Staff |

Status-chave: 900 Strength – Chaos Blade, Crusher / Spiral Charge · 1,073 Energy – Elemental Charge, Dark Blast, Meteor Strike · 1,326 Energy – Havok Spear

Também chamado de: MG · DM (Duel Master)  |  Mais detalhes: como jogar cada build · pontos de status e fórmulas    O visual de 4ª classe do Magic Gladiator — renderizado a partir do cliente do jogo da Temporada 21.

## Como o Magic Gladiator Aparece em Cada Evolução

O modelo base do personagem em cada mudança de classe, renderizado a partir dos próprios arquivos de player do game client — sem nenhuma armadura equipada, para você ver exatamente o que a evolução em si muda.  Magic Gladiator
Base Duel Master
3ª classe Magic Knight
4ª classe

### O Duple Knight no jogo

Os renders acima são os modelos sem equipamento. Este é um Duple Knight de 5ª classe completo — a última evolução do Magic Gladiator — na tela de seleção de personagem, com uma espada mágica em cada mão e asas de 5º nível. Sem elmo, como sempre nesta classe.   Um Duple Knight nível 1800 na tela de seleção de personagem. Captura de um servidor Season 21.

## História

O Magic Gladiator nunca deveria ter existido. Na história de MU, ele é um espadachim que quebrou a regra mais antiga da guilda e estudou magia lado a lado com a espada — uma disciplina que os Soul Masters guardam com ciúme e que os Blade Knights consideram indigna deles. Nenhuma das duas ordens o aceitou, então ele treinou sozinho.

É por isso que a classe é liberada apenas para quem já tem um personagem de nível 220 na mesma conta: o jogo trata o Magic Gladiator como algo que você precisa merecer o direito de jogar, não algo que você já começa tendo. Também é por isso que ele luta sem elmo. Os elmos de Lorencia são feitos para cavaleiros e magos que pertencem a uma ordem; o Magic Gladiator não pertence a nenhuma das duas, então não usa nenhum. Isso não é só enfeite de texto — está reforçado nos arquivos de itens, e nós conferimos.

## Status & Linha de Classes

O Magic Gladiator ganha 7 pontos por nível. Todas as outras classes de primeira geração ganham 5. Em 400 níveis isso dá aproximadamente 800 pontos de status extras, e é o único motivo pelo qual a classe continua viável mesmo sem slot de elmo e sem buffs de party.

| Propriedade | Magic Gladiator |
| --- | --- |
| Pontos por nível | 7 (todas as outras classes de 1ª geração: 5) |
| Requisito de desbloqueio | Qualquer personagem da conta no nível 220 |
| Nível inicial | 1 — mas ele pode equipar itens que outros personagens de nível 1 não podem |
| Slot de capacete | Nenhum. 0 dos 376 elmos nos arquivos de itens estão liberados para ele |
| Tipos de arma | Espadas, espadas mágicas, cajados, machados, maças, lanças — nunca arcos |
| Tipos de dano | Físico *e* Wizardry do mesmo personagem |
| Mudança de classe | Pula completamente a quest de 2ª classe — vai direto para a 3ª classe |

Os arquivos do servidor registram quatro estágios de evolução para o Magic Gladiator, e cada um libera sua própria faixa de equipamentos:

| Tier | Nome | Equipamento desbloqueado em |
| --- | --- | --- |
| 1º | Magic Gladiator | Tudo até o nível 380 |
| 3º | Duel Master | Nível 400 – 800: Wings of Ruin, sets Bloodangel Magic até Holyangel Magic |
| 4ª | 4ª classe | Nível 800 – 1,500: Destruction Wings, sets Awakening Soul até Lightning Magic |
| 5ª | 5ª classe | Nível 1,200+: Wings of Punishment, sets Temple Guard e Imperial Magic |

Não existe mudança de 2ª classe. Dark Knights viram Blade Knights no nível 150 e Blade Masters no 380. O Magic Gladiator não tem uma etapa intermediária equivalente — ele vai direto da classe base para Duel Master na quest de 3ª classe. Os arquivos de itens confirmam isso: os itens do MG pulam da flag de evolução 1 para a flag 3 sem nada no meio.

## A Regra do Sem Elmo – Verificada

Todo guia de MU Online repete que o Magic Gladiator não pode usar elmos. Aqui está a contagem real tirada do `ItemList.xml` da Season 21, que armazena uma flag de permissão por classe em cada um dos 4,896 itens do jogo:

| Slot | Itens no jogo | Utilizável pelo Magic Gladiator |
| --- | --- | --- |
| Elmos | 376 | 0 |
| Armadura | 412 | 52 |
| Pants | 412 | 52 |
| Gloves | 391 | 52 |
| Boots | 412 | 52 |
| Espadas | 136 | 53 |
| Cajados | 166 | 29 |
| Escudos | 127 | 17 |
| Arcos e Bestas | 74 | 0 |

Ou seja, um “set completo” para um Magic Gladiator é de quatro peças, não cinco. Isso importa mais do que parece:

- Ele perde a defesa base do elmo em todos os estágios — no Imperial isso representa uma boa parte de armadura que ele simplesmente nunca terá.
- Bônus de opções de set que contam peças equipadas atingem o limite com uma peça a menos, então ele se beneficia dos bônus de set completo *mais cedo* do que outras classes em servidores que contam 4 peças.
- Opções Excellent e Ancient que sairiam em um elmo precisam ser encontradas em outro lugar — geralmente na arma e no pingente.
Não compre um elmo “para depois”. Não existe nível, mudança de classe ou item de evento que libere o slot de elmo para um Magic Gladiator. É um `0` fixo na tabela de itens em todos os estágios, incluindo o Imperial.

## Todas as Skills do Magic Gladiator – Nível, Custo, Alcance e Função

Retirado diretamente da tabela de skills do servidor (arquivos da Season 21), na ordem em que são desbloqueadas: todas as skills que a linha do Magic Gladiator pode aprender da criação até a 5ª classe, e para que servem. Lv é o nível do personagem, Req é o requisito de status, AG é o custo de gauge de habilidade, Alcance em tiles, CD é o cooldown (duração do buff entre parênteses). Skills utilitárias compartilhadas (Stun, Swell Mana, Invisibility, as magias de Crywolf) e as skills da master tree não são repetidas aqui.

| Skill | Classe | Lv | Req | Dmg | Mana | AG | Alcance | CD | Aprendida com | O que significa na prática |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Cyclone | Magic Gladiator | — | — | — | 9 | — | 2 | — | Skill de arma | Buff / utilidade, alcance 2. |
| Defense | Magic Gladiator | — | — | — | 30 | — | próprio | — | Scroll of Defense | Buff pessoal. |
| Falling Slash | Magic Gladiator | — | — | — | 9 | — | 3 | — | Skill de arma | Buff / utilidade, alcance 3. |
| Lunge | Magic Gladiator | — | — | — | 9 | — | 2 | — | Skill de arma | Buff / utilidade, alcance 2. |
| Mana Rays | Magic Gladiator | — | — | 85 | 130 | 7 | 6 | — | Início | 85 de dano base por 130 de mana. |
| Power Slash | Magic Gladiator | — | — | — | 15 | — | 5 | — | Skill de arma | Buff / utilitário, alcance 5. |
| Slash | Magic Gladiator | — | — | — | 10 | — | 2 | — | Skill de arma | Buff / utilidade, alcance 2. |
| Spiral Slash | Magic Gladiator | — | — | 75 | 20 | 15 | 5 | — | Início | 75 de dano base por 20 de mana. |
| Twisting Slash | Magic Gladiator | — | — | — | 10 | 10 | 2 | — | Orb of Twisting Slash | Buff / utilidade, alcance 2. |
| Uppercut | Magic Gladiator | — | — | — | 8 | — | 2 | — | Skill de arma | Buff / utilidade, alcance 2. |
| Fire Slash | Magic Gladiator | — | STR 596 | 80 | 17 | 12 | 3 | — | Orb of Fire Slash | 80 de dano base por 17 de mana. |
| Fire Ball | Magic Gladiator | 5 | ENE 40 | 8 | 3 | — | 6 | — | Scroll of Fire Ball | 8 de dano base por 3 de mana. |
| Power Wave | Magic Gladiator | 9 | ENE 56 | 14 | 5 | — | 6 | — | Scroll of Power Wave | 14 de dano base por 5 de mana. |
| Lightning | Magic Gladiator | 13 | ENE 72 | 17 | 15 | — | 6 | — | Lightning Orb | 17 de dano base por 15 de mana. |
| Meteorite | Magic Gladiator | 21 | ENE 104 | 21 | 12 | — | 6 | — | Scroll of Meteorite | 21 de dano base por 12 de mana. |
| Ice | Magic Gladiator | 25 | ENE 120 | 10 | 38 | — | 6 | — | Scroll of Ice | 10 de dano base por 38 de mana. |
| Poison | Magic Gladiator | 30 | ENE 140 | 12 | 42 | — | 6 | — | Scroll of Poison | 12 de dano base por 42 de mana. |
| Flame | Magic Gladiator | 35 | ENE 160 | 25 | 50 | — | 6 | — | Scroll of Flame | 25 de dano base por 50 de mana. |
| Twister | Magic Gladiator | 40 | ENE 180 | 35 | 60 | — | 6 | — | Scroll of Twister | 35 de dano base por 60 de mana. |
| Blessing of Experience | Magic Gladiator | 50 | — | — | 5 | — | 8 | — | Orb de skill / scroll / quest | Buff de experiência em party; quase de graça para manter ativo. |
| Evil Spirit | Magic Gladiator | 50 | ENE 220 | 45 | 90 | — | 6 | — | Scroll of Evil Spirit | 45 de dano base por 90 de mana. |
| Hellfire | Magic Gladiator | 60 | ENE 260 | 120 | 160 | — | 3 | — | Scroll of Hellfire | 120 de dano base por 160 de mana. |
| Aqua Beam | Magic Gladiator | 74 | ENE 345 | 80 | 140 | — | 6 | — | Scroll of Aqua Beam | 80 de dano base por 140 de mana. |
| Cometfall | Magic Gladiator | 80 | ENE 500 | 70 | 150 | — | 6 | — | Scroll of Cometfall | 70 de dano base por 150 de mana. |
| Inferno | Magic Gladiator | 88 | ENE 724 | 100 | 200 | — | 4 | — | Scroll of Inferno | Precisa de 724 de Energy. Somente para build de cajado. |
| Flame Strike | Magic Gladiator | 100 | — | 140 | 20 | 25 | 3 | — | Crystal of Flame Strike | 20 de mana, mas 25 de AG — quem limita é a stamina, não a mana. |
| Plasma Storm | Magic Gladiator | 110 | — | 60 | 50 | 20 | 6 | 1.5 s | Orb de skill / scroll / quest | O AoE da classe base. |
| Gigantic Storm | Magic Gladiator | 220 | ENE 1,058 | 40 | 50 | 3 | 6 | — | Scroll of Gigantic Storm | Só 3 de AG. É o AoE sustentado mais barato que ele tem. AoE de 3 AG — substitui o Plasma Storm para farm. |
| Archangel's will | Magic Gladiator | — | — | — | 100 | 150 | próprio | 90 s (30 min) | Skill de item | Buff próprio de 30 minutos com recast de 90 segundos — use antes de sair da cidade. |
| Crusher Charge | Duel Master | 120 | STR 900 | — | 21 | 17 | próprio | — | Crusher Charge Orb | Buff pessoal. |
| Spiral Charge | Duel Master | 120 | STR 900 | — | 21 | 17 | próprio | — | Spiral Charge Orb | Buff pessoal. |
| Elemental Charge | Duel Master | 120 | ENE 1,073 | — | 65 | 20 | próprio | — | Elemental Charge Scroll | É o que liga a classe. Escolha uma charge. |
| Chaos Blade | Duel Master | 160 | STR 900 | 350 | 19 | 14 | 3 | — | Chaos Blade Orb | A skill ativa de maior dano. Alcance corpo a corpo. 900 de STR. |
| Fire Blood | Duel Master | 160 | STR 900 | 330 | 19 | 14 | 3 | — | Orb of Fire Blood | Variante de fogo do Chaos Blade, mesmo custo. |
| Ice Blood | Duel Master | 160 | STR 900 | 330 | 19 | 14 | 3 | — | Orb of Ice Blood | Variante de gelo. Mesmo custo de novo. |
| Dark Blast | Duel Master | 160 | ENE 1,073 | 120 | 92 | 17 | 7 | — | Scroll of Dark Blast | O maior alcance que a classe tem. |
| Meteor Strike | Duel Master | 160 | ENE 1,073 | 120 | 92 | 17 | 7 | — | Scroll of Meteor Strike | Mesmo alcance e custo do Dark Blast. |
| Havok Spear | Duel Master | 160 | ENE 1,326 | 150 | 92 | 10 | 6 | — | Havok Spear Scroll | À distância. Quase 5× mais mana. 1,326 de ENE. |
| Chaos Blade of Saturation | 5ª classe | 160 | STR 900 | 350 | 19 | 14 | 3 | — | Mudança para 5ª classe | Versão aprimorada de 5ª classe do Chaos Blade. |
| Havok Spear of Wrath | 5ª classe | 160 | ENE 1,326 | 150 | 92 | 10 | 6 | — | Mudança para 5ª classe | 150 de dano base por 92 de mana. |

Uma rotação que realmente funciona — e os requisitos de status por trás dela. Abra com Blood Storm, depois preencha o tempo de recarga de cinco segundos com Chaos Blade: com 19 de mana contra os 92 do Havok Spear, é quase cinco vezes mais barato para mais dano. Mas repare no que cada um custa em status — Chaos Blade precisa de 900 de Strength e Havok Spear precisa de 1,326 de Energy, o segundo maior requisito de Energy do jogo. Esse é o real motivo pelo qual a build física de duas mãos usa o Chaos Blade e a build de cajado usa o Havok Spear: na prática, você só vai conseguir atingir um desses dois números. Deixe o Gigantic Storm (3 AG) fazer o trabalho de AoE sustentado e guarde o Earth Prison para um alvo que valha os 180 de mana.

## As Três Charges – O Que o Torna um Duel Master

Na quest de 3ª classe, o Magic Gladiator ganha três auto-buffs que nenhuma outra classe tem. Cada um dura 600 segundos (10 minutos) e são mutuamente exclusivos — usar um substitui o outro. Escolher entre eles *é* a build do Duel Master.

| Charge | Nível | Mana | AG | Duração | Para que serve |
| --- | --- | --- | --- | --- | --- |
| Spiral Charge | 120 | 21 | 17 | 600s | A mais barata de manter ativa. Padrão para farm. |
| Crusher Charge | 120 | 21 | 17 | 600s | Mesmo custo do Spiral. A escolha para dano físico. |
| Elemental Charge | 120 | 65 | 20 | 600s | Três vezes mais mana. Só compensa na build de Pentagram / elemental. |

A master tree então dá a cada charge um Strengthener (20 pontos) e uma Mastery (10 pontos, que exige 10 pontos já gastos no Strengthener). Seis dos seus master points vão para a charge que você escolher — então escolha uma vez e comprometa-se. Elemental Charge é uma armadilha para um personagem recém-criado. Com 65 de mana contra os 21 do Spiral, e com a Mastery travada atrás de 10 pontos no Strengthener, ela só supera as outras quando seu Pentagram e Errtels já estiverem montados. Até lá, use o Spiral Charge.

## Master Skill Tree do Magic Gladiator

A árvore de habilidades mestre no jogo com seus três ramos: Solidity, Fighting Spirit e Ultimatum. A janela do personagem mostra ATK Power e Magic DMG – ele usa os dois. Captura de um servidor Season 21.

A árvore do Duel Master tem 77 nós. A maioria tem limite de 20 pontos; os nós de Mastery têm limite de 10 e exigem 10 pontos já investidos no nó pai. Agrupados pelo que realmente fazem:

### Especialização de arma — a escolha que define sua build

Esse bloco é exclusivo do Magic Gladiator, porque ele é a única classe que pode realmente ir para os dois lados:

| Nó | Pontos máximos | Requer |
| --- | --- | --- |
| One-handed Sword Strengthener | 20 | – |
| One-handed Sword Mastery | 10 | 10 pts no Strengthener |
| Two-handed Sword Strengthener | 20 | – |
| Two-handed Sword Mastery | 10 | 10 pts no Strengthener |
| One-handed Staff Strengthener | 20 | – |
| One-handed Staff Mastery | 10 | 10 pts no Strengthener |
| Two-handed Staff Strengthener | 20 | – |
| Two-handed Staff Mastery | 10 | 10 pts no Strengthener |

### Reforçadores de skills

Cyclone, Lightning, Twisting Slash, Power Slash, Flame, Blast, Fire Slash, Evil Spirit, Gigantic Storm, Blood Storm e Earth Prison recebem cada um um Strengthener de 20 pontos. Fire Slash e as três linhas de Charge também ganham nós de Mastery de 10 pontos.

### Sobrevivência

Durability Reduction (três estágios encadeados), Defense Increase, Defense Success Rate, Steel Armor, Shield Block, Weapon Block, Protection Shield, Vengeance, Armor Set Bonus Increase, Maximum Life, Max HP Boost, Maximum SD e SD Recovery Speed.

### Ataque e utilidade

Minimum and Maximum Attack Power, Minimum and Maximum Wizardry, Attack Rate, Attack Success Rate, taxa de dano crítico, taxa de dano excellent, taxa de dano duplo, chance de ignorar defesa, Absorb Life, SD Absorption, Mana Reduction, e os quatro nós de status (Strength, Agility, Stamina, Energy). Minimum *e* Maximum Wizardry Increase aparecem os dois na árvore dele. Nenhuma outra classe capaz de lutar corpo a corpo tem escalonamento de wizardry na master tree. Essa é a prova mecânica de que a build de cajado é intencional, não só um recurso extra.

## 4ª Master Skill Tree do Magic Gladiator (Season 20+)

A janela da 4ª árvore. A passiva de debuff dele é “Increase DMG / Magic” – aumenta os dois tipos de dano. Captura de um servidor Season 21.

A 4ª skill tree da Season 20 substituiu a antiga master tree passiva por ramos específicos de skill. O Magic Gladiator tem 8 ramos contendo 8 Enhancement Skills — Fire Blood, Ice Blood, Fire Slash Mastery, Chaos Blade, Dark Blast, Gigantic Storm Strengthener, Evil Spirit Strengthener, Havok Spear — cada um construído em torno de uma *Enhancement Skill* (uma versão melhorada da skill base) com *link nodes* que a modificam, um *debuff proc* (um círculo mágico que aparece ao acertar) e passivas que aprimoram o debuff. O Grupo 9 reúne as finishing skills compartilhadas Poison Storm, Frozen Slayer, Bloodying Hit. Os pontos vêm dos master levels; cada nó mostra seu limite e o que precisa estar desbloqueado antes. O texto é o tooltip do cliente, com o valor por ponto mostrado como N.

### Ramo 1 – Fire Blood

| Nó | Tipo | Máx | Requisitos | Efeito |
| --- | --- | --- | --- | --- |
| Fire Blood Enhancement Skill | Enhancement Skill | 20 | Fire Blood (aprendida) | Aumenta o DMG de Fire Blood em N. |
| DMG Count +1 | Nó de ligação | 15 | 15 pts no ramo | Ataques da skill conectada adicionam 1 de DMG de skill. |
| Increase Additional DMG Rate | Nó de ligação | 20 | — | Ataques da skill conectada aumentam a Additional DMG Rate em N%. |
| Increase Attack Speed | Nó de ligação | 10 | — | Aumenta a velocidade de ataque da skill conectada em N. |
| Adiciona Dano em Área (Splash) | Nó de ligação | 10 | 10 pts no ramo | Adiciona dano em área (splash) às habilidades conectadas. |
| Increase Skill DMG | Nó de ligação | 20 | — | Ataques da skill conectada aumentam o DMG da skill em N. |
| Weapon DMG Increase | Nó de ligação | 20 | — | Aumenta o DMG (Máx/Mín) da arma equipada em N%. |
| Increase chance to create Bleeding Magic Circle | Proc de debuff | 20 | — | Ao atacar com a skill, N% de chance de criar um campo mágico Bleeding. (O campo mágico dura 10 segundos/Cooldown de 20 segundos) Aplica o efeito Bleed (dano adicional) em até 7 alvos. |
| Aumenta a chance de criar Poison Magic Circles | Proc de debuff | 20 | — | Ao atacar com a habilidade, há N% de chance de criar um campo mágico de Poisoning. (O campo mágico dura 10 segundos/Recarga de 20 segundos) Aplica o efeito de Poison (dano ao longo do tempo) em até 7 alvos. |
| Bleeding Damage Enhancement | Passiva | 30 | Increase chance to create Bleeding Magic Circle 10 pts | Aumenta o DMG de sangramento do debuff Bleeding em N. |
| Aumenta a quantidade de alvos do debuff Hemorrhage | Passiva | 20 | Increase chance to create Bleeding Magic Circle 10 pts | Aumenta em N a quantidade de alvos afetados pelo debuff dentro do campo mágico de Bleeding. |
| Aumenta a Taxa de Sucesso do Debuff Hemorrhage | Passiva | 30 | Increase chance to create Bleeding Magic Circle 10 pts | Aumenta em N a chance de sucesso de aplicar o debuff Bleeding. |
| Aumenta o alcance do debuff Hemorrhage | Passiva | 20 | Increase chance to create Bleeding Magic Circle 10 pts | Aumenta em N a área de efeito (AOE) do campo mágico de Bleeding. |
| Aumenta a chance de evoluir para o Hemorrhage Magic Circle | Passiva | 10 | Increase chance to create Bleeding Magic Circle 10 pts | Alvos com Bleeding recebem, a cada segundo, uma chance de sucesso do debuff Severe Bleeding, que aplica os efeitos de Severe Bleeding. O dano de Bleeding é x2 quando o alvo está afetado por Severe Bleeding. |
| Aumento de Dano de Hemorrhage | Passiva | 30 | Aumenta a chance de evoluir para o Hemorrhage Magic Circle 10 pts | Aumenta em N o dano de sangramento (bleeding) do debuff Hemorrhage. |
| Aumenta a quantidade de alvos do debuff Hemorrhage | Passiva | 20 | Aumenta a chance de evoluir para o Hemorrhage Magic Circle 10 pts | Aumenta em N a quantidade de alvos afetados pelo campo mágico de Severe Bleeding. |
| Aumenta a Taxa de Sucesso do Debuff Hemorrhage | Passiva | 30 | Aumenta a chance de evoluir para o Hemorrhage Magic Circle 10 pts | Aumenta em N a chance de sucesso de aplicar o debuff Severe Bleeding. |
| Aumenta a Duração do Bleeding Magic Circle | Passiva | 10 | Aumenta a chance de evoluir para o Hemorrhage Magic Circle 10 pts | Aumenta em N segundo(s) a duração do debuff Bleeding. |
| Aprimoramento de Dano de Poison | Passiva | 30 | Aumenta a chance de criar Poison Magic Circles 10 pts | Aumenta em N o dano ao longo do tempo (DoT) de veneno de Poisoning. |
| Aumenta a quantidade de alvos do debuff Poison | Passiva | 20 | Aumenta a chance de criar Poison Magic Circles 10 pts | Aumenta em N a quantidade de alvos afetados pelo debuff dentro do campo mágico de Poisoning. |
| Aumenta a Taxa de Sucesso do Debuff Poison | Passiva | 30 | Aumenta a chance de criar Poison Magic Circles 10 pts | Aumenta em N a chance de sucesso de aplicar o debuff Poisoning. |
| Aumenta o alcance do debuff Poison | Passiva | 20 | Aumenta a chance de criar Poison Magic Circles 10 pts | Aumenta em N a área de efeito (AOE) do campo mágico de Poisoning. |
| Aumenta a chance de evoluir para o Addiction Magic Circle | Passiva | 10 | Aumenta a chance de criar Poison Magic Circles 10 pts | Alvos envenenados recebem, a cada segundo, uma chance de sucesso do debuff Toxic, que aplica os efeitos de Toxic. O dano de Poison é x2 quando o alvo está afetado por Toxic. |
| Aumento de Dano de Addiction | Passiva | 30 | Aumenta a chance de evoluir para o Addiction Magic Circle 10 pts | Aumenta em N o dano ao longo do tempo (DoT) de veneno de Deadly Poison. |
| Aumenta a quantidade de alvos do debuff Poison | Passiva | 20 | Aumenta a chance de evoluir para o Addiction Magic Circle 10 pts | Aumenta em N a quantidade de alvos afetados pelo debuff dentro do campo mágico de Toxic. |
| Aumenta a Taxa de Sucesso do Debuff Poison | Passiva | 30 | Aumenta a chance de evoluir para o Addiction Magic Circle 10 pts | Aumenta em N a chance de sucesso de aplicar o debuff Toxic. |
| Aumenta a Duração do Poison Magic Circle | Passiva | 10 | Aumenta a chance de evoluir para o Addiction Magic Circle 10 pts | Aumenta em N segundo(s) a duração de Poisoning. |
| Chance adicional de evoluir para o Hemorrhage Magic Circle | Passiva | 20 | Increase chance to create Bleeding Magic Circle 10 pts | A chance de criar o campo mágico de Bleeding é aumentada em mais N%. |
| Aprimoramento Adicional do Efeito de Hemorrhage | Passiva | 30 | Aumento de Dano de Hemorrhage 10 pts | Aumenta adicionalmente em N o dano de sangramento do debuff Hemorrhage. |
| Aumento da quantidade de alvos do debuff Hemorrhage / Hemorrhage | Passiva | 20 | Aumenta a quantidade de alvos do debuff Hemorrhage 10 pts, Aumenta a quantidade de alvos do debuff Hemorrhage 10 pts | Aumenta em N a quantidade de alvos afetados pelo debuff dentro do campo mágico de Bleeding/Severe Bleeding. |
| Aumenta a Taxa de Sucesso do Debuff Hemorrhage | Passiva | 30 | Aumenta a Taxa de Sucesso do Debuff Hemorrhage 10 pts | Aumenta adicionalmente em N a chance de sucesso de aplicar o debuff Bleeding. |
| Aumenta a Taxa de Sucesso do Debuff Hemorrhage | Passiva | 30 | Aumenta a Taxa de Sucesso do Debuff Hemorrhage 10 pts | Aumenta adicionalmente em N a chance de sucesso de aplicar o debuff Severe Bleeding. |
| Chance adicional de evoluir para Poison Magic Circles | Passiva | 20 | Aumenta a chance de criar Poison Magic Circles 10 pts | A chance de criar o campo mágico de Poisoning é aumentada em mais N%. |
| Aprimoramento Adicional de Dano de Addiction | Passiva | 30 | Aumento de Dano de Addiction 10 pts | Aumenta adicionalmente em N o dano ao longo do tempo (DoT) de veneno do debuff Deadly Poison. |
| Aumento da quantidade de alvos do debuff Poison / Poison | Passiva | 20 | Aumenta a quantidade de alvos do debuff Poison 10 pts, Aumenta a quantidade de alvos do debuff Poison 10 pts | Aumenta em N a quantidade de alvos afetados pelo debuff dentro do campo mágico de Poisoning/Toxic. |
| Aumenta a Taxa de Sucesso do Debuff Poison | Passiva | 30 | Aumenta a Taxa de Sucesso do Debuff Poison 10 pts | Aumenta adicionalmente em N a chance de sucesso de aplicar o debuff Poisoning. |
| Aumenta a Taxa de Sucesso do Debuff Poison | Passiva | 30 | Aumenta a Taxa de Sucesso do Debuff Poison 10 pts | Aumenta adicionalmente em N a chance de sucesso de aplicar o debuff Toxic. |

### Ramo 2 – Ice Blood

| Nó | Tipo | Máx | Requisitos | Efeito |
| --- | --- | --- | --- | --- |
| Ice Blood Enhancement Skill | Enhancement Skill | 20 | Ice Blood (aprendida) | Aumenta o DMG de Ice Blood em N. |
| DMG Count +1 | Nó de ligação | 15 | 15 pts no ramo | Ataques da skill conectada adicionam 1 de DMG de skill. |
| Increase Additional DMG Rate | Nó de ligação | 20 | — | Ataques da skill conectada aumentam a Additional DMG Rate em N%. |
| Increase Attack Speed | Nó de ligação | 10 | — | Aumenta a velocidade de ataque da skill conectada em N. |
| Adiciona Dano em Área (Splash) | Nó de ligação | 10 | 10 pts no ramo | Adiciona dano em área (splash) às habilidades conectadas. |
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

### Ramo 3 – Fire Slash Mastery

| Nó | Tipo | Máx | Requisitos | Efeito |
| --- | --- | --- | --- | --- |
| Fire Slash Enhancement Skill | Enhancement Skill | 20 | Fire Slash Mastery 10 pts | Aumenta o DMG de Fire Slash em N. |
| DMG Count +1 | Nó de ligação | 15 | 15 pts no ramo | Ataques da skill conectada adicionam 1 de DMG de skill. |
| Increase Additional DMG Rate | Nó de ligação | 20 | — | Ataques da skill conectada aumentam a Additional DMG Rate em N%. |
| Increase Attack Speed | Nó de ligação | 10 | — | Aumenta a velocidade de ataque da skill conectada em N. |
| Adiciona Dano em Área (Splash) | Nó de ligação | 10 | 10 pts no ramo | Adiciona dano em área (splash) às habilidades conectadas. |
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

### Ramo 4 – Chaos Blade

| Nó | Tipo | Máx | Requisitos | Efeito |
| --- | --- | --- | --- | --- |
| Chaos Blade Enhancement Skill | Enhancement Skill | 20 | Chaos Blade (aprendida) | Aumenta o DMG de Chaos Blade em N. |
| DMG Count +1 | Nó de ligação | 15 | 15 pts no ramo | Ataques da skill conectada adicionam 1 de DMG de skill. |
| Increase Additional DMG Rate | Nó de ligação | 20 | — | Ataques da skill conectada aumentam a Additional DMG Rate em N%. |
| Increase Attack Speed | Nó de ligação | 10 | — | Aumenta a velocidade de ataque da skill conectada em N. |
| Adiciona Dano em Área (Splash) | Nó de ligação | 10 | 10 pts no ramo | Adiciona dano em área (splash) às habilidades conectadas. |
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

### Ramo 5 – Dark Blast

| Nó | Tipo | Máx | Requisitos | Efeito |
| --- | --- | --- | --- | --- |
| Dark Blast Enhancement Skill | Enhancement Skill | 20 | Dark Blast (aprendida) | Aumenta o DMG de Dark Blast em N. |
| DMG Count +1 | Nó de ligação | 15 | 15 pts no ramo | Ataques da skill conectada adicionam 1 de DMG de skill. |
| Increase Additional DMG Rate | Nó de ligação | 20 | — | Ataques da skill conectada aumentam a Additional DMG Rate em N%. |
| Aumenta o Alcance da Skill | Nó de ligação | 10 | 10 pts no ramo | O alcance de ataque da skill conectada aumenta em N tile(s). |
| Adiciona Dano em Área (Splash) | Nó de ligação | 10 | 10 pts no ramo | Adiciona dano em área (splash) às habilidades conectadas. |
| Increase Skill DMG | Nó de ligação | 20 | — | Ataques da skill conectada aumentam o DMG da skill em N. |
| Weapon Magic DMG Increase | Nó de ligação | 20 | — | Aumenta o DMG Mágico da arma em N% ao atacar com uma skill encadeada. |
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

### Ramo 6 – Gigantic Storm Strengthener

| Nó | Tipo | Máx | Requisitos | Efeito |
| --- | --- | --- | --- | --- |
| Gigantic Storm Enhancement Skill | Enhancement Skill | 20 | Gigantic Storm Strengthener 10 pts | Aumenta o DMG de Gigantic Storm em N. |
| DMG Count +1 | Nó de ligação | 15 | 15 pts no ramo | Ataques da skill conectada adicionam 1 de DMG de skill. |
| Increase Additional DMG Rate | Nó de ligação | 20 | — | Ataques da skill conectada aumentam a Additional DMG Rate em N%. |
| Aumenta o Alcance | Nó de ligação | 10 | 10 pts no ramo | Aumenta em N tile(s) o alcance de ataque da habilidade conectada. |
| Adiciona Dano em Área (Splash) | Nó de ligação | 10 | 10 pts no ramo | Adiciona dano em área (splash) às habilidades conectadas. |
| Increase Skill DMG | Nó de ligação | 20 | — | Ataques da skill conectada aumentam o DMG da skill em N. |
| Weapon Magic DMG Increase | Nó de ligação | 20 | — | Aumenta o DMG Mágico da arma em N% ao atacar com uma skill encadeada. |
| Increase chance to create Bleeding Magic Circle | Proc de debuff | 20 | — | Ao atacar com a skill, N% de chance de criar um campo mágico Bleeding. (O campo mágico dura 10 segundos/Cooldown de 20 segundos) Aplica o efeito Bleed (dano adicional) em até 7 alvos. |
| Aumenta a chance de criar Poison Magic Circles | Proc de debuff | 20 | — | Ao atacar com a habilidade, há N% de chance de criar um campo mágico de Poisoning. (O campo mágico dura 10 segundos/Recarga de 20 segundos) Aplica o efeito de Poison (dano ao longo do tempo) em até 7 alvos. |
| Bleeding Damage Enhancement | Passiva | 30 | Increase chance to create Bleeding Magic Circle 10 pts | Aumenta o DMG de sangramento do debuff Bleeding em N. |
| Aumenta a quantidade de alvos do debuff Hemorrhage | Passiva | 20 | Increase chance to create Bleeding Magic Circle 10 pts | Aumenta em N a quantidade de alvos afetados pelo debuff dentro do campo mágico de Bleeding. |
| Aumenta a Taxa de Sucesso do Debuff Hemorrhage | Passiva | 30 | Increase chance to create Bleeding Magic Circle 10 pts | Aumenta em N a chance de sucesso de aplicar o debuff Bleeding. |
| Aumenta o alcance do debuff Hemorrhage | Passiva | 20 | Increase chance to create Bleeding Magic Circle 10 pts | Aumenta em N a área de efeito (AOE) do campo mágico de Bleeding. |
| Aumenta a chance de evoluir para o Hemorrhage Magic Circle | Passiva | 10 | Increase chance to create Bleeding Magic Circle 10 pts | Alvos com Bleeding recebem, a cada segundo, uma chance de sucesso do debuff Severe Bleeding, que aplica os efeitos de Severe Bleeding. O dano de Bleeding é x2 quando o alvo está afetado por Severe Bleeding. |
| Aumento de Dano de Hemorrhage | Passiva | 30 | Aumenta a chance de evoluir para o Hemorrhage Magic Circle 10 pts | Aumenta em N o dano de sangramento (bleeding) do debuff Hemorrhage. |
| Aumenta a quantidade de alvos do debuff Hemorrhage | Passiva | 20 | Aumenta a chance de evoluir para o Hemorrhage Magic Circle 10 pts | Aumenta em N a quantidade de alvos afetados pelo campo mágico de Severe Bleeding. |
| Aumenta a Taxa de Sucesso do Debuff Hemorrhage | Passiva | 30 | Aumenta a chance de evoluir para o Hemorrhage Magic Circle 10 pts | Aumenta em N a chance de sucesso de aplicar o debuff Severe Bleeding. |
| Aumenta a Duração do Bleeding Magic Circle | Passiva | 10 | Aumenta a chance de evoluir para o Hemorrhage Magic Circle 10 pts | Aumenta em N segundo(s) a duração do debuff Bleeding. |
| Aprimoramento de Dano de Poison | Passiva | 30 | Aumenta a chance de criar Poison Magic Circles 10 pts | Aumenta em N o dano ao longo do tempo (DoT) de veneno de Poisoning. |
| Aumenta a quantidade de alvos do debuff Poison | Passiva | 20 | Aumenta a chance de criar Poison Magic Circles 10 pts | Aumenta em N a quantidade de alvos afetados pelo debuff dentro do campo mágico de Poisoning. |
| Aumenta a Taxa de Sucesso do Debuff Poison | Passiva | 30 | Aumenta a chance de criar Poison Magic Circles 10 pts | Aumenta em N a chance de sucesso de aplicar o debuff Poisoning. |
| Aumenta o alcance do debuff Poison | Passiva | 20 | Aumenta a chance de criar Poison Magic Circles 10 pts | Aumenta em N a área de efeito (AOE) do campo mágico de Poisoning. |
| Aumenta a chance de evoluir para o Addiction Magic Circle | Passiva | 10 | Aumenta a chance de criar Poison Magic Circles 10 pts | Alvos envenenados recebem, a cada segundo, uma chance de sucesso do debuff Toxic, que aplica os efeitos de Toxic. O dano de Poison é x2 quando o alvo está afetado por Toxic. |
| Aumento de Dano de Addiction | Passiva | 30 | Aumenta a chance de evoluir para o Addiction Magic Circle 10 pts | Aumenta em N o dano ao longo do tempo (DoT) de veneno de Deadly Poison. |
| Aumenta a quantidade de alvos do debuff Poison | Passiva | 20 | Aumenta a chance de evoluir para o Addiction Magic Circle 10 pts | Aumenta em N a quantidade de alvos afetados pelo debuff dentro do campo mágico de Toxic. |
| Aumenta a Taxa de Sucesso do Debuff Poison | Passiva | 30 | Aumenta a chance de evoluir para o Addiction Magic Circle 10 pts | Aumenta em N a chance de sucesso de aplicar o debuff Toxic. |
| Aumenta a Duração do Poison Magic Circle | Passiva | 10 | Aumenta a chance de evoluir para o Addiction Magic Circle 10 pts | Aumenta em N segundo(s) a duração de Poisoning. |
| Chance adicional de evoluir para o Hemorrhage Magic Circle | Passiva | 20 | Increase chance to create Bleeding Magic Circle 10 pts | A chance de criar o campo mágico de Bleeding é aumentada em mais N%. |
| Aprimoramento Adicional do Efeito de Hemorrhage | Passiva | 30 | Aumento de Dano de Hemorrhage 10 pts | Aumenta adicionalmente em N o dano de sangramento do debuff Hemorrhage. |
| Aumento da quantidade de alvos do debuff Hemorrhage / Hemorrhage | Passiva | 20 | Aumenta a quantidade de alvos do debuff Hemorrhage 10 pts, Aumenta a quantidade de alvos do debuff Hemorrhage 10 pts | Aumenta em N a quantidade de alvos afetados pelo debuff dentro do campo mágico de Bleeding/Severe Bleeding. |
| Aumenta a Taxa de Sucesso do Debuff Hemorrhage | Passiva | 30 | Aumenta a Taxa de Sucesso do Debuff Hemorrhage 10 pts | Aumenta adicionalmente em N a chance de sucesso de aplicar o debuff Bleeding. |
| Aumenta a Taxa de Sucesso do Debuff Hemorrhage | Passiva | 30 | Aumenta a Taxa de Sucesso do Debuff Hemorrhage 10 pts | Aumenta adicionalmente em N a chance de sucesso de aplicar o debuff Severe Bleeding. |
| Chance adicional de evoluir para Poison Magic Circles | Passiva | 20 | Aumenta a chance de criar Poison Magic Circles 10 pts | A chance de criar o campo mágico de Poisoning é aumentada em mais N%. |
| Aprimoramento Adicional de Dano de Addiction | Passiva | 30 | Aumento de Dano de Addiction 10 pts | Aumenta adicionalmente em N o dano ao longo do tempo (DoT) de veneno do debuff Deadly Poison. |
| Aumento da quantidade de alvos do debuff Poison / Poison | Passiva | 20 | Aumenta a quantidade de alvos do debuff Poison 10 pts, Aumenta a quantidade de alvos do debuff Poison 10 pts | Aumenta em N a quantidade de alvos afetados pelo debuff dentro do campo mágico de Poisoning/Toxic. |
| Aumenta a Taxa de Sucesso do Debuff Poison | Passiva | 30 | Aumenta a Taxa de Sucesso do Debuff Poison 10 pts | Aumenta adicionalmente em N a chance de sucesso de aplicar o debuff Poisoning. |
| Aumenta a Taxa de Sucesso do Debuff Poison | Passiva | 30 | Aumenta a Taxa de Sucesso do Debuff Poison 10 pts | Aumenta adicionalmente em N a chance de sucesso de aplicar o debuff Toxic. |

### Ramo 7 – Evil Spirit Strengthener

| Nó | Tipo | Máx | Requisitos | Efeito |
| --- | --- | --- | --- | --- |
| Evil Spirit Enhancement Skill | Enhancement Skill | 20 | Evil Spirit Strengthener 10 pts | Aumenta o DMG de Evil Spirit em N. |
| DMG Count +1 | Nó de ligação | 15 | 15 pts no ramo | Ataques da skill conectada adicionam 1 de DMG de skill. |
| Increase Additional DMG Rate | Nó de ligação | 20 | — | Ataques da skill conectada aumentam a Additional DMG Rate em N%. |
| Increase Attack Speed | Nó de ligação | 10 | — | Aumenta a velocidade de ataque da skill conectada em N. |
| Adiciona Dano em Área (Splash) | Nó de ligação | 10 | 10 pts no ramo | Adiciona dano em área (splash) às habilidades conectadas. |
| Increase Skill DMG | Nó de ligação | 20 | — | Ataques da skill conectada aumentam o DMG da skill em N. |
| Weapon Magic DMG Increase | Nó de ligação | 20 | — | Aumenta o DMG Mágico da arma em N% ao atacar com uma skill encadeada. |
| Aumenta a chance de criar Poison Magic Circles | Proc de debuff | 20 | — | Ao atacar com a habilidade, há N% de chance de criar um campo mágico de Poisoning. (O campo mágico dura 10 segundos/Recarga de 20 segundos) Aplica o efeito de Poison (dano ao longo do tempo) em até 7 alvos. |
| Increase chance to create Chilling Magic Circle | Proc de debuff | 20 | — | Ao atacar com a skill, N% de chance de criar um campo mágico Freezing. (O campo mágico dura 10 segundos/Cooldown de 20 segundos) Aplica o efeito Freeze (lentidão e redução de DEF) em até 7 alvos. |
| Aprimoramento de Dano de Poison | Passiva | 30 | Aumenta a chance de criar Poison Magic Circles 10 pts | Aumenta em N o dano ao longo do tempo (DoT) de veneno de Poisoning. |
| Aumenta a quantidade de alvos do debuff Poison | Passiva | 20 | Aumenta a chance de criar Poison Magic Circles 10 pts | Aumenta em N a quantidade de alvos afetados pelo debuff dentro do campo mágico de Poisoning. |
| Aumenta a Taxa de Sucesso do Debuff Poison | Passiva | 30 | Aumenta a chance de criar Poison Magic Circles 10 pts | Aumenta em N a chance de sucesso de aplicar o debuff Poisoning. |
| Aumenta o alcance do debuff Poison | Passiva | 20 | Aumenta a chance de criar Poison Magic Circles 10 pts | Aumenta em N a área de efeito (AOE) do campo mágico de Poisoning. |
| Aumenta a chance de evoluir para o Addiction Magic Circle | Passiva | 10 | Aumenta a chance de criar Poison Magic Circles 10 pts | Alvos envenenados recebem, a cada segundo, uma chance de sucesso do debuff Toxic, que aplica os efeitos de Toxic. O dano de Poison é x2 quando o alvo está afetado por Toxic. |
| Aumento de Dano de Addiction | Passiva | 30 | Aumenta a chance de evoluir para o Addiction Magic Circle 10 pts | Aumenta em N o dano ao longo do tempo (DoT) de veneno de Deadly Poison. |
| Aumenta a quantidade de alvos do debuff Poison | Passiva | 20 | Aumenta a chance de evoluir para o Addiction Magic Circle 10 pts | Aumenta em N a quantidade de alvos afetados pelo debuff dentro do campo mágico de Toxic. |
| Aumenta a Taxa de Sucesso do Debuff Poison | Passiva | 30 | Aumenta a chance de evoluir para o Addiction Magic Circle 10 pts | Aumenta em N a chance de sucesso de aplicar o debuff Toxic. |
| Aumenta a Duração do Poison Magic Circle | Passiva | 10 | Aumenta a chance de evoluir para o Addiction Magic Circle 10 pts | Aumenta em N segundo(s) a duração de Poisoning. |
| Chilling Effect Enhancement | Passiva | 30 | Increase chance to create Chilling Magic Circle 10 pts | Aumenta o efeito de redução de DEF do debuff Chilling em N. |
| Increase Freezing debuff target count | Passiva | 20 | Increase chance to create Chilling Magic Circle 10 pts | Aumenta em N o número de alvos afetados pelo debuff dentro do campo mágico Freezing |
| Increase Freezing Debuff Success Rate | Passiva | 30 | Increase chance to create Chilling Magic Circle 10 pts | Aumenta em N a chance de sucesso ao aplicar o debuff Freeze. |
| Increase Freezing debuff range | Passiva | 20 | Increase chance to create Chilling Magic Circle 10 pts | Aumenta a AOE do campo mágico Freezing em N. |
| Increase chance to enhance to Freezing Magic Circle | Passiva | 10 | Increase chance to create Chilling Magic Circle 10 pts | Alvos Frozen recebem uma chance de sucesso do debuff Frostbite a cada segundo, que aplica os efeitos de Frostbite. A velocidade de ataque é reduzida quando afetado por Frostbite. |
| Freezing Damage Increase | Passiva | 30 | Increase chance to enhance to Freezing Magic Circle 10 pts | Aumenta em N% o efeito de redução de velocidade de ataque do debuff Frostbite. |
| Increase Freezing debuff target count | Passiva | 20 | Increase chance to enhance to Freezing Magic Circle 10 pts | Aumenta em N o número de alvos afetados pelo debuff dentro do campo mágico Frostbite. |
| Increase Freezing Debuff Success Rate | Passiva | 30 | Increase chance to enhance to Freezing Magic Circle 10 pts | Aumenta em N a chance de sucesso ao aplicar o debuff Frostbite. |
| Increase Chilling Magic Circle Duration | Passiva | 10 | Increase chance to enhance to Freezing Magic Circle 10 pts | Aumenta a duração do debuff Chilling em N segundo(s). |
| Chance adicional de evoluir para Poison Magic Circles | Passiva | 20 | Aumenta a chance de criar Poison Magic Circles 10 pts | A chance de criar o campo mágico de Poisoning é aumentada em mais N%. |
| Aprimoramento Adicional de Dano de Addiction | Passiva | 30 | Aumento de Dano de Addiction 10 pts | Aumenta adicionalmente em N o dano ao longo do tempo (DoT) de veneno do debuff Deadly Poison. |
| Aumento da quantidade de alvos do debuff Poison / Poison | Passiva | 20 | Aumenta a quantidade de alvos do debuff Poison 10 pts, Aumenta a quantidade de alvos do debuff Poison 10 pts | Aumenta em N a quantidade de alvos afetados pelo debuff dentro do campo mágico de Poisoning/Toxic. |
| Aumenta a Taxa de Sucesso do Debuff Poison | Passiva | 30 | Aumenta a Taxa de Sucesso do Debuff Poison 10 pts | Aumenta adicionalmente em N a chance de sucesso de aplicar o debuff Poisoning. |
| Aumenta a Taxa de Sucesso do Debuff Poison | Passiva | 30 | Aumenta a Taxa de Sucesso do Debuff Poison 10 pts | Aumenta adicionalmente em N a chance de sucesso de aplicar o debuff Toxic. |
| Chance adicional de evoluir para o Freezing Magic Circle | Passiva | 20 | Increase chance to create Chilling Magic Circle 10 pts | A chance de criar o campo mágico de Freezing é aumentada em mais N%. |
| Aprimoramento Adicional do Efeito de Freezing | Passiva | 30 | Aumento de Dano de Freezing 10 pts | Aumenta adicionalmente em N% o efeito de redução de velocidade de ataque do debuff Frostbite. |
| Aumento da quantidade de alvos do debuff Freezing / Freezing | Passiva | 20 | Aumenta a quantidade de alvos do debuff Freezing 10 pts, Aumenta a quantidade de alvos do debuff Freezing 10 pts | Aumenta em N a quantidade de alvos afetados pelo debuff dentro do campo mágico de Freezing/Frostbite. |
| Increase Freezing Debuff Success Rate | Passiva | 30 | Aumenta a Taxa de Sucesso do Debuff Freezing 10 pts | Aumenta adicionalmente em N a chance de sucesso de aplicar o debuff Freeze. |
| Increase Freezing Debuff Success Rate | Passiva | 30 | Aumenta a Taxa de Sucesso do Debuff Freezing 10 pts | Aumenta adicionalmente em N a chance de sucesso de aplicar o debuff Frostbite. |

### Ramo 8 – Havok Spear

| Nó | Tipo | Máx | Requisitos | Efeito |
| --- | --- | --- | --- | --- |
| Havok Spear Enhancement Skill | Enhancement Skill | 20 | Havok Spear (aprendida) | Aumenta o DMG de Havok Spear em N. |
| DMG Count +1 | Nó de ligação | 15 | 15 pts no ramo | Ataques da skill conectada adicionam 1 de DMG de skill. |
| Increase Additional DMG Rate | Nó de ligação | 20 | — | Ataques da skill conectada aumentam a Additional DMG Rate em N%. |
| Increase Attack Speed | Nó de ligação | 10 | — | Aumenta a velocidade de ataque da skill conectada em N. |
| Increase Target | Nó de ligação | 10 | 10 pts no ramo | Ataques da skill conectada aumentam em N o número de alvos que recebem o DMG. |
| Increase Skill DMG | Nó de ligação | 20 | — | Ataques da skill conectada aumentam o DMG da skill em N. |
| Weapon Magic DMG Increase | Nó de ligação | 20 | — | Aumenta o DMG Mágico da arma em N% ao atacar com uma skill encadeada. |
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

### Grupo 9 – finishing skills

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

### Ability Cards no Magic Gladiator

Desde a Season 19 o Magic Gladiator também encaixa Ability Cards no Ability Enhancement Core. Abaixo, duas cartas de habilidade na coluna central do core.   O Ability Enhancement Core com duas cartas de habilidade na coluna central, ao lado do Ability Cards Book. Captura de um servidor Season 21.

## A Escada de Magic Swords – Uma Mão vs Duas Mãos

As magic swords são a classe de arma exclusiva do Magic Gladiator: elas carregam um valor de Magic Power além do dano físico, então escalam com as duas metades do personagem. A partir de Bloodangel, *todo* estágio de mastery vem em versão de uma mão e de duas mãos, e a diferença entre elas é bem maior do que a maioria dos jogadores imagina.

| Tier | Lv | Dano de uma mão | Dano de duas mãos | Ganho 2M | Magic Power |
| --- | --- | --- | --- | --- | --- |
| Bloodangel Magic Sword | 400 | 246–257 | 296–325 | +22% | 112 |
| Darkangel Magic Sword | 600 | 300–311 | 351–382 | +19% | 118 |
| Holyangel Magic Sword | 800 | 364–375 | 425–463 | +18% | 125 |
| Soul Magic Sword | 900 | 427–438 | 499–542 | +18% | 133 |
| Blue Eye Magic Sword | 1,000 | 491–501 | 606–656 | +25% | 140 |
| Silver Heart Magic Sword | 1,100 | 555–565 | 711–761 | +29% | 149 |
| Manticore Magic Sword | 1,200 | 619–629 | 816–866 | +33% | 158 |
| Brilliant Magic Sword | 1,300 | 683–693 | 921–971 | +36% | 167 |
| Apocalypse Magic Sword | 1,400 | 747–757 | 1,026–1,076 | +39% | 176 |
| Lightning Magic Sword | 1,500 | 812–822 | 1,131–1,181 | +41% | 185 |
| Temple Guard Magic Sword | 1,500 | 864–874 | 1,184–1,234 | +40% | 194 |
| Imperial Magic Sword | 1,600 | 915–925 | 1,237–1,287 | +38% | 290 |

A diferença entre uma mão e duas mãos aumenta conforme você sobe de nível. Em Bloodangel, a versão de duas mãos é 22% mais forte; em Lightning já é 41% mais forte. No começo, usar uma mão para manter um escudo custa pouco. Depois do nível 1,000, isso custa um terço do seu dano. O Imperial também mais que dobra o Magic Power em relação ao Temple Guard — 290 contra 194 — tornando esse um salto bem maior para as builds de cajado e híbridas do que os números de dano sozinhos sugerem.

A escada completa de uma mão, renderizada a partir do cliente:  Bloodangel
Lv 400 · 246–257 Darkangel
Lv 600 · 300–311 Holyangel
Lv 800 · 364–375 Soul
Lv 900 · 427–438 Blue Eye
Lv 1,000 · 491–501 Silver Heart
Lv 1,100 · 555–565 Manticore
Lv 1,200 · 619–629 Brilliant
Lv 1,300 · 683–693 Apocalypse
Lv 1,400 · 747–757 Lightning
Lv 1,500 · 812–822 Temple Guard
Lv 1,500 · 864–874 Imperial
Lv 1,600 · 915–925

### Antes da mastery – as armas que te levam até o 400

Essas são as armas exclusivas do Magic Gladiator abaixo dos estágios de mastery. Todas são liberadas só para ele, nenhuma outra classe:

| Arma | Lv | Dano | Magic Power | Mãos | Requisitos |
| --- | --- | --- | --- | --- | --- |
| Rune Blade | – | 104–130 | 104 | Duas | 461 STR / 222 AGI / 59 ENE |
| Sword Dancer | – | 109–136 | 108 | Duas | 525 STR / 232 AGI / 64 ENE |
| Dark Reign Blade | – | 115–142 | 115 | Duas | 538 STR / 256 AGI / 73 ENE |
| Thunder Blade | – | 140–168 | – | Duas | 635 STR / 191 AGI |
| Rune Bastard Sword | 380 | 98–122 | 109 | Uma | 473 STR / 383 AGI / 132 ENE |
| Explosion Blade | 380 | 127–155 | 134 | Duas | 478 STR / 244 AGI / 63 ENE |
| Asura | 400 | 115–140 | 112 | Uma | 474 STR / 389 AGI / 132 ENE |
| Deadly Staff | 380 | – | 126 | Cajado | Build de cajado |

Rune Blade
104–130 · MP 104 Sword Dancer
109–136 · MP 108 Dark Reign Blade
115–142 · MP 115 Thunder Blade
140–168 · sem MP Explosion Blade
127–155 · MP 134 Rune Bastard Sword
98–122 · MP 109 Asura
115–140 · MP 112 Deadly Staff
Lv 380 · MP 126  Thunder Blade é a exceção. Ela bate mais forte que todas as armas pré-mastery, com 140–168, mas não tem Magic Power nenhum. Em uma build híbrida ou de cajado, ela é pior que a Dark Reign Blade apesar do número de dano maior. Só use se estiver rodando físico puro.

## Sets Iniciais – O Que Usar Antes do 400

As armaduras exclusivas do Magic Gladiator abaixo dos estágios de mastery, vestidas no personagem. Lembre-se que esses são sets de quatro peças — os totais de defesa abaixo são armadura + calça + luva + bota, sem elmo para somar.  Storm Crow
120 de defesa total Thunder Hawk
180 de defesa total Hurricane
229 de defesa total Atlans
Lv 150 · 138 de defesa Valiant
149 de defesa total Destroy
Lv 380 · 201 de defesa Phantom
Lv 380 · 249 de defesa Volcano
Lv 380 · 276 de defesa Hell Night
Lv 400 · 285 de defesa  Hell Night no 400 é a ponte. Ela carrega 285 de defesa total contra os 269 do Bloodangel Magic, então continua competitiva até você conseguir montar um set de mastery completo — e, diferente do Bloodangel, não precisa de materiais de mastery para reparar.

## Escada de Sets do Magic Gladiator – Todos os Estágios Vestidos

Todos os doze estágios de mastery, cada um montado no personagem a partir dos próprios arquivos de modelo do cliente. Dez graus de mastery e depois os dois sets Legendary. Cada imagem tem quatro peças, porque é só isso que ele tem.  Bloodangel
Lv 400 · 269 de defesa Darkangel
Lv 600 · 369 de defesa Holyangel
Lv 800 · 559 de defesa Awakening Soul
Lv 900 · 739 de defesa Blue Eye
Lv 1,000 · 919 de defesa Silverheart
Lv 1,100 · 1099 de defesa Manticore
Lv 1,200 · 1279 de defesa Brilliant
Lv 1,300 · 1459 de defesa Apocalypse
Lv 1,400 · 1625 de defesa Lightning
Lv 1,500 · 1819 de defesa Temple Guard
Lv 1,500 · 2100 de defesa Imperial
Lv 1,600 · 2200 de defesa

A mesma escada em números, para você ver exatamente onde estão os saltos:

| Grade | Set | Nível | Armadura | Pants | Gloves | Boots | Total de 4 peças |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Mastery 1 | Bloodangel Magic | 400 | 83 | 71 | 55 | 60 | 269 |
| Mastery 2 | Darkangel Magic | 600 | 108 | 96 | 80 | 85 | 369 |
| Mastery 3 | Holyangel Magic | 800 | 158 | 136 | 130 | 135 | 559 |
| Mastery 4 | Awakening Soul Magic | 900 | 203 | 181 | 175 | 180 | 739 |
| Mastery 5 | Blue Eye Magic | 1,000 | 248 | 226 | 220 | 225 | 919 |
| Mastery 6 | Silverheart Magic | 1,100 | 293 | 271 | 265 | 270 | 1099 |
| Mastery 7 | Manticore Magic | 1,200 | 338 | 316 | 310 | 315 | 1279 |
| Mastery 8 | Brilliant Magic | 1,300 | 383 | 361 | 355 | 360 | 1459 |
| Mastery 9 | Apocalypse Magic | 1,400 | 425 | 402 | 397 | 401 | 1625 |
| Mastery 10 | Lightning Magic | 1,500 | 473 | 451 | 445 | 450 | 1819 |
| Legendary 1 | Temple Guard Magic | 1,500 | 545 | 521 | 514 | 520 | 2100 |
| Legendary 2 | Imperial Magic | 1,600 | 570 | 546 | 539 | 545 | 2200 |

Onde estão os saltos de verdade. De Holyangel para Awakening Soul, ganha-se 180 de defesa; de Lightning para Temple Guard, ganha-se 281 — o maior salto único de toda a escada. Se você está escolhendo o que buscar, os sets Legendary valem muito mais do que mais um grau de mastery.

## Sets Ancient do Magic Gladiator

Todos os sets ancient que o Magic Gladiator pode usar, lidos diretamente dos arquivos de set do servidor. Itens ancient têm exatamente a aparência do set base (um Dragon Helm ancient continua sendo um Dragon Helm), então cada card mostra a armadura base equipada. As opções são liberadas uma de cada vez conforme você equipa mais peças do mesmo set; o bônus de set completo precisa de todas as peças, incluindo qualquer arma, escudo, anel ou pingente que pertença a ele.     Hyperion Bronze Set
3 peças · item level 18 *Bronze Armor, Bronze Pants, Bronze Boots*

- 2 peças – Increase Energy +15
- 3 peças – Increase Agility +15
Set completo

- Increase Skill Damage
- Increase Max. Mana
Evis Bone Set
4 peças · item level 22 *Bone Armor, Bone Pants, Bone Boots, Pendant of Wind*

- 2 peças – Increase Skill Damage +15
- 3 peças – Increases Stamina +20
- 4 peças – Increase Wizardry Damage +10
Set completo

- Double Damage Chance
- Increase Attack Rate
- Increase AG Value
Garuda Brass Set
5 peças · nível de item 38 *Brass Armor, Brass Pants, Brass Gloves, Brass Boots, Pendant of Fire*

- 2 peças – Increase Maximum AG +30
- 3 peças – Double Damage Chance +5
- 4 peças – Increase Energy +15
- 5 peças – Increase Max. Life +50
Set completo

- Increase Skill Damage
- Increase Wizardry Damage
Minet Sphinx Set
3 peças · item level 38 *Sphinx Armor, Sphinx Pants, Sphinx Boots*

- 2 peças – Increase Energy +30
- 3 peças – Increases Defense +30
Set completo

- Increase Max. Mana
- Increase Skill Damage
Kantata Plate Set
5 peças · nível de item 48 *Plate Armor, Plate Gloves, Plate Boots, Ring of Poison, Ring of Wind*

- 2 peças – Increase Energy +15
- 3 peças – Increases Stamina +30
- 4 peças – Increase Wizardry Damage +10
- 5 peças – Increase Strength +15
Set completo

- Increase Skill Damage
- Increase Excellent Damage Chance
- Increase Excellent Damage
Gaion Storm Crow Set
4 peças · nível de item 80 *Storm Crow Armor, Storm Crow Pants, Storm Crow Boots, Pendant of Water*

- 2 peças – Ignore Enemy's Defense +5
- 3 peças – Double Damage Chance +15
- 4 peças – Increase Skill Damage +15
Set completo

- Increase Excellent Damage Chance
- Increase Excellent Damage
- Increase Wizardry Damage
- Increase Strength
Muren Storm Crow Set
4 peças · nível de item 80 *Storm Crow Armor, Storm Crow Pants, Storm Crow Gloves, Ring of Fire*

- 2 peças – Increase Skill Damage +10
- 3 peças – Increase Wizardry Damage +10
- 4 peças – Double Damage Chance +10
Set completo

- Increases Critical Damage Chance
- Increase Excellent Damage Chance
- Increases Defense
- Increase damage when using two handed weapons
Amis Atlans Set
4 peças · nível de item 80 *Atlans Armor, Atlans Pants, Atlans Gloves, Atlans Boots*

- 2 peças – Increase Max. Life +50
- 3 peças – Increases Defense +40
- 4 peças – Double Damage Chance +15
Set completo

- Increases Critical Damage Chance
- Increase Excellent Damage Chance
- Increase Critical Damage
- Increase Excellent Damage
- Ignore Enemy's Defense
Apis Valiant Set
2 peças · nível de item 98 *Valiant Boots, Pendant of Fire*

- 2 peças – Increase Strength +60
Set completo

- Increase Critical Damage
- Increase Excellent Damage
Tyr Thunder Hawk Set
5 peças · nível de item 99 *Rune Blade, Thunder Hawk Pants, Thunder Hawk Gloves, Thunder Hawk Boots, Pendant of Lighting*

- 2 peças – Increase Strength +20
- 3 peças – Increase Agility +20
- 4 peças – Increase Energy +20
- 5 peças – Increases Stamina +20
Set completo

- Double Damage Chance
- Increase Wizardry Damage
- Increase damage when using two handed weapons
- Increase Excellent Damage Chance

Itens ancient também trazem um bônus de status oculto por tier (Tier I +5, Tier II +10 no status do set) e só podem ser obtidos no Illusion Temple, Blood Castle, Chaos Castle e em drops de chefes.

## Asas do Magic Gladiator

A linha de asas exclusiva dele, renderizada a partir do cliente. Wings of Ruin no nível 400 é a que importa — é a asa do Duel Master e a master tree tem dois nós dedicados a ela (*Wing of Ruin Attack PowUp* e *Wing of Ruin Defense PowUp*, 20 pontos cada).  Wings of Darkness
Lv 215 · 2º nível Wings of Magic
Lv 290 Wings of Ruin
Lv 400 · Duel Master Destruction Wings
Lv 800 · 4ª classe Wings of Punishment
Lv 1,200 · 5ª classe

## Como Jogar de Magic Gladiator

Existem três builds de verdade. Elas não são variações cosméticas — usam armas diferentes, nós de master diferentes e distribuições de status diferentes.

### 1. Físico de duas mãos – o padrão

Focada em Strength, com Agility suficiente para atender aos requisitos das armas, e Energy só na medida que suas skills escolhidas exigirem. Pegue Two-handed Sword Strengthener e Mastery, use Crusher ou Spiral Charge, e ataque com Chaos Blade. É a maior quantidade de dano bruto e a mais simples de equipar, e a vantagem de duas mãos cresce de 22% para 41% conforme você sobe na escada de mastery.

### 2. Uma mão e escudo – a build de PvP

Mesmos status, mas você abre mão de cerca de um quarto do seu dano por um slot de escudo, Shield Block e Weapon Block. Vale a pena abaixo do nível 1,000, onde a diferença entre uma e duas mãos ainda fica abaixo de 25%; acima disso, o custo aumenta bastante. Essa também é a única forma do Magic Gladiator ter algum equipamento defensivo na parte de cima do corpo além da própria armadura — lembre-se que ele não tem elmo.

### 3. Mago de cajado – a que todo mundo esquece

Focada em Energy, usando a linha de Magic Staff e Minimum / Maximum Wizardry Increase na master tree. É uma build de verdade, não uma novidade: ele é a única classe que usa espada com escalonamento de wizardry na master tree, e o Imperial Magic Staff carrega 484 de Magic Power. O problema são as barreiras de Energy — só o Inferno já precisa de 724.

| Build | Status principal | Arma | Charge | Principais nodes de master |
| --- | --- | --- | --- | --- |
| Físico de duas mãos | Força | Magic Two-Handed Sword | Crusher ou Spiral | 2H Sword Strengthener + Mastery, linha do Chaos Blade |
| Uma mão e escudo | Força | Magic Sword + escudo | Spiral | 1H Sword Strengthener + Mastery, Shield Block, Weapon Block |
| Mago de cajado | Energia | Magic Staff | Elemental | Min/Max Wizardry Increase, Evil Spirit Strengthener |

Não distribua seus 7 pontos igualmente. Os dois pontos extras por nível são toda a vantagem do Magic Gladiator, e dividi-los entre Strength *e* Energy cria um personagem pior nas duas funções do que um Dark Knight ou um Dark Wizard é em uma só. Escolha uma build e comprometa-se, depois coloque o que sobrar em Stamina — ele precisa de vida, já que não tem elmo.

## Perguntas Frequentes

### O Magic Gladiator pode usar capacete em MU Online?

Não. Conferimos todos os 376 capacetes nos arquivos de itens da Season 21, e o Magic Gladiator não tem permissão em absolutamente nenhum deles. Não existe nível, troca de classe ou item de evento que desbloqueie esse slot. Um set completo de Magic Gladiator tem quatro peças: armadura, calça, luvas e botas.

### Como eu desbloqueio o Magic Gladiator?

Você precisa de qualquer personagem na mesma conta no nível 220. O Magic Gladiator então começa no nível 1 como qualquer outro personagem — o requisito é um desbloqueio de conta, não uma transferência.

### Por que o Magic Gladiator recebe 7 pontos de status por nível?

Isso compensa o que ele abre mão: nenhum slot de capacete, nenhum buff de party, nenhuma troca de 2ª classe e um desbloqueio travado no nível de conta. Ao longo de 400 níveis, os 2 pontos extras por nível somam cerca de 800 status a mais, o que é o que permite que um único personagem carregue uma lista de skills física e mágica ao mesmo tempo.

### O Magic Gladiator tem troca de 2ª classe?

Não. Ele pula essa etapa completamente e vai direto da classe base para Duel Master na quest de 3ª classe. Os arquivos de itens mostram isso claramente — os itens dele pulam da flag de evolução 1 para a flag 3 sem nenhum estágio no meio.

### Magic sword de uma mão ou de duas mãos?

De duas mãos, a menos que você precise especificamente do escudo para PvP. A vantagem da arma de duas mãos cresce conforme você sobe de nível: 22% a mais de dano no Bloodangel, 41% a mais no Lightning. Abaixo do nível 1,000, a build de uma mão com escudo ainda é defensável; acima disso, você está pagando um terço do seu dano pelo escudo.

### Qual charge eu devo usar?

Spiral Charge para o jogo geral — custa 21 de mana contra os 65 de Elemental Charge, e as três duram 600 segundos. Só mude para Elemental Charge depois que seu Pentagram e seus Errtels estiverem prontos, já que o node de Mastery exige 10 pontos já gastos no Strengthener.

### A build de staff é realmente viável?

Sim, e a master tree prova isso: o Magic Gladiator é a única classe que usa espada com nós de Minimum and Maximum Wizardry Increase. O Imperial Magic Staff carrega 484 de Magic Power. A barreira é a Energy — só o Inferno exige 724 de Energy, então é uma build que você precisa assumir desde cedo, não uma que dá para trocar depois via reset.

### O Magic Gladiator pode usar arco?

Não. Nenhum dos 74 arcos e bestas do jogo está liberado para ele. Ele pode usar espadas, magic swords, cajados, machados, maças e lanças.

### Qual é o melhor set do Magic Gladiator?

Imperial Magic, no nível 1,600 — 2,200 de defesa somando as quatro peças. O maior salto isolado de toda a escada é de Lightning para Temple Guard, que adiciona 281 de defesa; correr atrás de um set Legendary vale mais do que outro nível de mastery.

### Quais skills de arma o Magic Gladiator recebe de graça?

Slash, Lunge, Uppercut, Cyclone, Falling Slash, Power Slash e Defense vêm todas atreladas às armas, em vez de serem aprendidas. Elas desaparecem quando você desequipa a arma, e é por isso que um Magic Gladiator novo parece perder skills ao trocar de equipamento.

## Continue Lendo

- Guia de MU Online Dark Knight – a comparação física pura
- Guia de MU Online Dark Wizard – a comparação de caster puro
- Guia de MU Online Summoner
- Guia de MU Online Elf
- Todos os guias do MU Online
