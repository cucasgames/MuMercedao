---
title: "Rage Fighter de MU Online – Skills, Claws, Status e Guia"
url: "https://muonline.net/pt/guides/mu-online-rage-fighter/"
category: "guides"
updated: "Última atualização: 7 de setembro de 2026"
---

Nesta página: Builds rápidas · História · Status e Linha de Classe · Sem Escudo, Sem Luvas · Todas as Skills · As Barreiras de Energy · Skills de Parchments · Master Tree · Escada de Claws · Sets Iniciais · Escada de Sets · Sets Ancient · Capas · Wings · Como Jogar · Perguntas frequentes · 4ª Skill Tree

# Rage Fighter de MU Online – Skills, Claws, Status e Guia

O Rage Fighter é o brigão de MU Online. Ele não carrega espada nem escudo — luta com claws usadas nos punhos, motivo pelo qual é a única classe do jogo com o slot de luvas vazio. A lista de skills dele também é incomumente enxuta: 19 habilidades, onde um Dark Wizard tem dezenas. Cada uma delas bate forte.

## Builds e status de Rage Fighter – resumo rápido

| Build | Prioridade de status | Melhor para |
| --- | --- | --- |
| Strength + piso de Energy | Strength → 404 Energy → Stamina | Jogo geral e dano |
| Brigão de Stamina | Stamina → 404 Energy → Strength | Sobrevivendo sem escudo |
| Brigão de party | Strength → 404+ Energy → Stamina | Grupos fixos e eventos |

Status-chave: 80 Energy – Increase Block · 132 Energy – Increase Health · 404 Energy – Ignore Defense

Também chamado de: RF · FM (Fist Master)  |  Mais detalhes: como jogar cada build · pontos de status e fórmulas    O visual de 4ª classe do Rage Fighter — renderizado a partir do cliente do jogo da Temporada 21.

## Como o Rage Fighter Aparece em Cada Evolução

O modelo base do personagem em cada mudança de classe, renderizado a partir dos próprios arquivos de player do game client — sem nenhuma armadura equipada, para você ver exatamente o que a evolução em si muda.  Rage Fighter
Base Fist Master
3ª classe Fist Blazer
4ª classe

### O Bloody Fighter no jogo

Os renders acima são os modelos sem equipamento. Este é um Bloody Fighter de 5ª classe completo — o nome que o jogo mostra para o Rage Fighter após a mudança para a 5ª classe — na tela de seleção de personagem e parado na cidade com armadura de endgame. Como sempre nesta classe, sem escudo e sem asas, só uma capa.   Um Bloody Fighter nível 1800 na tela de seleção de personagem. Captura de um servidor Season 21.    O mesmo Bloody Fighter na cidade – armadura dourada e branca com garras brilhantes. Captura de um servidor Season 21.

## História

O Rage Fighter veio das arenas, não das academias. Enquanto o Blade Knight foi treinado e o Soul Master foi ensinado, ele aprendeu apanhando — e a classe é construída em cima disso. Ele não tem um golpe à distância que valha a pena, nenhuma utilidade de party para se esconder atrás, e nenhum escudo para se proteger. Ele entra e troca socos.

Os arquivos confirmam a ficção com uma precisão incomum. Ele é a única classe com zero escudos disponíveis entre os 127 do jogo, e o único para quem o slot inteiro de luvas fica vazio, exceto um único item inicial de nível 1. Os punhos dele são a arma e a armadura ao mesmo tempo.

## Status & Linha de Classes

| Propriedade | Rage Fighter |
| --- | --- |
| Skills base | 19 — entre as mais enxutas do jogo (só o Gun Crusher e o Slayer têm menos) |
| Arma | Claws e luvas — 21 delas são exclusivas dele |
| Slot de escudo | Nenhum. 0 dos 127 escudos são liberados para ele |
| Slot de luvas | Praticamente nenhuma — 1 de 391 luvas, um item inicial de nível 1 |
| Slot de capacete | Sim — 26 elmos, 21 deles exclusivos do Rage Fighter |
| Slot das costas | Cloaks, não asas |
| Nunca usa | Arcos, bestas, cajados, lanças |
| Mudança de classe | Pula a quest de 2ª classe, vai direto para a 3ª classe |

Os requisitos de nível das missões de classe vêm direto do `Common.ini` e são os mesmos para todas as classes: 400 para a 3ª, 800 para a 4ª, 1.200 para a 5ª.

| Tier | Equipamento desbloqueado em |
| --- | --- |
| 1ª — Rage Fighter | Tudo até o nível 380 |
| 3ª — Fist Master | Nível 400 – 800: Cape of Overrule, sets de Bloodangel até Holyangel Fighter |
| 4ª — Fist Blazer | Nível 800 – 1.500: Judgment Cloak, sets de Awakening Soul até Lightning Fighter |
| 5ª | Nível 1.200+: Cloak of Oath, sets Temple Guard e Imperial Fighter |

## Sem Escudo, Sem Luvas – Verificado

Dois dos slots de equipamento do Rage Fighter estão praticamente fechados. Aqui está a contagem do `ItemList.xml` da Season 21, que carrega uma flag de permissão por classe em cada item do jogo:

| Slot | Itens no jogo | Utilizável pelo Rage Fighter | Desses, exclusivos dele |
| --- | --- | --- | --- |
| Escudos | 127 | 0 | 0 |
| Gloves | 391 | 1 (Scale Gloves de nível 1) | 0 |
| Claws e luvas (arma) | 136 | 24 | 21 |
| Elmos | 376 | 26 | 21 |
| Armadura | 412 | 26 | 21 |
| Pants | 412 | 26 | 21 |
| Boots | 412 | 26 | 21 |
| Arcos e Bestas | 74 | 0 | 0 |
| Cajados | 166 | 0 | 0 |

Então o “set completo” de um Rage Fighter tem quatro peças — elmo, armadura, calça, botas — e todo total de defesa nesta página é calculado assim. Duas consequências:

- Sem escudo, sem block. A master tree dá a ele *Increase Defense Success Rate*, *Steel Armor* e *Vengeance* em vez disso — a mitigação dele é passiva, não reativa.
- A claw faz dois trabalhos. Ela é a fonte de dano dele e ocupa o slot de mão, então um upgrade de claw vale, aproximadamente, o que um upgrade de arma *e* de luva valeria para outra classe.
Não procure um escudo. Não existe nível, mudança de classe ou item de evento que abra o slot de escudo para um Rage Fighter. É um `0` fixo nos 127 escudos em todos os tiers, incluindo o Imperial.

## Todas as Skills do Rage Fighter – Nível, Custo, Alcance e Função

Retirado diretamente da tabela de skills do servidor (arquivos da Season 21), na ordem de desbloqueio: cada skill que a linha do Rage Fighter pode aprender da criação até a 5ª classe, e para que serve. Lv é o nível do personagem, Req o requisito de status, AG o custo de ability-gauge, Range em tiles, CD o cooldown (duração do buff entre parênteses). Utilidades compartilhadas (Stun, Swell Mana, Invisibility, as magias do Crywolf) e skills da master tree não são repetidas aqui.

| Skill | Classe | Lv | Req | Dmg | Mana | AG | Alcance | CD | Aprendida com | O que significa na prática |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Beast Uppercut | Rage Fighter | — | — | — | 9 | — | 2 | — | Skill de arma | Buff / utilidade, alcance 2. |
| Charge | Rage Fighter | — | — | 90 | 20 | 15 | 4 | — | Início | Abertura do início de jogo. |
| Falling Slash | Rage Fighter | — | — | — | 9 | — | 3 | — | Skill de arma | Buff / utilidade, alcance 3. |
| Killing Blow | Rage Fighter | — | — | — | 9 | — | 2 | — | Skill de arma | Buff / utilidade, alcance 2. |
| Phoenix Shot | Rage Fighter | — | — | — | 30 | — | 4 | 1.2 s | Skill de arma | Skill de arma, zero AG. |
| Blessing of Experience | Rage Fighter | 50 | — | — | 5 | — | 8 | — | Orb de skill / scroll / quest | Buff de experiência em party; quase de graça para manter ativo. |
| Increase Block | Rage Fighter | 50 | ENE 80 | — | 50 | 10 | 7 | — | Increase Block Parchment | Buff / utilidade, 7 de alcance. |
| Increase Health | Rage Fighter | 80 | ENE 132 | — | 50 | 10 | 7 | — | Increase Health Parchment | 132 de Energy. |
| Plasma Storm | Rage Fighter | 110 | — | 60 | 50 | 20 | 6 | 1.5 s | Orb de skill / scroll / quest | Filler genérico em área. |
| Ignore Defense | Rage Fighter | 120 | ENE 404 | — | 50 | 10 | 3 | — | Ignore Defense Parchment | 404 de Energy. A barreira. Planeje para isso bem antes de chegar aqui. |
| Chain Drive | Rage Fighter | 150 | — | — | 15 | 20 | 4 | 0.7 s | Chain Drive Parchment | Barato em mana, o gap-closer. |
| Dragon Roar | Rage Fighter | 150 | — | — | 50 | 30 | 3 | 0.7 s | Dragon Roar Parchment | Em área. Caro em AG. |
| Dark Side | Rage Fighter | 180 | — | — | 70 | — | 5 | — | Dark Side Parchment | Zero AG. Multi-alvo. De graça no quesito estamina. Filler multi-alvo de zero AG. |
| Dragon Slasher | Rage Fighter | 200 | — | — | 100 | 100 | 4 | 3 s | Dragon Slasher Parchment | 100 de mana e 100 de AG com bloqueio de 3 segundos. Um finalizador, não uma skill de rotação. O finalizador. 100 de mana, 100 de AG. |
| Archangel's will | Rage Fighter | — | — | — | 100 | 150 | próprio | 90 s (30 min) | Skill de item | Buff próprio de 30 minutos com recast de 90 segundos — use antes de sair da cidade. |
| Dark Phoenix Shot | Fist Master | 160 | AGI 987 | 650 | 30 | 10 | 7 | 0.6 s | Dark Phoenix Shot Parchment | O melhor dano por AG do kit, com folga. |
| Spirit Hook | Fist Master | 180 | VIT 1.480 | 255 | 27 | 21 | 3 | — | Spirit Hook Parchment | O dobro do AG do Phoenix Shot por um terço do dano. |
| Dark Side of Saturation | 5ª classe | 180 | — | — | 92 | 7 | 6 | — | Mudança para 5ª classe | Upgrade de 5ª classe do Dark Side. |
| Spirit Hook of Saturation | 5ª classe | 180 | VIT 1.480 | 255 | 27 | 21 | 3 | — | Mudança para 5ª classe | Upgrade de 5ª classe do Spirit Hook. |

A rotação é um orçamento de AG, não de mana. Comece com Dark Phoenix Shot — 650 de dano por 10 de AG é aproximadamente 65 de dano por ponto de estamina, enquanto o Spirit Hook rende 12. Use Dark Side como seu filler grátis, já que ele custa *zero AG*. Guarde Dragon Slasher para um alvo que realmente vai morrer com ele, porque 100 de AG mais um bloqueio de 3 segundos é a maior parte da sua barra de estamina. E use o Blood Howling antes de uma briga, nunca durante — 200 de AG no meio de um grupo te deixa incapaz de atacar.

## As Barreiras de Energy

O Rage Fighter parece uma classe pura de Strength e não é. Três de suas habilidades mais importantes são travadas por Energy, e uma delas é travada de forma pesada:

| Skill | Nível | Energy necessária | O que faz |
| --- | --- | --- | --- |
| Increase Block | 50 | 80 | Buff de party. 7 de alcance. |
| Increase Health | 80 | 132 | Buff de HP em party. 7 de alcance. |
| Ignore Defense | 120 | 404 | A que importa. 3 de alcance. |

404 de Energy é o número a lembrar no início — mas 1.480 de Vitality é o que fecha a build. Spirit Hook no nível 180 precisa de 1.480 de Vitality, o segundo requisito de status mais alto de MU Online. Ignore Defense é o que torna um Rage Fighter viável contra alvos com armadura, e exige mais de cinco vezes a Energy do Increase Block. Um Rage Fighter construído puramente em Strength e Stamina chega ao nível 120, desbloqueia a skill e não consegue usá-la. Planeje 404 de Energy desde o início — não é um status que dá para adicionar depois sem um reset.

Note também que Increase Block e Increase Health são buffs de party a 7 de alcance. O Rage Fighter costuma ser descrito como um brigão solo puro; os arquivos dizem que ele é um brigão que também dá buff em quem está perto dele.

## Skills de Parchments

Assim como o Dark Lord e seus scrolls, o Rage Fighter obtém duas de suas habilidades de 3ª classe de itens consumíveis em vez de um treinador. Ambas são exclusivas do Rage Fighter e ambas precisam de nível 400:

| Item | Ensina | Nível |
| --- | --- | --- |
| Dark Phoenix Shot Parchment | Dark Phoenix Shot (650 de dano) | 400 |
| Spirit Hook Parchment | Spirit Hook (255 de dano) | 400 |

## Master Skill Tree do Rage Fighter

A árvore de habilidades mestre no jogo com seus três ramos: Willpower, Determination e Destruction, ao lado da janela do personagem. Captura de um servidor Season 21.

61 nós — uma árvore pequena, atrás apenas do Gun Crusher (56) e do Slayer (58), condizente com sua lista de skills enxuta. A maioria tem cap de 20 pontos; Dark Side Mastery e Blood Howling têm cap de 10 e exigem 10 pontos já gastos no nó anterior.

### Exclusivos do Rage Fighter

| Nó | Máx | Por que importa |
| --- | --- | --- |
| Reigning Cloak Attack PowUp | 20 | Transforma a capa em um item ofensivo. |
| Reigning Cloak Defense PowUp | 20 | A metade defensiva. |
| Blood Howling | 10 | Desbloqueia o próprio buff. Exige 10 pontos no nó anterior. |
| Blood Howling Strengthener | 20 | Escala o buff. |
| Stamina Increase Strengthener | 20 | Uma segunda camada sobre a Stamina — nenhuma outra árvore que já mapeamos tem isso. |
| Killing Blow Strengthener / Mastery | 20 / 20 | A linha de ataque básico dele. |
| Beast Uppercut Strengthener / Mastery | 20 / 20 | A outra linha básica. |
| Enhance Phoenix Shot / Phoenix Shot Mastery | 20 / 20 | Escala a skill de 650 de dano. |
| Chain Drive Strengthener | 20 | A skill de mobilidade. |
| Dark Side Strengthener / Mastery | 20 / 10 | O burst multi-alvo dele. |
| Dragon Roar Strengthener | 20 | Em área. |
| Dragon Slasher Strengthener | 20 | O finalizador de nível 200. |
| Equipped Weapon Strengthener / Mastery | 20 / 10 | Escala a claw diretamente. |

### Sobrevivência — para onde foi o escudo dele

Sem escudo para bloquear, a mitigação dele é toda passiva: três estágios de Durability Reduction, Increases Defense, Increase Defense Success Rate mais um *PowUp* e um *Mastery* em cima, Steel Armor, Vengeance, Increase Set Defense, Increase Maximum HP, Max HP Boost e o bloqueio de SD.

### Sustain

Ele é atendido de forma incomum aqui: Recover HP from Monster Kills, Recover Mana from Monster Kills, Recover SD from Monster Kills, mais Absorb Life, SD Absorption e os nós de restauração completa. Uma classe corpo a corpo sem escudo precisa recuperar vida matando coisas, e a árvore é feita exatamente para isso. Três nós separados convertem abates em recursos. HP, Mana e SD têm um nó “Recover from Monster Kills” com 20 pontos cada. Combinado com Absorb Life e SD Absorption, um Rage Fighter bem construído se recupera sozinho no meio de um grupo — que é a resposta de design para não ter escudo nem fuga à distância.

## 4ª Master Skill Tree do Rage Fighter (Season 20+)

A janela da 4ª árvore: nós de aprimoramento à esquerda e as opções passivas Skill e Debuff Enhancement à direita. Captura de um servidor Season 21.

A 4ª skill tree da Season 20 substituiu a antiga master tree passiva por ramos específicos de skill. O Rage Fighter ganha 3 ramos contendo 3 Enhancement Skills — Spirit Hook, Dark Side Mastery, Dragon Roar Strengthener — cada um construído em torno de uma *Enhancement Skill* (uma versão potencializada da skill base) com *nós de vínculo* que a modificam, um *proc de debuff* (um círculo mágico que surge ao acertar) e passivas que melhoram o debuff. O Grupo 4 contém as skills finais compartilhadas Poison Storm, Frozen Slayer, Bloodying Hit. Os pontos vêm dos níveis de master; cada nó lista seu limite e o que precisa estar desbloqueado antes. O texto é o tooltip do cliente, com o valor por ponto mostrado como N.

### Ramo 1 – Spirit Hook

| Nó | Tipo | Máx | Requisitos | Efeito |
| --- | --- | --- | --- | --- |
| Spirit Hook Enhancement Skill | Enhancement Skill | 20 | Spirit Hook (aprendida) | Aumenta o DMG do Spirit Hook em N. |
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

### Ramo 2 – Dark Side Mastery

| Nó | Tipo | Máx | Requisitos | Efeito |
| --- | --- | --- | --- | --- |
| Dark Side Enhancement Skill | Enhancement Skill | 20 | Dark Side Mastery 10 pts | Aumenta o DMG do Dark Side em N. |
| DMG Count +2 | Nó de ligação | 15 | 15 pts no ramo | Ataques da skill conectada adicionam 2 de DMG de skill. |
| Increase Additional DMG Rate | Nó de ligação | 20 | — | Ataques da skill conectada aumentam a Additional DMG Rate em N%. |
| Aumenta o Alcance | Nó de ligação | 10 | 10 pts no ramo | Aumenta em N tile(s) o alcance de ataque da habilidade conectada. |
| Increase Target | Nó de ligação | 10 | 10 pts no ramo | Ataques da skill conectada aumentam em N o número de alvos que recebem o DMG. |
| Increase Skill DMG | Nó de ligação | 20 | — | Ataques da skill conectada aumentam o DMG da skill em N. |
| Weapon DMG Increase | Nó de ligação | 20 | — | Aumenta o DMG (Máx/Mín) da arma equipada em N%. |
| Increase chance to create Chilling Magic Circle | Proc de debuff | 20 | — | Ao atacar com a skill, N% de chance de criar um campo mágico Freezing. (O campo mágico dura 10 segundos/Cooldown de 20 segundos) Aplica o efeito Freeze (lentidão e redução de DEF) em até 7 alvos. |
| Aumenta a chance de criar Poison Magic Circles | Proc de debuff | 20 | — | Ao atacar com a habilidade, há N% de chance de criar um campo mágico de Poisoning. (O campo mágico dura 10 segundos/Recarga de 20 segundos) Aplica o efeito de Poison (dano ao longo do tempo) em até 7 alvos. |
| Chilling Effect Enhancement | Passiva | 30 | Increase chance to create Chilling Magic Circle 10 pts | Aumenta o efeito de redução de DEF do debuff Chilling em N. |
| Increase Freezing debuff target count | Passiva | 20 | Increase chance to create Chilling Magic Circle 10 pts | Aumenta em N o número de alvos afetados pelo debuff dentro do campo mágico Freezing |
| Increase Freezing Debuff Success Rate | Passiva | 30 | Increase chance to create Chilling Magic Circle 10 pts | Aumenta em N a chance de sucesso ao aplicar o debuff Freeze. |
| Increase Freezing debuff range | Passiva | 20 | Increase chance to create Chilling Magic Circle 10 pts | Aumenta a AOE do campo mágico Freezing em N. |
| Increase chance to enhance to Freezing Magic Circle | Passiva | 10 | Increase chance to create Chilling Magic Circle 10 pts | Alvos Frozen recebem uma chance de sucesso do debuff Frostbite a cada segundo, que aplica os efeitos de Frostbite. A velocidade de ataque é reduzida quando afetado por Frostbite. |
| Freezing Damage Increase | Passiva | 30 | Increase chance to enhance to Freezing Magic Circle 10 pts | Aumenta em N% o efeito de redução de velocidade de ataque do debuff Frostbite. |
| Increase Freezing debuff target count | Passiva | 20 | Increase chance to enhance to Freezing Magic Circle 10 pts | Aumenta em N o número de alvos afetados pelo debuff dentro do campo mágico Frostbite. |
| Increase Freezing Debuff Success Rate | Passiva | 30 | Increase chance to enhance to Freezing Magic Circle 10 pts | Aumenta em N a chance de sucesso ao aplicar o debuff Frostbite. |
| Increase Chilling Magic Circle Duration | Passiva | 10 | Increase chance to enhance to Freezing Magic Circle 10 pts | Aumenta a duração do debuff Chilling em N segundo(s). |
| Aprimoramento de Dano de Poison | Passiva | 30 | Aumenta a chance de criar Poison Magic Circles 10 pts | Aumenta em N o dano ao longo do tempo (DoT) de veneno de Poisoning. |
| Aumenta a quantidade de alvos do debuff Poison | Passiva | 20 | Aumenta a chance de criar Poison Magic Circles 10 pts | Aumenta em N a quantidade de alvos afetados pelo debuff dentro do campo mágico de Poisoning. |
| Aumenta a Taxa de Sucesso do Debuff Poison | Passiva | 30 | Aumenta a chance de criar Poison Magic Circles 10 pts | Aumenta em N a chance de sucesso de aplicar o debuff Poisoning. |
| Aumenta o alcance do debuff Poison | Passiva | 20 | Aumenta a chance de criar Poison Magic Circles 10 pts | Aumenta em N a área de efeito (AOE) do campo mágico de Poisoning. |
| Aumenta a chance de evoluir para o Addiction Magic Circle | Passiva | 10 | Aumenta a chance de criar Poison Magic Circles 10 pts | Alvos envenenados recebem, a cada segundo, uma chance de sucesso do debuff Toxic, que aplica os efeitos de Toxic. O dano de Poison é x2 quando o alvo está afetado por Toxic. |
| Aumento de Dano de Addiction | Passiva | 30 | Aumenta a chance de evoluir para o Addiction Magic Circle 10 pts | Aumenta em N o dano ao longo do tempo (DoT) de veneno de Deadly Poison. |
| Aumenta a quantidade de alvos do debuff Poison | Passiva | 20 | Aumenta a chance de evoluir para o Addiction Magic Circle 10 pts | Aumenta em N a quantidade de alvos afetados pelo debuff dentro do campo mágico de Toxic. |
| Aumenta a Taxa de Sucesso do Debuff Poison | Passiva | 30 | Aumenta a chance de evoluir para o Addiction Magic Circle 10 pts | Aumenta em N a chance de sucesso de aplicar o debuff Toxic. |
| Aumenta a Duração do Poison Magic Circle | Passiva | 10 | Aumenta a chance de evoluir para o Addiction Magic Circle 10 pts | Aumenta em N segundo(s) a duração de Poisoning. |
| Chance adicional de evoluir para o Freezing Magic Circle | Passiva | 20 | Increase chance to create Chilling Magic Circle 10 pts | A chance de criar o campo mágico de Freezing é aumentada em mais N%. |
| Aprimoramento Adicional do Efeito de Freezing | Passiva | 30 | Aumento de Dano de Freezing 10 pts | Aumenta adicionalmente em N% o efeito de redução de velocidade de ataque do debuff Frostbite. |
| Aumento da quantidade de alvos do debuff Freezing / Freezing | Passiva | 20 | Aumenta a quantidade de alvos do debuff Freezing 10 pts, Aumenta a quantidade de alvos do debuff Freezing 10 pts | Aumenta em N a quantidade de alvos afetados pelo debuff dentro do campo mágico de Freezing/Frostbite. |
| Increase Freezing Debuff Success Rate | Passiva | 30 | Aumenta a Taxa de Sucesso do Debuff Freezing 10 pts | Aumenta adicionalmente em N a chance de sucesso de aplicar o debuff Freeze. |
| Increase Freezing Debuff Success Rate | Passiva | 30 | Aumenta a Taxa de Sucesso do Debuff Freezing 10 pts | Aumenta adicionalmente em N a chance de sucesso de aplicar o debuff Frostbite. |
| Chance adicional de evoluir para Poison Magic Circles | Passiva | 20 | Aumenta a chance de criar Poison Magic Circles 10 pts | A chance de criar o campo mágico de Poisoning é aumentada em mais N%. |
| Aprimoramento Adicional de Dano de Addiction | Passiva | 30 | Aumento de Dano de Addiction 10 pts | Aumenta adicionalmente em N o dano ao longo do tempo (DoT) de veneno do debuff Deadly Poison. |
| Aumento da quantidade de alvos do debuff Poison / Poison | Passiva | 20 | Aumenta a quantidade de alvos do debuff Poison 10 pts, Aumenta a quantidade de alvos do debuff Poison 10 pts | Aumenta em N a quantidade de alvos afetados pelo debuff dentro do campo mágico de Poisoning/Toxic. |
| Aumenta a Taxa de Sucesso do Debuff Poison | Passiva | 30 | Aumenta a Taxa de Sucesso do Debuff Poison 10 pts | Aumenta adicionalmente em N a chance de sucesso de aplicar o debuff Poisoning. |
| Aumenta a Taxa de Sucesso do Debuff Poison | Passiva | 30 | Aumenta a Taxa de Sucesso do Debuff Poison 10 pts | Aumenta adicionalmente em N a chance de sucesso de aplicar o debuff Toxic. |

### Ramo 3 – Dragon Roar Strengthener

| Nó | Tipo | Máx | Requisitos | Efeito |
| --- | --- | --- | --- | --- |
| Dragon Roar Enhancement Skill | Enhancement Skill | 20 | Dragon Roar Strengthener 10 pts | Aumenta o DMG do Dragon Roar em N. |
| DMG Count +2 | Nó de ligação | 15 | 15 pts no ramo | Ataques da skill conectada adicionam 2 de DMG de skill. |
| Increase Additional DMG Rate | Nó de ligação | 20 | — | Ataques da skill conectada aumentam a Additional DMG Rate em N%. |
| Remove Cooldown Time | Nó de ligação | 10 | 10 pts no ramo | Remove o tempo de cooldown. |
| Aumenta o Alcance | Nó de ligação | 10 | 10 pts no ramo | Aumenta em N tile(s) o alcance de ataque da habilidade conectada. |
| Increase Skill DMG | Nó de ligação | 20 | — | Ataques da skill conectada aumentam o DMG da skill em N. |
| Weapon DMG Increase | Nó de ligação | 20 | — | Aumenta o DMG (Máx/Mín) da arma equipada em N%. |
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

### Grupo 4 – habilidades finalizadoras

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

### Ability Cards no Rage Fighter

Desde a Season 19 o Rage Fighter também encaixa Ability Cards no Ability Enhancement Core. A carta [Skill] Dark Side of Saturation abaixo adiciona poder de ataque da habilidade, alcance de ataque e MP, e dá ao Dark Side o efeito de Dragon Roar.   O Ability Enhancement Core com o tooltip da carta [Skill] Dark Side of Saturation. Captura de um servidor Season 21.

## A Escada de Claws

Claws são a arma exclusiva do Rage Fighter — 21 delas são liberadas só para ele. São usadas nos punhos, motivo pelo qual ele não tem slot de luvas. A velocidade de ataque fica constante em 35 em toda a escada de mastery, então cada tier é um upgrade direto de dano sem troca de velocidade.

| Claw | Nível | Dano | Velocidade de ataque | Strength / Agility | Grade |
| --- | --- | --- | --- | --- | --- |
| Bloodangel Claws | 400 | 147–157 | 35 | 587 / 182 | Mastery 1 |
| Darkangel Claws | 600 | 214–224 | 35 | 616 / 191 | Mastery 2 |
| Holyangel Claws | 800 | 277–287 | 35 | 623 / 194 | Mastery 3 |
| Soul Claws | 900 | 340–350 | 35 | 629 / 196 | Mastery 4 |
| Blue Eye Claws | 1,000 | 404–414 | 35 | 634 / 197 | Mastery 5 |
| Silver Heart Claw | 1,100 | 468–480 | 35 | 644 / 199 | Mastery 6 |
| Manticore Claw | 1,200 | 532–546 | 35 | 644 / 199 | Mastery 7 |
| Brilliant Claws | 1,300 | 596–612 | 35 | 644 / 199 | Mastery 8 |
| Apocalypse Claws | 1,400 | 660–678 | 35 | 644 / 199 | Mastery 9 |
| Lightning Claws | 1,500 | 725–745 | 35 | 644 / 199 | Mastery 10 |
| Temple Guard Claw | 1,500 | 776–796 | 35 | 639 / 194 | Legendary 1 |
| Imperial Claw | 1,600 | 827–847 | 35 | 639 / 194 | Legendary 2 |

Os requisitos param de subir a partir do Silver Heart. Do Mastery 6 em diante, toda claw exige exatamente 644 de Strength e 199 de Agility — cinco tiers seguidos com requisitos idênticos enquanto o dano sobe de 468 para 745. Assim que você conseguir usar uma Silver Heart Claw, consegue usar tudo até a Lightning, então o planejamento de status acima de 1.100 é sobre sobrevivência, não sobre acesso a armas.  Bloodangel
Lv 400 · 147–157 Darkangel
Lv 600 · 214–224 Holyangel
Lv 800 · 277–287 Soul
Lv 900 · 340–350 Blue Eye
Lv 1.000 · 404–414 Silver Heart
Lv 1.100 · 468–480 Manticore
Lv 1.200 · 532–546 Brilliant
Lv 1.300 · 596–612 Apocalypse
Lv 1.400 · 660–678 Lightning
Lv 1.500 · 725–745 Temple Guard
Lv 1.500 · 776–796 Imperial
Lv 1.600 · 827–847

### Antes da mastery

| Claw | Nível | Dano | Velocidade de ataque | Strength / Agility |
| --- | --- | --- | --- | --- |
| Sacred Glove | – | 52–58 | 25 | 175 / 84 |
| Holy Storm Claws | – | 82–88 | 30 | 293 / 156 |
| Piercing Blade Glove | – | 95–101 | 35 | 430 / 225 |
| Archangel Absolute Claws | – | 121–130 | 35 | 315 / 120 |
| Blessed Arch's Absolute Claws | – | 136–147 | 35 | 461 / 181 |
| Phoenix Soul Star | 380 | 122–128 | 40 | 492 / 258 |
| Pantera Claws | 380 | 26–34 | 40 | 408 / 144 |
| Devast Claws | 400 | 35–46 | 40 | 452 / 167 |

Sacred Glove
52–58 Holy Storm
82–88 Piercing Blade
95–101 Archangel Absolute
121–130 Blessed Arch Absolute
136–147 Phoenix Soul Star
Lv 380 · 122–128 Pantera
Lv 380 · 26–34 Devast
Lv 400 · 35–46  Pantera e Devast Claws não são armas de dano. Com 26–34 e 35–46, ficam bem abaixo dos 122–128 do Phoenix Soul Star no mesmo nível. Elas existem pelos slots de opção e pela velocidade de ataque de 40, não pelo dano listado — não pegue uma achando que é um upgrade direto só porque o requisito de nível parece maior.

## Sets Iniciais – O Que Usar Antes do 400

A armadura própria dele, abaixo dos tiers de mastery, usada no personagem. Quatro peças cada — e você pode ver as mãos nuas em cada render, porque não há luvas para colocar nelas.  Sacred Fire
120 def Storm Jahad
Lv 150 · 152 def Piercing Groove
189 def Tigris
Lv 380 · 197 def Crimson Skull
Lv 400 · 232 def Phoenix Soul
Lv 380 · 263 def  Phoenix Soul no 380 é a ponte. Ele carrega 263 de defesa total contra os 210 do Bloodangel Fighter — então, assim como o Dark Lord, o primeiro set de mastery do Rage Fighter é uma queda na defesa bruta. Pegue o Bloodangel pelos slots de opção e pelo caminho de upgrade, não pelo valor de armadura.

## Escada de Sets do Rage Fighter – Cada Tier Usado

Os doze tiers de mastery compostos no personagem a partir dos arquivos de modelo do cliente. Quatro peças cada, mãos nuas, com a claw ocupando o slot de mão durante o jogo.  Bloodangel
Lv 400 · 210 def Darkangel
Lv 600 · 310 def Holyangel
Lv 800 · 510 def Awakening Soul
Lv 900 · 688 def Blue Eye
Lv 1.000 · 868 def Silverheart
Lv 1.100 · 1048 def Manticore
Lv 1.200 · 1228 def Brilliant
Lv 1.300 · 1408 def Apocalypse
Lv 1.400 · 1588 def Lightning
Lv 1.500 · 1768 def Temple Guard
Lv 1.500 · 2043 def Imperial
Lv 1.600 · 2143 def

A mesma escada em números, todos os quatro slots:

| Grade | Set | Nível | Helm | Armadura | Pants | Boots | Total de 4 peças | Passo |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Mastery 1 | Bloodangel Fighter | 400 | 42 | 66 | 56 | 46 | 210 | – |
| Mastery 2 | Darkangel Fighter | 600 | 67 | 91 | 81 | 71 | 310 | +100 |
| Mastery 3 | Holyangel Fighter | 800 | 117 | 141 | 131 | 121 | 510 | +200 |
| Mastery 4 | Awakening Soul Fighter | 900 | 160 | 186 | 176 | 166 | 688 | +178 |
| Mastery 5 | Blue Eye Fighter | 1,000 | 205 | 231 | 221 | 211 | 868 | +180 |
| Mastery 6 | Silverheart Fighter | 1,100 | 250 | 276 | 266 | 256 | 1048 | +180 |
| Mastery 7 | Manticore Fighter | 1,200 | 295 | 321 | 311 | 301 | 1228 | +180 |
| Mastery 8 | Brilliant Fighter | 1,300 | 340 | 366 | 356 | 346 | 1408 | +180 |
| Mastery 9 | Apocalypse Fighter | 1,400 | 385 | 411 | 401 | 391 | 1588 | +180 |
| Mastery 10 | Lightning Fighter | 1,500 | 430 | 456 | 446 | 436 | 1768 | +180 |
| Legendary 1 | Temple Guard Fighter | 1,500 | 498 | 526 | 515 | 504 | 2043 | +275 |
| Legendary 2 | Imperial Fighter | 1,600 | 523 | 551 | 540 | 529 | 2143 | +100 |

A escada é plana no meio e salta no final. De Awakening Soul até Lightning, cada um adiciona exatamente 180 de defesa — seis degraus idênticos. Depois, de Lightning para Temple Guard, o salto é de 275, o maior upgrade único disponível para ele. Se você está decidindo o que buscar, pule um grau de mastery e economize para o set Legendary.

## Capas – Ele Não Usa Wings

O slot das costas do Rage Fighter recebe uma capa, e a master tree trata isso como equipamento ofensivo com Reigning Cloak Attack PowUp e Reigning Cloak Defense PowUp com 20 pontos cada.  Cape of Fighter
Lv 180 Cape of Overrule
Lv 400 · 3ª classe Judgment Cloak
Lv 800 · 4ª classe Cloak of Oath
Lv 1.200 · 5ª classe

Uma Little Warrior's Cloak está disponível a partir do nível 1 como item inicial.

## Sets Ancient do Rage Fighter

Todo set ancient que o Rage Fighter pode usar, lido dos arquivos de sets do servidor. Itens ancient têm exatamente a aparência do seu set base (um Dragon Helm ancient continua sendo um Dragon Helm), então cada card mostra a armadura base usada. As opções são desbloqueadas uma a uma conforme você equipa mais peças do mesmo set; o bônus de set completo exige todas as peças, incluindo qualquer arma, escudo, anel ou pingente que pertença a ele.     Anonymous Leather Set
4 peças · item level 8 *Small Shield, Leather Helm, Leather Pants, Leather Boots*

- 2 peças – Increase Max. Life +50
- 3 peças – Increase Agility +50
- 4 peças – Increase defense when using shield weapons +25
Set completo

- Increase Damage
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
Cloud Brass Set
2 peças · item level 36 *Brass Helm, Brass Pants*

- 2 peças – Increases Critical Damage Chance +20
Set completo

- Increase Critical Damage
Rave Plate Set
3 peças · item level 48 *Plate Helm, Plate Armor, Plate Pants*

- 2 peças – Increase Skill Damage +20
- 3 peças – Double Damage Chance +10
Set completo

- Increase damage when using two handed weapons
- Ignore Enemy's Defense
Vega Sacred Fire Set
4 peças · item de nível 66 *Sacred Glove, Sacred Fire Helm, Sacred Fire Armor, Sacred Fire Pants*

- 2 peças – Increase Attack Rate +50
- 3 peças – Increases Stamina +50
- 4 peças – Increase Max. Damage +30
Set completo

- Increase Excellent Damage Chance
- Double Damage Chance
- Ignore Enemy's Defense
Chamer Sacred Fire Set
4 peças · item de nível 66 *Sacred Glove, Sacred Fire Armor, Sacred Fire Pants, Sacred Fire Boots*

- 2 peças – Increases Defense +50
- 3 peças – Double Damage Chance +5
- 4 peças – Increase Damage +30
Set completo

- Increase Critical Damage
- Increase Excellent Damage Chance
- Increase Skill Damage
- Increase Excellent Damage
Trite Storm Jahad Set
4 peças · nível de item 82 *Storm Jahad Helm, Storm Jahad Armor, Storm Jahad Pants, Storm Jahad Boots*

- 2 peças – Increase Max. Life +50
- 3 peças – Increases Defense +40
- 4 peças – Double Damage Chance +15
Set completo

- Increases Critical Damage Chance
- Increase Excellent Damage Chance
- Increase Critical Damage
- Increase Excellent Damage
- Ignore Enemy's Defense
Magni Piercing Groove Set
5 peças · nível de item 101 *Piercing Blade Glove, Piercing Groove Helm, Piercing Groove Armor, Piercing Groove Boots, Ring of Wind*

- 2 peças – Increase Max. Damage +5
- 3 peças – Increase Max. Damage +10
- 4 peças – Increase Max. Damage +15
- 5 peças – Increase Max. Life +100
Set completo

- Increases Defense
- Increase Excellent Damage
- Increase Excellent Damage Chance
- Increase Damage

Itens ancient também trazem um bônus de status oculto por tier (Tier I +5, Tier II +10 no status do set) e só podem ser obtidos no Illusion Temple, Blood Castle, Chaos Castle e em drops de chefes.

## Capas & Mantos do Rage Fighter

O Rage Fighter usa capas e mantos. A progressão termina no Cloak of Oath, de nível 1,200:  Cape of Fighter
Lv 180 · 15 def Cloak of Death
Lv 290 · 27 def Cape of Overrule
Lv 400 · 3º · 45 def Judgment Cloak
Lv 800 · 4º · 170 def Cloak of Oath
Lv 1,200 · 5º · 175 def

O Little Warrior's Cloak (nível 1) usa o mesmo modelo do Cape of Fighter. Ele também pode equipar Wings of Conqueror, Wings of Angel and Devil e as Wings of Power de nível 750. Veja o guia completo de asas para status e crafting.

## Como Jogar de Rage Fighter

Ele tem menos escolhas relevantes do que as outras classes deste site, e esse é o ponto. Existe uma build principal e duas formas de ajustá-la.

### 1. Strength com o piso de Energy — a build correta

Strength para dano, Stamina para a vida que você precisa sem escudo, e Energy suficiente para chegar exatamente a 404 para o Ignore Defense. Esse número não é negociável e é o erro mais comum entre os Rage Fighters. Tudo depois de 404 em Energy vai para Strength e Stamina.

### 2. Brigão focado em Stamina

Mesmo piso de Energy, mas focado em Stamina e no bloco de sobrevivência: os três estágios de Durability Reduction, Increase Defense Success Rate com seu PowUp e Mastery, Steel Armor, Vengeance e Increase Set Defense. Depois, conte com os três nós de *Recover from Monster Kills* para se recuperar no meio da luta. Essa é a build que sobrevive sem escudo.

### 3. Brigão de party

Muita gente esquece que ele tem buffs. Increase Block (80 Energy) e Increase Health (132 Energy) afetam a party inteira num raio de 7, e ambos são baratos perto dos 404 que você já precisa. Se você joga em grupos fixos, ganha isso praticamente de graça no caminho até o Ignore Defense.

| Build | Prioridade de status | Principais nodes de master | Melhor para |
| --- | --- | --- | --- |
| Strength + piso de Energy | Strength → 404 Energy → Stamina | Enhance Phoenix Shot, Phoenix Shot Mastery, Equipped Weapon Strengthener | Jogo geral e dano |
| Brigão de Stamina | Stamina → 404 Energy → Strength | Linha de Defense Success Rate, Steel Armor, recuperação de HP/Mana/SD ao matar | Sobrevivendo sem escudo |
| Brigão de party | Strength → 404+ Energy → Stamina | Blood Howling + Strengthener, nós do cloak | Grupos fixos e eventos |

Dois erros explicam a maioria dos Rage Fighters ruins. O primeiro é ignorar Energy e descobrir no nível 120 que o Ignore Defense não vai ativar — ele precisa de 404. O segundo é tratar AG como mana: Dragon Slasher com 100 de AG e Blood Howling com 200 de AG esvaziam sua barra de stamina em duas ações, deixando você parado no corpo a corpo sem nada para usar. Administre a stamina, não a mana.

## Perguntas Frequentes

### O Rage Fighter pode usar escudo em MU Online?

Não. Conferimos os 127 escudos nos arquivos de itens da Season 21 e nenhum deles está liberado para o Rage Fighter. Não existe nível, mudança de classe ou item de evento que abra esse slot. A mitigação dele vem de nós passivos da master tree em vez disso — Increase Defense Success Rate, Steel Armor e Vengeance.

### Por que o Rage Fighter não tem luvas?

Porque as claws dele são usadas nos punhos e ocupam esse slot. Existe exatamente uma luva no jogo liberada para ele, o Scale Gloves de nível 1, e nada depois disso. Um set completo do Rage Fighter tem quatro peças: elmo, armadura, calça e botas.

### Quanto Energy um Rage Fighter precisa?

404, para o Ignore Defense no nível 120. Increase Block precisa de 80 e Increase Health precisa de 132, mas o Ignore Defense é o que decide se o personagem funciona contra alvos com armadura. Planeje para 404 desde o início — não é algo que dá para adicionar depois sem um reset de status.

### Qual é a melhor skill do Rage Fighter?

Dark Phoenix Shot no nível 160 — 650 de dano base a 7 de alcance por 30 de mana e apenas 10 de AG. Esse é o maior número de dano de uma única skill entre todas as classes que já documentamos, e o dano por estamina dela é cerca de cinco vezes melhor que o do Spirit Hook.

### Por que eu fico sem estamina como Rage Fighter?

Porque os custos dele são em AG em vez de mana. Dragon Slasher custa 100 AG e Blood Howling custa 200 — duas ações podem esvaziar a barra. Use o Dark Side como seu filler em vez disso: ele custa zero AG.

### O Rage Fighter usa wings?

Não, capas. Little Warrior's Cloak a partir do nível 1, Cape of Fighter no 180, Cape of Overrule no 400, Judgment Cloak no 800 e Cloak of Oath no 1.200. A master tree tem Reigning Cloak Attack PowUp e Reigning Cloak Defense PowUp com 20 pontos cada.

### Quantas skills o Rage Fighter tem?

19 na classe base, entre as mais enxutas de MU Online, mais três na missão de 3ª classe: Dark Phoenix Shot, Spirit Hook e Blood Howling. A master tree dele também é pequena, com 61 nós — só o Gun Crusher (56) e o Slayer (58) são menores.

### O Rage Fighter tem buffs de party?

Sim, e costumam ser esquecidos. Increase Block no nível 50 e Increase Health no nível 80 são ambos para toda a party a 7 de alcance. Os requisitos de Energy deles, 80 e 132, ficam bem abaixo dos 404 que você precisa para o Ignore Defense de qualquer forma, então você os consegue no caminho.

### Qual é a melhor claw do Rage Fighter?

Imperial Claw no nível 1.600, 827-847 de dano. Vale saber: a partir do Silver Heart no Mastery 6 em diante, toda claw exige a mesma 644 de Strength e 199 de Agility, então assim que você conseguir equipar uma, consegue equipar todas até a Lightning.

### Pantera e Devast Claws são upgrades?

Não em dano. Pantera causa 26-34 e Devast causa 35-46, bem abaixo dos 122-128 do Phoenix Soul Star em um nível parecido. Elas existem pelos slots de opção, não tome uma só porque o requisito de nível é maior.

### Qual é o melhor set do Rage Fighter?

Imperial Fighter no nível 1.600 — 2.143 de defesa nas quatro peças. A escada adiciona 180 de defesa fixos a cada degrau do Awakening Soul até o Lightning, depois salta 275 do Lightning para o Temple Guard, o maior upgrade único que ele pode fazer.

### O primeiro set de mastery já é um upgrade?

Não em defesa bruta. Phoenix Soul no nível 380 dá 263 no total; Bloodangel Fighter dá 210. Pegue o Bloodangel pelos slots de opção de mastery e pelo caminho de upgrade, não pelo valor de armadura.

## Continue Lendo

| Guia | Por que ajuda |
| --- | --- |
| Guia do Dark Knight | A outra classe pura de combate corpo a corpo, com escudo. |
| Guia do Magic Gladiator | A outra classe com um slot de equipamento fechado. |
| Guia do Dark Lord | A outra classe que aprende skills por meio de consumíveis. |
| Guia do Summoner | Uma comparação completa entre casters. |
| Todos os guias do MU Online | Todo guia de classe, season e sistema. |
