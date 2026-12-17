---
title: "MU Online Evento Kanturu – Refinery Tower, Maya e Nightmare"
url: "https://muonline.net/pt/guides/mu-online-kanturu/"
category: "guides"
updated: "Última atualização: 26 de setembro de 2026"
---

# MU Online Evento Kanturu – Refinery Tower, Maya e Nightmare

Nesta página: O ciclo · Entrada · Battle of Maya · Nightmare · Tower of Refinement · Drops · Refining stones · Perguntas frequentes

O evento Kanturu (Season 2) acontece dentro da Kanturu Refinery Tower, a terceira e mais profunda parte de Kanturu (mapa 39, acessada através de Kanturu Relics). É um raid para o servidor inteiro com horário fixo: waves de monstros, as Maya’s Hands, depois o chefe Nightmare; quando ele cai, a torre muda para o estado Tower of Refinement por três horas, que é quando a Refinery funciona e o Kanturu Core fica aberto para farm. Todo o cronograma abaixo é lido do `KanturuEvent.xml` do servidor da Season 21, os monstros do `MonsterList.xml`, e os drops das bags de item do chefe. Maya's HandNightmareBlade HunterDreadfear

## O Ciclo (Arquivos do Servidor)

| Estado | Duração | O que acontece |
| --- | --- | --- |
| Battle Standby | 19 min + aviso de 1 min | Torre fechada, o NPC do portão faz a contagem regressiva; junte Moonstone Pendants e monte sua party |
| Battle of Maya, onda 1 | 2 min de standby → 15 min de batalha | 30 Blade Hunters + 10 Dreadfears, depois Maya’s Left Hand |
| Battle of Maya, onda 2 | 1 min de standby → 15 min de batalha | 12 Twin Tails + 8 Dreadfears, depois Maya’s Right Hand |
| Battle of Maya, onda 3 | 2 min de standby → 20 min de batalha | Genociders, Personas, Dreadfears, depois as duas Hands ao mesmo tempo |
| Battle of Nightmare | aviso de 10 s → 20 min | Nightmare nasce; mate-o dentro do tempo |
| Tower of Refinement | 3 h aberta + aviso de 5 min, depois 37 min de fechamento | Refinaria ativa, Kanturu Core farmável; depois o ciclo recomeça |

Falhe em qualquer batalha dentro do tempo limite e a torre volta direto para Battle Standby — sem fase de Refinement, sem acesso ao Core até a próxima tentativa. Um ciclo completo bem-sucedido dura pouco mais de quatro horas e meia.

## Entrada: Moonstone Pendant

O Moonstone Pendant dropa dos monstros de Kanturu Ruins e Relics (Gigas Golem, Genocider, Persona, Twin Tail). Durante o Battle Standby, fale com o NPC Gateway Machine na entrada entre Relics e a Torre com um pendant no inventário; ele é consumido ao entrar. Nesta configuração a verificação do pendant está ativada (`MoonStoneCheck = 1`); muitos servidores privados desativam isso e deixam qualquer um entrar. O nível exigido é o mesmo do warp para Kanturu Relics.

## Battle of Maya

| Monstro | Nível | HP | Dano | Defesa | Papel |
| --- | --- | --- | --- | --- | --- |
| Blade Hunter | 88 | 172,000 | 408–443 | 315 | Enchimento da onda 1, 30 deles |
| Dreadfear | 119 | 594,000 | 946–996 | 783 | Em todas as ondas; o perigoso |
| Twin Tail | 117 | 587,500 | 830–1,085 | 865 | Onda 2 |
| Genocider / Persona | 105 / 118 | 498,500 / 468,000 | 640–675 / 1,168–1,213 | 515 / 615 | Onda 3 |
| Maya’s Left Hand | 135 | 400,000 | 732–932 | 315 | Parado; conjura Ice Storm (60% de taxa de conjuração nesta configuração) |
| Maya’s Right Hand | 135 | 350,000 | 732–932 | 800 | Mesmos ataques, defesa muito mais alta |

Cada onda tem um tempo fixo (15 / 15 / 20 minutos) e a Hand só aparece depois que a onda é eliminada, então limpe os adds rápido — uma party que gasta dez minutos nos Dreadfears fica só com cinco para uma hand de 400 mil de HP. As Hands não se movem: puxe os adds para longe delas, mate os adds e depois foque na Hand. A onda 3 faz as duas Hands aparecerem juntas; divida a party ou queime primeiro a Left Hand, que tem defesa mais baixa. A própria Maya (nível 111, 300 HP) é o corpo roteirizado no meio e não é um alvo.

## Nightmare

| Status | Valor |
| --- | --- |
| Nível | 135 |
| HP | 1,500,000 |
| Dano | 1,225–1,468 |
| Defesa | 1,000 |
| Tempo limite | 20 minutos |

Nightmare se teletransporta pela arena e encadeia ataques em área através de jogadores agrupados, então espalhe os personagens corpo a corpo nos flancos dele, mantenha as classes de ataque à distância longe e deixe um personagem com muito SD segurando ele. 1.5M de HP em 20 minutos equivale a 1,250 de dano por segundo somando toda a raid — trivial para uma party de rate média, um desafio real em rates baixas. Se der certo, o estado de Refinement começa imediatamente.

## Tower of Refinement

Por três horas depois que Nightmare morre, a torre fica em seu estado de refinamento: os mapas do Kanturu Core ficam abertos para caça normal (o melhor farm de Gemstone e Jewel of Harmony em servidores clássicos), e os NPCs da refinaria funcionam. Vale notar que em servidores Season 4+ os NPCs de refino de verdade — Elpis (Gemstone → Jewel of Harmony, fundição), Osbourne (fortalecer com Refining Stones) e Jerridon (remover a opção) — ficam em Aida, não na torre; o estado da torre só controla o acesso ao Core. Cinco minutos antes do fim um aviso é transmitido, depois vem uma fase de fechamento de 37 minutos, e então o ciclo recomeça.

## Drops

### Nightmare — 69 entradas, peso igual

| Família de drop | Itens | Nível | Tipo | Compartilhar |
| --- | --- | --- | --- | --- |
| Great Dragon Armadura, Botas, Luvas, Elmo, Calça | 5 | +5 a +7 | Excelente / Normal | 7.2% |
| Dark Soul Armadura, Botas, Luvas, Elmo, Calça | 5 | +5 a +7 | Excelente / Normal | 7.2% |
| Red Spirit Armadura, Botas, Luvas, Elmo, Calça | 5 | +5 a +7 | Excelente / Normal | 7.2% |
| Hurricane Armadura, Botas, Luvas, Calça | 4 | +5 a +7 | Normal | 5.8% |
| Dark Steel Armadura, Botas, Luvas, Calça | 4 | +5 a +7 | Excelente / Normal | 5.8% |
| Dark Phoenix Armadura, Elmo, Calça | 3 | — | Excellent | 4.3% |
| Grand Soul Armadura, Elmo, Calça | 3 | — | Excellent | 4.3% |
| Holy Spirit Armadura, Elmo, Calça | 3 | — | Excellent | 4.3% |
| Knight | 2 | +5 a +7 | Excelente / Normal | 2.9% |
| Arrow Viper | 2 | +5 a +7 | Excelente / Normal | 2.9% |
| Great Lord | 2 | +5 a +7 | Excelente / Normal | 2.9% |
| Dragon Escudo, Lança | 2 | — | Excellent | 2.9% |
| Storm Crow Armadura, Calça | 2 | — | Excellent | 2.9% |
| Thunder Hawk Botas, Luvas | 2 | — | Excellent | 2.9% |
| Outros (mais 25) | 36.2% |  |  |  |

### Maya’s Hands (as duas compartilham o mesmo pool) — 66 entradas, peso igual

| Família de drop | Itens | Nível | Tipo | Compartilhar |
| --- | --- | --- | --- | --- |
| Grand Soul Armadura, Botas, Luvas, Calça, Escudo | 5 | +4 a +6 | Excelente / Normal | 7.6% |
| Ashcrow Botas, Luvas, Elmo, Calça | 4 | +4 a +6 | Normal | 6.1% |
| Eclipse Botas, Luvas, Elmo, Calça | 4 | +4 a +6 | Normal | 6.1% |
| Iris Botas, Luvas, Elmo, Calça | 4 | +4 a +6 | Normal | 6.1% |
| Dark Phoenix Armadura, Botas, Luvas, Calça | 4 | +4 a +6 | Excelente / Normal | 6.1% |
| Holy Spirit Armadura, Botas, Luvas, Calça | 4 | +4 a +6 | Excelente / Normal | 6.1% |
| Black Dragon Botas, Luvas, Elmo, Calça | 4 | — | Excellent | 6.1% |
| Legendary Armadura, Calça, Cajado | 3 | — | Excellent | 4.5% |
| Valiant Botas, Luvas, Calça | 3 | +4 a +6 | Normal | 4.5% |
| Glorious Botas, Luvas, Calça | 3 | +4 a +6 | Normal | 4.5% |
| Adamantine Botas, Luvas, Calça | 3 | — | Excellent | 4.5% |
| Thunder Hawk Armadura, Calça | 2 | +4 a +6 | Normal | 3.0% |
| Dark Steel Armadura, Calça | 2 | +4 a +6 | Normal | 3.0% |
| Guardian Armadura, Calça | 2 | — | Excellent | 3.0% |
| Outros (mais 19) | 28.8% |  |  |  |

O pool de Nightmare é o equipamento tier 3 da Season 2–3 (sets Great Dragon, Dark Soul, Red Spirit, Hurricane, Dark Steel, Dark Phoenix, Grand Soul, Holy Spirit e as armas Knight Blade / Arrow Viper / Great Lord) em +5 a +7, metade delas excellent. As Hands dropam o tier abaixo (Black Dragon, Eclipse, Iris, Ashcrow, Valiant, Thunder Hawk, Legendary) em +4 a +6. O Pouch of Blessing que aparece durante o evento dropa asas e capas de 2º nível.

## Refining Stones e a Ligação com Harmony

| Item | Como conseguir | O que faz |
| --- | --- | --- |
| Gemstone | Monstros de Kanturu Ruins / Relics / Core | Refine com Elpis para virar um Jewel of Harmony (80% nesta configuração) |
| Lower Refining Stone | Funda um item normal com Elpis (20%) | Fortaleça uma opção de Harmony com Osbourne (20%) |
| Higher Refining Stone | Funda um item excellent com Elpis (80%) | Fortaleça uma opção de Harmony com Osbourne (50%) |

As tabelas completas de opções e todas as taxas estão na página Jewel of Harmony & Refining. O que o evento Kanturu adiciona é *acesso*: o Core é o mapa com mais Gemstones do jogo, e só fica aberto enquanto a torre está em seu estado de refinamento.

## Continue Lendo

| Guia | Por que ajuda |
| --- | --- |
| Jewel of Harmony & Refining | O que fazer com Gemstones e Refining Stones. |
| Mapa Kanturu | Mapas de Ruins, Relics e Core. |
| Todos os Bosses | Todos os chefes com mapa e drops. |
| Illusion Temple | O outro evento principal da Season 2. |

## Mapa Kanturu: Monstros, Mapa de Spawn & Drops

Kanturu (mapa 37) tem 12 tipos de monstros distribuídos em 223 pontos de spawn, com níveis de 80–129. O teleporte custa 9,000 zen e exige nível de personagem 160. Todos os números desta página vêm diretamente dos arquivos do servidor da Season 21, e o mapa de spawn abaixo é desenhado a partir dos próprios dados de terreno do mapa.

### Kanturu em 3D

Kanturu renderizado em 3D a partir do próprio terreno, texturas e arquivos de objetos do cliente do jogo.

### Mapa de Spawn de Kanturu

Todos os spawns de monstros em Kanturu, marcados no terreno do mapa. Pontos sólidos são spawns fixos, caixas com contorno são regiões de circulação. Áreas verdes são zonas seguras; áreas escuras são paredes e cenário.

Legenda de cores — ordenado por nível, do menor para o maior:  Splinter Wolf Lv 80 Iron Rider Lv 82 Satyros Lv 85 Blade Hunter Lv 88 Kentauros Lv 93 Gigantis Lv 98 Berserker Lv 100 Genocider Lv 105 Berserker Warrior Lv 123 Kentauros Warrior Lv 126 Gigantis Warrior Lv 128 Genocider Warrior Lv 129

### Como Chegar

| Propriedade | Valor |
| --- | --- |
| Nível mínimo | 160 |
| Custo do warp | 9,000 zen |

### Todos os 12 Monstros em Kanturu

Ordenado por nível. Vida, dano e defesa são os valores base do servidor antes de qualquer multiplicador específico do servidor.  Splinter Wolf
Lv 80 · 16,000 HP
310–340 dmg · 230 def Iron Rider
Lv 82 · 18,000 HP
335–365 dmg · 250 def Satyros
Lv 85 · 22,000 HP
365–395 dmg · 280 def Blade Hunter
Lv 88 · 32,000 HP
408–443 dmg · 315 def Kentauros
Lv 93 · 38,500 HP
470–505 dmg · 370 def Gigantis
Lv 98 · 43,000 HP
546–581 dmg · 430 def Berserker
Lv 100 · 44,370 HP
555–590 dmg · 443 def Genocider
Lv 105 · 48,500 HP
640–675 dmg · 515 def Berserker Warrior
Lv 123 · 184,370 HP
915–990 dmg · 543 def Kentauros Warrior
Lv 126 · 198,500 HP
970–1005 dmg · 570 def Gigantis Warrior
Lv 128 · 203,000 HP
1046–1181 dmg · 630 def Genocider Warrior
Lv 129 · 218,500 HP
1240–1375 dmg · 715 def

### Melhor Alvo para Experiência

O servidor armazena um `ExpLevel` por monstro, que determina a experiência concedida. Dividindo isso pela vida, você obtém a experiência por ponto de dano que precisa causar — o número que realmente decide onde você deve parar e grindar.

| Monstro | Lv | Valor de exp | HP | Exp por 1,000 HP | Spawns |
| --- | --- | --- | --- | --- | --- |
| Splinter Wolf | 80 | 167 | 16,000 | 10.4 | 23 |
| Iron Rider | 82 | 175 | 18,000 | 9.7 | 22 |
| Satyros | 85 | 188 | 22,000 | 8.5 | 26 |
| Blade Hunter | 88 | 201 | 32,000 | 6.3 | 23 |
| Kentauros | 93 | 224 | 38,500 | 5.8 | 14 |
| Genocider | 105 | 281 | 48,500 | 5.8 | 12 |
| Berserker | 100 | 257 | 44,370 | 5.8 | 30 |
| Gigantis | 98 | 247 | 43,000 | 5.7 | 10 |
| Berserker Warrior | 123 | 373 | 184,370 | 2.0 | 12 |
| Gigantis Warrior | 128 | 402 | 203,000 | 2.0 | 17 |
| Kentauros Warrior | 126 | 390 | 198,500 | 2.0 | 19 |
| Genocider Warrior | 129 | 407 | 218,500 | 1.9 | 15 |

Splinter Wolf é o kill mais eficiente neste mapa, com 10.4 exp por 1,000 HP — 5.6x melhor que Genocider Warrior, com 1.9. Com 23 pontos de spawn, também é fácil de encontrar. Leia isso como um ranking, não como números absolutos. Quase todo servidor privado reescreve as taxas de experiência, então os valores de exp aqui são os padrões não modificados da Season 21. A *ordem* da tabela sobrevive à maioria das mudanças de taxa; os números brutos não vão bater com o seu servidor.

### Tabelas de Drop – Direto dos Arquivos do Servidor

Cada monstro rola sua própria bag de itens. As tabelas abaixo mostram cada entrada dessa bag e sua fatia da bag — a chance de conseguir aquele item *quando o monstro chega a dropar algum item da bag*. Como um drop é decidido nesta configuração — cada kill roda uma roleta: cerca de 29.8% dos kills acertam a própria bag do monstro abaixo, 6.0% o pool raro compartilhado mais abaixo, 10.0% um pacote de zen, e aproximadamente 50% não dropam nada. Outros servidores reajustam essas faixas — as fatias da bag são a parte que se mantém.

### Splinter Wolf — 190 itens na bolsa

| Item | Nível do item | Fatia da bag | Chance por drop |
| --- | --- | --- | --- |
| Cookery Short Sword EXC | – | 0.97% | 1 em 103 |
| Crystal Sword EXC | +0–+5 | 0.97% | 1 em 103 |
| Master Scepter EXC | +0–+4 | 0.97% | 1 em 103 |
| Bluewing Crossbow EXC | – | 0.97% | 1 em 103 |
| Aquagold Crossbow EXC | +0–+6 | 0.97% | 1 em 103 |
| Staff of Resurrection EXC | +0–+2 | 0.97% | 1 em 103 |
| Ancient Stick EXC | +0–+4 | 0.97% | 1 em 103 |
| Ancient Helm EXC | +0–+2 | 0.97% | 1 em 103 |
| Storm Jahad Helm EXC | +0–+3 | 0.97% | 1 em 103 |
| Princie Helmet EXC | +0–+1 | 0.97% | 1 em 103 |
| Kenaz Hood EXC | +0–+4 | 0.97% | 1 em 103 |
| Storm Crow Armor EXC | +0–+4 | 0.97% | 1 em 103 |
| Adamantine Armor EXC | +0–+4 | 0.97% | 1 em 103 |
| Ashcrow Armor EXC | +0–+5 | 0.97% | 1 em 103 |
| Eclipse Armor EXC | +0–+5 | 0.97% | 1 em 103 |
| Iris Armor EXC | +0–+4 | 0.97% | 1 em 103 |
| Ancient Armor EXC | +0–+6 | 0.97% | 1 em 103 |
| Princie Armor EXC | +0–+3 | 0.97% | 1 em 103 |
| Storm Crow Pants EXC | +0–+2 | 0.97% | 1 em 103 |
| Adamantine Pants EXC | +0–+3 | 0.97% | 1 em 103 |
| Ashcrow Pants EXC | +0–+1 | 0.97% | 1 em 103 |
| Eclipse Pants EXC | – | 0.97% | 1 em 103 |
| Iris Pants EXC | +0–+3 | 0.97% | 1 em 103 |
| Ancient Pants EXC | +0–+6 | 0.97% | 1 em 103 |
| Storm Jahad Pants EXC | +0–+3 | 0.97% | 1 em 103 |
| Princie Pants EXC | +0–+3 | 0.97% | 1 em 103 |
| Storm Crow Gloves EXC | +0–+4 | 0.97% | 1 em 103 |
| Black Dragon Gloves EXC | +0–+6 | 0.97% | 1 em 103 |
| Grand Soul Gloves EXC | +0–+2 | 0.97% | 1 em 103 |
| Holy Spirit Gloves EXC | – | 0.97% | 1 em 103 |
| Dark Steel Gloves EXC | +0–+2 | 0.97% | 1 em 103 |
| Demonic Gloves EXC | +0–+4 | 0.97% | 1 em 103 |
| Kanaz Gloves EXC | – | 0.97% | 1 em 103 |
| Storm Crow Boots EXC | +0–+1 | 0.97% | 1 em 103 |
| Black Dragon Boots EXC | +0–+2 | 0.97% | 1 em 103 |
| Grand Soul Boots EXC | +0–+3 | 0.97% | 1 em 103 |
| Ashcrow Boots EXC | +0–+6 | 0.97% | 1 em 103 |
| Eclipse Boots EXC | +0–+6 | 0.97% | 1 em 103 |
| Iris Boots EXC | +0–+6 | 0.97% | 1 em 103 |
| Demonic Boots EXC | +0–+2 | 0.97% | 1 em 103 |
| … e mais 150 itens de baixo peso |  |  |  |

### Iron Rider — 193 itens na bolsa

| Item | Nível do item | Fatia da bag | Chance por drop |
| --- | --- | --- | --- |
| Sword of Destruction EXC | +0–+5 | 0.93% | 1 em 108 |
| Holy Storm Claws EXC | +0–+2 | 0.93% | 1 em 108 |
| Cookery Short Sword EXC | – | 0.93% | 1 em 108 |
| Crystal Sword EXC | +0–+1 | 0.93% | 1 em 108 |
| Master Scepter EXC | +0–+3 | 0.93% | 1 em 108 |
| Great Scepter EXC | +0–+1 | 0.93% | 1 em 108 |
| Aquagold Crossbow EXC | +0–+6 | 0.93% | 1 em 108 |
| Staff of Resurrection EXC | +0–+5 | 0.93% | 1 em 108 |
| Ancient Stick EXC | +0–+5 | 0.93% | 1 em 108 |
| Black Dragon Helm EXC | +0–+6 | 0.93% | 1 em 108 |
| Grand Soul Helm EXC | +0–+6 | 0.93% | 1 em 108 |
| Demonic Helm EXC | +0–+3 | 0.93% | 1 em 108 |
| Storm Jahad Helm EXC | +0–+6 | 0.93% | 1 em 108 |
| Princie Helmet EXC | +0–+3 | 0.93% | 1 em 108 |
| Kenaz Hood EXC | +0–+6 | 0.93% | 1 em 108 |
| Storm Crow Armor EXC | +0–+5 | 0.93% | 1 em 108 |
| Adamantine Armor EXC | +0–+2 | 0.93% | 1 em 108 |
| Ashcrow Armor EXC | +0–+4 | 0.93% | 1 em 108 |
| Eclipse Armor EXC | +0–+6 | 0.93% | 1 em 108 |
| Iris Armor EXC | +0–+1 | 0.93% | 1 em 108 |
| Ancient Armor EXC | – | 0.93% | 1 em 108 |
| Storm Jahad Armor EXC | +0–+3 | 0.93% | 1 em 108 |
| Princie Armor EXC | – | 0.93% | 1 em 108 |
| Storm Crow Pants EXC | +0–+1 | 0.93% | 1 em 108 |
| Adamantine Pants EXC | – | 0.93% | 1 em 108 |
| Ancient Pants EXC | +0–+4 | 0.93% | 1 em 108 |
| Storm Jahad Pants EXC | +0–+4 | 0.93% | 1 em 108 |
| Princie Pants EXC | +0–+5 | 0.93% | 1 em 108 |
| Storm Crow Gloves EXC | +0–+3 | 0.93% | 1 em 108 |
| Black Dragon Gloves EXC | – | 0.93% | 1 em 108 |
| Grand Soul Gloves EXC | +0–+5 | 0.93% | 1 em 108 |
| Holy Spirit Gloves EXC | – | 0.93% | 1 em 108 |
| Dark Steel Gloves EXC | +0–+5 | 0.93% | 1 em 108 |
| Demonic Gloves EXC | +0–+6 | 0.93% | 1 em 108 |
| Hirat Gloves EXC | +0–+4 | 0.93% | 1 em 108 |
| Sate Gloves EXC | – | 0.93% | 1 em 108 |
| Storm Crow Boots EXC | +0–+1 | 0.93% | 1 em 108 |
| Black Dragon Boots EXC | +0–+3 | 0.93% | 1 em 108 |
| Grand Soul Boots EXC | – | 0.93% | 1 em 108 |
| Holy Spirit Boots EXC | +0–+6 | 0.93% | 1 em 108 |
| … e mais 153 itens de baixo peso |  |  |  |

### Satyros — 189 itens na bolsa

| Item | Nível do item | Fatia da bag | Chance por drop |
| --- | --- | --- | --- |
| Sword of Destruction EXC | +0–+5 | 1.00% | 1 em 100 |
| Holy Storm Claws EXC | +0–+5 | 1.00% | 1 em 100 |
| Cookery Short Sword EXC | +0–+2 | 1.00% | 1 em 100 |
| Great Scepter EXC | +0–+5 | 1.00% | 1 em 100 |
| Pluma Lance EXC | +0–+2 | 1.00% | 1 em 100 |
| Saint Crossbow EXC | +0–+6 | 1.00% | 1 em 100 |
| Ancient Stick EXC | +0–+3 | 1.00% | 1 em 100 |
| Black Dragon Helm EXC | +0–+1 | 1.00% | 1 em 100 |
| Grand Soul Helm EXC | +0–+4 | 1.00% | 1 em 100 |
| Holy Spirit Helm EXC | +0–+4 | 1.00% | 1 em 100 |
| Demonic Helm EXC | +0–+5 | 1.00% | 1 em 100 |
| Kenaz Hood EXC | +0–+4 | 1.00% | 1 em 100 |
| Storm Crow Armor EXC | +0–+1 | 1.00% | 1 em 100 |
| Adamantine Armor EXC | +0–+5 | 1.00% | 1 em 100 |
| Ashcrow Armor EXC | +0–+2 | 1.00% | 1 em 100 |
| Eclipse Armor EXC | – | 1.00% | 1 em 100 |
| Iris Armor EXC | +0–+2 | 1.00% | 1 em 100 |
| Ancient Armor EXC | +0–+2 | 1.00% | 1 em 100 |
| Storm Jahad Armor EXC | +0–+5 | 1.00% | 1 em 100 |
| Princie Armor EXC | +0–+5 | 1.00% | 1 em 100 |
| Storm Crow Pants EXC | +0–+2 | 1.00% | 1 em 100 |
| Black Dragon Pants EXC | +0–+6 | 1.00% | 1 em 100 |
| Storm Jahad Pants EXC | – | 1.00% | 1 em 100 |
| Princie Pants EXC | +0–+5 | 1.00% | 1 em 100 |
| Kanaz Pants EXC | +0–+1 | 1.00% | 1 em 100 |
| Black Dragon Gloves EXC | – | 1.00% | 1 em 100 |
| Red Spirit Gloves EXC | +0–+2 | 1.00% | 1 em 100 |
| Dark Steel Gloves EXC | +0–+4 | 1.00% | 1 em 100 |
| Hirat Gloves EXC | +0–+6 | 1.00% | 1 em 100 |
| Sate Gloves EXC | +0–+2 | 1.00% | 1 em 100 |
| Black Dragon Boots EXC | +0–+5 | 1.00% | 1 em 100 |
| Grand Soul Boots EXC | +0–+3 | 1.00% | 1 em 100 |
| Holy Spirit Boots EXC | – | 1.00% | 1 em 100 |
| Dark Steel Boots EXC | +0–+5 | 1.00% | 1 em 100 |
| Demonic Boots EXC | +0–+4 | 1.00% | 1 em 100 |
| Piercing Groove Boots EXC | +0–+3 | 1.00% | 1 em 100 |
| Hirat Boots EXC | +0–+1 | 1.00% | 1 em 100 |
| Sate Boots EXC | +0–+2 | 1.00% | 1 em 100 |
| Kanaz Boots EXC | +0–+1 | 1.00% | 1 em 100 |
| Orb of Anger Blow | – | 1.00% | 1 em 100 |
| … e mais 149 itens de baixo peso |  |  |  |

### Blade Hunter — 183 itens na bolsa

| Item | Nível do item | Fatia da bag | Chance por drop |
| --- | --- | --- | --- |
| Sword of Destruction EXC | +0–+6 | 1.12% | 1 em 89 |
| Holy Storm Claws EXC | +0–+6 | 1.12% | 1 em 89 |
| Cookery Short Sword EXC | – | 1.12% | 1 em 89 |
| Great Scepter EXC | – | 1.12% | 1 em 89 |
| Pluma Lance EXC | +0–+1 | 1.12% | 1 em 89 |
| Vis Lance EXC | +0–+2 | 1.12% | 1 em 89 |
| Saint Crossbow EXC | – | 1.12% | 1 em 89 |
| Ancient Stick EXC | +0–+6 | 1.12% | 1 em 89 |
| Black Dragon Helm EXC | +0–+5 | 1.12% | 1 em 89 |
| Grand Soul Helm EXC | +0–+4 | 1.12% | 1 em 89 |
| Holy Spirit Helm EXC | +0–+2 | 1.12% | 1 em 89 |
| Dark Steel Mask EXC | +0–+3 | 1.12% | 1 em 89 |
| Demonic Helm EXC | +0–+3 | 1.12% | 1 em 89 |
| Kenaz Hood EXC | +0–+4 | 1.12% | 1 em 89 |
| Storm Crow Armor EXC | +0–+5 | 1.12% | 1 em 89 |
| Adamantine Armor EXC | +0–+3 | 1.12% | 1 em 89 |
| Storm Jahad Armor EXC | +0–+1 | 1.12% | 1 em 89 |
| Princie Armor EXC | +0–+3 | 1.12% | 1 em 89 |
| Black Dragon Pants EXC | +0–+5 | 1.12% | 1 em 89 |
| Grand Soul Pants EXC | +0–+2 | 1.12% | 1 em 89 |
| Holy Spirit Pants EXC | +0–+1 | 1.12% | 1 em 89 |
| Demonic Pants EXC | +0–+2 | 1.12% | 1 em 89 |
| Storm Jahad Pants EXC | +0–+4 | 1.12% | 1 em 89 |
| Kanaz Pants EXC | +0–+4 | 1.12% | 1 em 89 |
| Black Dragon Gloves EXC | +0–+5 | 1.12% | 1 em 89 |
| Dark Phoenix Gloves EXC | +0–+4 | 1.12% | 1 em 89 |
| Thunder Hawk Gloves EXC | +0–+1 | 1.12% | 1 em 89 |
| Dark Soul Gloves EXC | +0–+4 | 1.12% | 1 em 89 |
| Red Spirit Gloves EXC | – | 1.12% | 1 em 89 |
| Hirat Gloves EXC | +0–+1 | 1.12% | 1 em 89 |
| Sate Gloves EXC | +0–+2 | 1.12% | 1 em 89 |
| Black Dragon Boots EXC | +0–+5 | 1.12% | 1 em 89 |
| Grand Soul Boots EXC | +0–+6 | 1.12% | 1 em 89 |
| Holy Spirit Boots EXC | +0–+2 | 1.12% | 1 em 89 |
| Red Spirit Boots EXC | – | 1.12% | 1 em 89 |
| Dark Steel Boots EXC | +0–+2 | 1.12% | 1 em 89 |
| Demonic Boots EXC | +0–+6 | 1.12% | 1 em 89 |
| Piercing Groove Boots EXC | +0–+1 | 1.12% | 1 em 89 |
| Hirat Boots EXC | +0–+5 | 1.12% | 1 em 89 |
| Sate Boots EXC | +0–+1 | 1.12% | 1 em 89 |
| … e mais 143 itens de baixo peso |  |  |  |

### Kentauros — 172 itens na bolsa

| Item | Nível do item | Fatia da bag | Chance por drop |
| --- | --- | --- | --- |
| Sword of Destruction EXC | +0–+6 | 1.08% | 1 em 93 |
| Holy Storm Claws EXC | +0–+5 | 1.08% | 1 em 93 |
| Elemental Mace EXC | +0–+6 | 1.08% | 1 em 93 |
| Great Scepter EXC | +0–+5 | 1.08% | 1 em 93 |
| Dragon Spear EXC | +0–+2 | 1.08% | 1 em 93 |
| Pluma Lance EXC | +0–+5 | 1.08% | 1 em 93 |
| Vis Lance EXC | – | 1.08% | 1 em 93 |
| Saint Crossbow EXC | – | 1.08% | 1 em 93 |
| Celestial Bow EXC | +0–+4 | 1.08% | 1 em 93 |
| Staff of Destruction EXC | – | 1.08% | 1 em 93 |
| Black Dragon Helm EXC | +0–+1 | 1.08% | 1 em 93 |
| Dark Phoenix Helm EXC | +0–+1 | 1.08% | 1 em 93 |
| Grand Soul Helm EXC | +0–+4 | 1.08% | 1 em 93 |
| Holy Spirit Helm EXC | +0–+4 | 1.08% | 1 em 93 |
| Red Spirit Helm EXC | +0–+4 | 1.08% | 1 em 93 |
| Dark Steel Mask EXC | – | 1.08% | 1 em 93 |
| Demonic Helm EXC | +0–+2 | 1.08% | 1 em 93 |
| Piercing Groove Helm EXC | +0–+4 | 1.08% | 1 em 93 |
| Hirat Helmet EXC | +0–+5 | 1.08% | 1 em 93 |
| Sate Helmet EXC | +0–+3 | 1.08% | 1 em 93 |
| Black Dragon Armor EXC | +0–+4 | 1.08% | 1 em 93 |
| Grand Soul Armor EXC | +0–+3 | 1.08% | 1 em 93 |
| Holy Spirit Armor EXC | +0–+2 | 1.08% | 1 em 93 |
| Demonic Armor EXC | +0–+5 | 1.08% | 1 em 93 |
| Storm Jahad Armor EXC | +0–+5 | 1.08% | 1 em 93 |
| Kanaz Armor EXC | +0–+5 | 1.08% | 1 em 93 |
| Black Dragon Pants EXC | +0–+1 | 1.08% | 1 em 93 |
| Grand Soul Pants EXC | +0–+2 | 1.08% | 1 em 93 |
| Holy Spirit Pants EXC | +0–+5 | 1.08% | 1 em 93 |
| Dark Steel Pants EXC | +0–+4 | 1.08% | 1 em 93 |
| Demonic Pants EXC | +0–+4 | 1.08% | 1 em 93 |
| Kanaz Pants EXC | +0–+1 | 1.08% | 1 em 93 |
| Dark Phoenix Gloves EXC | – | 1.08% | 1 em 93 |
| Thunder Hawk Gloves EXC | +0–+4 | 1.08% | 1 em 93 |
| Dark Soul Gloves EXC | +0–+6 | 1.08% | 1 em 93 |
| Red Spirit Gloves EXC | +0–+3 | 1.08% | 1 em 93 |
| Dark Master Gloves EXC | +0–+6 | 1.08% | 1 em 93 |
| Valiant Gloves EXC | +0–+6 | 1.08% | 1 em 93 |
| Glorious Gloves EXC | +0–+4 | 1.08% | 1 em 93 |
| Hirat Gloves EXC | +0–+2 | 1.08% | 1 em 93 |
| … e mais 132 itens de baixo peso |  |  |  |

### Gigantis — 167 itens na bolsa

| Item | Nível do item | Fatia da bag | Chance por drop |
| --- | --- | --- | --- |
| Elemental Mace EXC | +0–+2 | 1.24% | 1 em 81 |
| Lord Scepter EXC | – | 1.24% | 1 em 81 |
| Dragon Spear EXC | +0–+6 | 1.24% | 1 em 81 |
| Vis Lance EXC | +0–+3 | 1.24% | 1 em 81 |
| Celestial Bow EXC | +0–+4 | 1.24% | 1 em 81 |
| Staff of Destruction EXC | +0–+2 | 1.24% | 1 em 81 |
| Dark Phoenix Helm EXC | +0–+3 | 1.24% | 1 em 81 |
| Red Spirit Helm EXC | +0–+2 | 1.24% | 1 em 81 |
| Dark Steel Mask EXC | +0–+4 | 1.24% | 1 em 81 |
| Glorious Mask EXC | +0–+3 | 1.24% | 1 em 81 |
| Piercing Groove Helm EXC | +0–+6 | 1.24% | 1 em 81 |
| Hirat Helmet EXC | – | 1.24% | 1 em 81 |
| Sate Helmet EXC | +0–+2 | 1.24% | 1 em 81 |
| Black Dragon Armor EXC | +0–+6 | 1.24% | 1 em 81 |
| Grand Soul Armor EXC | +0–+3 | 1.24% | 1 em 81 |
| Holy Spirit Armor EXC | +0–+4 | 1.24% | 1 em 81 |
| Dark Steel Armor EXC | +0–+1 | 1.24% | 1 em 81 |
| Demonic Armor EXC | +0–+4 | 1.24% | 1 em 81 |
| Kanaz Armor EXC | +0–+5 | 1.24% | 1 em 81 |
| Dark Phoenix Pants EXC | +0–+6 | 1.24% | 1 em 81 |
| Grand Soul Pants EXC | +0–+6 | 1.24% | 1 em 81 |
| Holy Spirit Pants EXC | +0–+5 | 1.24% | 1 em 81 |
| Dark Steel Pants EXC | +0–+4 | 1.24% | 1 em 81 |
| Demonic Pants EXC | +0–+6 | 1.24% | 1 em 81 |
| Piercing Groove Pants EXC | +0–+5 | 1.24% | 1 em 81 |
| Hirat Pants EXC | +0–+1 | 1.24% | 1 em 81 |
| Sate Pants EXC | +0–+2 | 1.24% | 1 em 81 |
| Dark Phoenix Gloves EXC | +0–+1 | 1.24% | 1 em 81 |
| Thunder Hawk Gloves EXC | +0–+6 | 1.24% | 1 em 81 |
| Great Dragon Gloves EXC | +0–+1 | 1.24% | 1 em 81 |
| Dark Soul Gloves EXC | +0–+3 | 1.24% | 1 em 81 |
| Dark Master Gloves EXC | +0–+5 | 1.24% | 1 em 81 |
| Valiant Gloves EXC | +0–+1 | 1.24% | 1 em 81 |
| Glorious Gloves EXC | +0–+3 | 1.24% | 1 em 81 |
| Nightwing Gloves EXC | +0–+6 | 1.24% | 1 em 81 |
| Dark Phoenix Boots EXC | – | 1.24% | 1 em 81 |
| Thunder Hawk Boots EXC | +0–+2 | 1.24% | 1 em 81 |
| Great Dragon Boots EXC | – | 1.24% | 1 em 81 |
| Dark Soul Boots EXC | – | 1.24% | 1 em 81 |
| Red Spirit Boots EXC | +0–+2 | 1.24% | 1 em 81 |
| … e mais 127 entradas de baixo peso |  |  |  |

### Berserker — 190 itens na bolsa

| Item | Nível do item | Fatia da bag | Chance por drop |
| --- | --- | --- | --- |
| Rune Blade EXC | +0–+2 | 0.93% | 1 em 108 |
| Elemental Mace EXC | – | 0.93% | 1 em 108 |
| Lord Scepter EXC | +0–+6 | 0.93% | 1 em 108 |
| Dragon Spear EXC | +0–+2 | 0.93% | 1 em 108 |
| Celestial Bow EXC | +0–+1 | 0.93% | 1 em 108 |
| Great Reign Crossbow EXC | +0–+5 | 0.93% | 1 em 108 |
| Staff of Destruction EXC | +0–+5 | 0.93% | 1 em 108 |
| Dragon Soul Staff EXC | +0–+4 | 0.93% | 1 em 108 |
| Demonic Stick EXC | +0–+3 | 0.93% | 1 em 108 |
| Dark Phoenix Helm EXC | +0–+2 | 0.93% | 1 em 108 |
| Red Spirit Helm EXC | +0–+1 | 0.93% | 1 em 108 |
| Glorious Mask EXC | +0–+6 | 0.93% | 1 em 108 |
| Piercing Groove Helm EXC | +0–+4 | 0.93% | 1 em 108 |
| Hirat Helmet EXC | – | 0.93% | 1 em 108 |
| Sate Helmet EXC | +0–+6 | 0.93% | 1 em 108 |
| Nightwing Helm EXC | – | 0.93% | 1 em 108 |
| Frere Helmet EXC | +0–+1 | 0.93% | 1 em 108 |
| Black Dragon Armor EXC | +0–+1 | 0.93% | 1 em 108 |
| Dark Phoenix Armor EXC | +0–+1 | 0.93% | 1 em 108 |
| Grand Soul Armor EXC | +0–+2 | 0.93% | 1 em 108 |
| Holy Spirit Armor EXC | – | 0.93% | 1 em 108 |
| Dark Steel Armor EXC | +0–+3 | 0.93% | 1 em 108 |
| Demonic Armor EXC | +0–+2 | 0.93% | 1 em 108 |
| Kanaz Armor EXC | – | 0.93% | 1 em 108 |
| Frere Armor EXC | +0–+3 | 0.93% | 1 em 108 |
| Dark Phoenix Pants EXC | +0–+3 | 0.93% | 1 em 108 |
| Holy Spirit Pants EXC | +0–+1 | 0.93% | 1 em 108 |
| Thunder Hawk Pants EXC | – | 0.93% | 1 em 108 |
| Red Spirit Pants EXC | – | 0.93% | 1 em 108 |
| Dark Steel Pants EXC | +0–+4 | 0.93% | 1 em 108 |
| Piercing Groove Pants EXC | +0–+2 | 0.93% | 1 em 108 |
| Hirat Pants EXC | +0–+3 | 0.93% | 1 em 108 |
| Sate Pants EXC | +0–+1 | 0.93% | 1 em 108 |
| Frere Pants EXC | +0–+5 | 0.93% | 1 em 108 |
| Thunder Hawk Gloves EXC | +0–+2 | 0.93% | 1 em 108 |
| Great Dragon Gloves EXC | +0–+4 | 0.93% | 1 em 108 |
| Dark Master Gloves EXC | – | 0.93% | 1 em 108 |
| Valiant Gloves EXC | +0–+3 | 0.93% | 1 em 108 |
| Glorious Gloves EXC | – | 0.93% | 1 em 108 |
| Nightwing Gloves EXC | +0–+4 | 0.93% | 1 em 108 |
| … e mais 150 itens de baixo peso |  |  |  |

### Genocider — 177 itens na bolsa

| Item | Nível do item | Fatia da bag | Chance por drop |
| --- | --- | --- | --- |
| Dark Breaker EXC | +0–+3 | 1.16% | 1 em 86 |
| Thunder Blade EXC | +0–+4 | 1.16% | 1 em 86 |
| Rune Blade EXC | +0–+5 | 1.16% | 1 em 86 |
| Piercing Blade Glove EXC | – | 1.16% | 1 em 86 |
| Lord Scepter EXC | +0–+1 | 1.16% | 1 em 86 |
| Great Reign Crossbow EXC | +0–+6 | 1.16% | 1 em 86 |
| Dragon Soul Staff EXC | +0–+4 | 1.16% | 1 em 86 |
| Demonic Stick EXC | – | 1.16% | 1 em 86 |
| Great Dragon Helm EXC | +0–+5 | 1.16% | 1 em 86 |
| Red Spirit Helm EXC | – | 1.16% | 1 em 86 |
| Glorious Mask EXC | +0–+2 | 1.16% | 1 em 86 |
| Nightwing Helm EXC | +0–+2 | 1.16% | 1 em 86 |
| Frere Helmet EXC | – | 1.16% | 1 em 86 |
| Dark Phoenix Armor EXC | +0–+4 | 1.16% | 1 em 86 |
| Dark Steel Armor EXC | – | 1.16% | 1 em 86 |
| Valiant Armor EXC | +0–+1 | 1.16% | 1 em 86 |
| Glorious Armor EXC | +0–+2 | 1.16% | 1 em 86 |
| Piercing Groove Armor EXC | +0–+3 | 1.16% | 1 em 86 |
| Hirat Armor EXC | +0–+4 | 1.16% | 1 em 86 |
| Sate Armor EXC | +0–+2 | 1.16% | 1 em 86 |
| Frere Armor EXC | – | 1.16% | 1 em 86 |
| Dark Phoenix Pants EXC | – | 1.16% | 1 em 86 |
| Thunder Hawk Pants EXC | +0–+3 | 1.16% | 1 em 86 |
| Red Spirit Pants EXC | +0–+5 | 1.16% | 1 em 86 |
| Valiant Pants EXC | – | 1.16% | 1 em 86 |
| Glorious Pants EXC | +0–+2 | 1.16% | 1 em 86 |
| Piercing Groove Pants EXC | – | 1.16% | 1 em 86 |
| Hirat Pants EXC | +0–+1 | 1.16% | 1 em 86 |
| Sate Pants EXC | +0–+1 | 1.16% | 1 em 86 |
| Frere Pants EXC | +0–+3 | 1.16% | 1 em 86 |
| Great Dragon Gloves EXC | +0–+1 | 1.16% | 1 em 86 |
| Hurricane Gloves EXC | +0–+6 | 1.16% | 1 em 86 |
| Nightwing Gloves EXC | +0–+2 | 1.16% | 1 em 86 |
| Frere Gloves EXC | +0–+3 | 1.16% | 1 em 86 |
| Dark Phoenix Boots EXC | – | 1.16% | 1 em 86 |
| Great Dragon Boots EXC | +0–+3 | 1.16% | 1 em 86 |
| Dark Soul Boots EXC | – | 1.16% | 1 em 86 |
| Dark Master Boots EXC | +0–+6 | 1.16% | 1 em 86 |
| Valiant Boots EXC | +0–+1 | 1.16% | 1 em 86 |
| Glorious Boots EXC | +0–+6 | 1.16% | 1 em 86 |
| … e mais 137 itens de baixo peso |  |  |  |

### Berserker Warrior — 117 itens na bolsa

| Item | Nível do item | Fatia da bag | Chance por drop |
| --- | --- | --- | --- |
| Daybreak EXC | +0–+2 | 7.44% | 1 em 13 |
| Sword Dancer EXC | +0–+6 | 7.44% | 1 em 13 |
| Dark Soul Armor EXC | +0–+6 | 7.44% | 1 em 13 |
| Dark Master Armor EXC | +0–+6 | 7.44% | 1 em 13 |
| Great Dragon Pants EXC | +0–+3 | 7.44% | 1 em 13 |
| Dark Soul Pants EXC | +0–+4 | 7.44% | 1 em 13 |
| Hurricane Pants EXC | +0–+2 | 7.44% | 1 em 13 |
| Night Wing Pants EXC | +0–+1 | 7.44% | 1 em 13 |
| Innovation Parchment | – | 7.44% | 1 em 13 |
| Bone Blade EXC | – | 0.63% | 1 em 159 |
| Explosion Blade EXC | – | 0.63% | 1 em 159 |
| Phoenix Soul Star EXC | – | 0.63% | 1 em 159 |
| Soleil Scepter EXC | – | 0.63% | 1 em 159 |
| Sylph Wind Bow EXC | – | 0.63% | 1 em 159 |
| Grand Viper Staff EXC | – | 0.63% | 1 em 159 |
| Storm Blitz Stick EXC | – | 0.63% | 1 em 159 |
| Dragon Knight Helm EXC | – | 0.63% | 1 em 159 |
| Venom Mist Helm EXC | – | 0.63% | 1 em 159 |
| Sylphid Ray Helm EXC | – | 0.63% | 1 em 159 |
| Sunlight Mask EXC | – | 0.63% | 1 em 159 |
| Storm Blitz Helm EXC | – | 0.63% | 1 em 159 |
| Phoenix Soul Helmet EXC | – | 0.63% | 1 em 159 |
| Dragon Knight Armor EXC | – | 0.63% | 1 em 159 |
| Venom Mist Armor EXC | – | 0.63% | 1 em 159 |
| Sylphid Ray Armor EXC | – | 0.63% | 1 em 159 |
| Volcano Armor EXC | – | 0.63% | 1 em 159 |
| Sunlight Armor EXC | – | 0.63% | 1 em 159 |
| Storm Blitz Armor EXC | – | 0.63% | 1 em 159 |
| Phoenix Soul Armor EXC | – | 0.63% | 1 em 159 |
| Dragon Knight Pants EXC | – | 0.63% | 1 em 159 |
| Venom Mist Pants EXC | – | 0.63% | 1 em 159 |
| Sylphid Ray Pants EXC | – | 0.63% | 1 em 159 |
| Volcano Pants EXC | – | 0.63% | 1 em 159 |
| Sunlight Pants EXC | – | 0.63% | 1 em 159 |
| Storm Blitz Pants EXC | – | 0.63% | 1 em 159 |
| Phoenix Soul Pants EXC | – | 0.63% | 1 em 159 |
| Dragon Knight Gloves EXC | – | 0.63% | 1 em 159 |
| Venom Mist Gloves EXC | – | 0.63% | 1 em 159 |
| Sylphid Ray Gloves EXC | – | 0.63% | 1 em 159 |
| Volcano Gloves EXC | – | 0.63% | 1 em 159 |
| … e mais 77 entradas de baixo peso |  |  |  |

### Kentauros Warrior — 117 itens na bolsa

| Item | Nível do item | Fatia da bag | Chance por drop |
| --- | --- | --- | --- |
| Daybreak EXC | – | 8.38% | 1 em 12 |
| Sword Dancer EXC | +0–+2 | 8.38% | 1 em 12 |
| Great Dragon Armor EXC | – | 8.38% | 1 em 12 |
| Dark Soul Armor EXC | +0–+4 | 8.38% | 1 em 12 |
| Dark Master Armor EXC | +0–+5 | 8.38% | 1 em 12 |
| Dark Soul Pants EXC | +0–+6 | 8.38% | 1 em 12 |
| Hurricane Pants EXC | – | 8.38% | 1 em 12 |
| Night Wing Pants EXC | – | 8.38% | 1 em 12 |
| Bone Blade EXC | – | 0.63% | 1 em 159 |
| Explosion Blade EXC | – | 0.63% | 1 em 159 |
| Phoenix Soul Star EXC | – | 0.63% | 1 em 159 |
| Soleil Scepter EXC | – | 0.63% | 1 em 159 |
| Sylph Wind Bow EXC | – | 0.63% | 1 em 159 |
| Grand Viper Staff EXC | – | 0.63% | 1 em 159 |
| Storm Blitz Stick EXC | – | 0.63% | 1 em 159 |
| Dragon Knight Helm EXC | – | 0.63% | 1 em 159 |
| Venom Mist Helm EXC | – | 0.63% | 1 em 159 |
| Sylphid Ray Helm EXC | – | 0.63% | 1 em 159 |
| Sunlight Mask EXC | – | 0.63% | 1 em 159 |
| Storm Blitz Helm EXC | – | 0.63% | 1 em 159 |
| Phoenix Soul Helmet EXC | – | 0.63% | 1 em 159 |
| Dragon Knight Armor EXC | – | 0.63% | 1 em 159 |
| Venom Mist Armor EXC | – | 0.63% | 1 em 159 |
| Sylphid Ray Armor EXC | – | 0.63% | 1 em 159 |
| Volcano Armor EXC | – | 0.63% | 1 em 159 |
| Sunlight Armor EXC | – | 0.63% | 1 em 159 |
| Storm Blitz Armor EXC | – | 0.63% | 1 em 159 |
| Phoenix Soul Armor EXC | – | 0.63% | 1 em 159 |
| Dragon Knight Pants EXC | – | 0.63% | 1 em 159 |
| Venom Mist Pants EXC | – | 0.63% | 1 em 159 |
| Sylphid Ray Pants EXC | – | 0.63% | 1 em 159 |
| Volcano Pants EXC | – | 0.63% | 1 em 159 |
| Sunlight Pants EXC | – | 0.63% | 1 em 159 |
| Storm Blitz Pants EXC | – | 0.63% | 1 em 159 |
| Phoenix Soul Pants EXC | – | 0.63% | 1 em 159 |
| Dragon Knight Gloves EXC | – | 0.63% | 1 em 159 |
| Venom Mist Gloves EXC | – | 0.63% | 1 em 159 |
| Sylphid Ray Gloves EXC | – | 0.63% | 1 em 159 |
| Volcano Gloves EXC | – | 0.63% | 1 em 159 |
| Sunlight Gloves EXC | – | 0.63% | 1 em 159 |
| … e mais 77 entradas de baixo peso |  |  |  |

### Gigantis Warrior — 108 itens na bolsa

| Item | Nível do item | Fatia da bag | Chance por drop |
| --- | --- | --- | --- |
| Great Dragon Armor EXC | +0–+4 | 8.38% | 1 em 12 |
| Dark Soul Armor EXC | +0–+1 | 8.38% | 1 em 12 |
| Hurricane Armor EXC | – | 8.38% | 1 em 12 |
| Dark Master Armor EXC | +0–+2 | 8.38% | 1 em 12 |
| Nightwing Armor EXC | – | 8.38% | 1 em 12 |
| Dark Soul Pants EXC | +0–+1 | 8.38% | 1 em 12 |
| Hurricane Pants EXC | +0–+1 | 8.38% | 1 em 12 |
| Orb of Summoning | – | 8.38% | 1 em 12 |
| Bone Blade EXC | – | 0.63% | 1 em 159 |
| Explosion Blade EXC | – | 0.63% | 1 em 159 |
| Phoenix Soul Star EXC | – | 0.63% | 1 em 159 |
| Soleil Scepter EXC | – | 0.63% | 1 em 159 |
| Sylph Wind Bow EXC | – | 0.63% | 1 em 159 |
| Grand Viper Staff EXC | – | 0.63% | 1 em 159 |
| Storm Blitz Stick EXC | – | 0.63% | 1 em 159 |
| Dragon Knight Helm EXC | – | 0.63% | 1 em 159 |
| Venom Mist Helm EXC | – | 0.63% | 1 em 159 |
| Sylphid Ray Helm EXC | – | 0.63% | 1 em 159 |
| Sunlight Mask EXC | – | 0.63% | 1 em 159 |
| Storm Blitz Helm EXC | – | 0.63% | 1 em 159 |
| Phoenix Soul Helmet EXC | – | 0.63% | 1 em 159 |
| Dragon Knight Armor EXC | – | 0.63% | 1 em 159 |
| Venom Mist Armor EXC | – | 0.63% | 1 em 159 |
| Sylphid Ray Armor EXC | – | 0.63% | 1 em 159 |
| Volcano Armor EXC | – | 0.63% | 1 em 159 |
| Sunlight Armor EXC | – | 0.63% | 1 em 159 |
| Storm Blitz Armor EXC | – | 0.63% | 1 em 159 |
| Phoenix Soul Armor EXC | – | 0.63% | 1 em 159 |
| Dragon Knight Pants EXC | – | 0.63% | 1 em 159 |
| Venom Mist Pants EXC | – | 0.63% | 1 em 159 |
| Sylphid Ray Pants EXC | – | 0.63% | 1 em 159 |
| Volcano Pants EXC | – | 0.63% | 1 em 159 |
| Sunlight Pants EXC | – | 0.63% | 1 em 159 |
| Storm Blitz Pants EXC | – | 0.63% | 1 em 159 |
| Phoenix Soul Pants EXC | – | 0.63% | 1 em 159 |
| Dragon Knight Gloves EXC | – | 0.63% | 1 em 159 |
| Venom Mist Gloves EXC | – | 0.63% | 1 em 159 |
| Sylphid Ray Gloves EXC | – | 0.63% | 1 em 159 |
| Volcano Gloves EXC | – | 0.63% | 1 em 159 |
| Sunlight Gloves EXC | – | 0.63% | 1 em 159 |
| … e mais 68 entradas de baixo peso |  |  |  |

### Genocider Warrior — 103 itens na bolsa

| Item | Nível do item | Fatia da bag | Chance por drop |
| --- | --- | --- | --- |
| Great Dragon Armor EXC | +0–+4 | 9.57% | 1 em 10 |
| Dark Soul Armor EXC | +0–+4 | 9.57% | 1 em 10 |
| Hurricane Armor EXC | +0–+3 | 9.57% | 1 em 10 |
| Dark Master Armor EXC | +0–+2 | 9.57% | 1 em 10 |
| Nightwing Armor EXC | +0–+2 | 9.57% | 1 em 10 |
| Dark Soul Pants EXC | – | 9.57% | 1 em 10 |
| Hurricane Pants EXC | +0–+3 | 9.57% | 1 em 10 |
| Bone Blade EXC | – | 0.63% | 1 em 159 |
| Explosion Blade EXC | – | 0.63% | 1 em 159 |
| Phoenix Soul Star EXC | – | 0.63% | 1 em 159 |
| Soleil Scepter EXC | – | 0.63% | 1 em 159 |
| Sylph Wind Bow EXC | – | 0.63% | 1 em 159 |
| Grand Viper Staff EXC | – | 0.63% | 1 em 159 |
| Storm Blitz Stick EXC | – | 0.63% | 1 em 159 |
| Dragon Knight Helm EXC | – | 0.63% | 1 em 159 |
| Venom Mist Helm EXC | – | 0.63% | 1 em 159 |
| Sylphid Ray Helm EXC | – | 0.63% | 1 em 159 |
| Sunlight Mask EXC | – | 0.63% | 1 em 159 |
| Storm Blitz Helm EXC | – | 0.63% | 1 em 159 |
| Phoenix Soul Helmet EXC | – | 0.63% | 1 em 159 |
| Dragon Knight Armor EXC | – | 0.63% | 1 em 159 |
| Venom Mist Armor EXC | – | 0.63% | 1 em 159 |
| Sylphid Ray Armor EXC | – | 0.63% | 1 em 159 |
| Volcano Armor EXC | – | 0.63% | 1 em 159 |
| Sunlight Armor EXC | – | 0.63% | 1 em 159 |
| Storm Blitz Armor EXC | – | 0.63% | 1 em 159 |
| Phoenix Soul Armor EXC | – | 0.63% | 1 em 159 |
| Dragon Knight Pants EXC | – | 0.63% | 1 em 159 |
| Venom Mist Pants EXC | – | 0.63% | 1 em 159 |
| Sylphid Ray Pants EXC | – | 0.63% | 1 em 159 |
| Volcano Pants EXC | – | 0.63% | 1 em 159 |
| Sunlight Pants EXC | – | 0.63% | 1 em 159 |
| Storm Blitz Pants EXC | – | 0.63% | 1 em 159 |
| Phoenix Soul Pants EXC | – | 0.63% | 1 em 159 |
| Dragon Knight Gloves EXC | – | 0.63% | 1 em 159 |
| Venom Mist Gloves EXC | – | 0.63% | 1 em 159 |
| Sylphid Ray Gloves EXC | – | 0.63% | 1 em 159 |
| Volcano Gloves EXC | – | 0.63% | 1 em 159 |
| Sunlight Gloves EXC | – | 0.63% | 1 em 159 |
| Storm Blitz Gloves EXC | – | 0.63% | 1 em 159 |
| … e mais 63 itens de baixo peso |  |  |  |

### Mapa Kanturu: Monstros, Mapa de Spawn & Drops: tabela de status completa, resistências & coordenadas de spawn

#### Tabela Completa de Status

Tudo que o arquivo do servidor registra para cada monstro deste mapa.

| Monstro | Lv | HP | Dano | Def | M.Def | Taxa de ataque | Bloqueio | Alcance | Respawn | Spawns |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Splinter Wolf | 80 | 16,000 | 310–340 | 230 | 230 | 460 | 163 | 2 | 10s | 23 |
| Iron Rider | 82 | 18,000 | 335–365 | 250 | 250 | 490 | 168 | 2 | 10s | 22 |
| Satyros | 85 | 22,000 | 365–395 | 280 | 280 | 540 | 177 | 2 | 10s | 26 |
| Blade Hunter | 88 | 32,000 | 408–443 | 315 | 315 | 587 | 195 | 1 | 10s | 23 |
| Kentauros | 93 | 38,500 | 470–505 | 370 | 370 | 645 | 220 | 4 | 10s | 14 |
| Gigantis | 98 | 43,000 | 546–581 | 430 | 430 | 715 | 250 | 2 | 10s | 10 |
| Berserker | 100 | 44,370 | 555–590 | 443 | 443 | 728 | 255 | 2 | 10s | 30 |
| Genocider | 105 | 48,500 | 640–675 | 515 | 515 | 810 | 290 | 2 | 10s | 12 |
| Berserker Warrior | 123 | 184,370 | 915–990 | 543 | 543 | 1557 | 755 | 2 | 10s | 12 |
| Kentauros Warrior | 126 | 198,500 | 970–1005 | 570 | 570 | 1258 | 920 | 4 | 10s | 19 |
| Gigantis Warrior | 128 | 203,000 | 1046–1181 | 630 | 630 | 1575 | 750 | 2 | 10s | 17 |
| Genocider Warrior | 129 | 218,500 | 1240–1375 | 715 | 715 | 1251 | 990 | 2 | 10s | 15 |

Genocider Warrior tem a maior vida aqui, com 218,500, e Genocider Warrior bate mais forte, chegando a até 1375 de dano. O spawn mais comum é Berserker, com 30 pontos de spawn dos 223 no mapa.

#### Resistências Elementais

Resistência reduz o dano daquele elemento. Tudo que não estiver listado aqui tem resistência zero em geral.

| Monstro | Gelo | Veneno | Raio | Fogo |
| --- | --- | --- | --- | --- |
| Berserker Warrior | 20 | 20 | 150 | 20 |
| Kentauros Warrior | 20 | 20 | 150 | 20 |
| Gigantis Warrior | 20 | 20 | 150 | 20 |
| Genocider Warrior | 20 | 20 | 150 | 20 |
| Genocider | 26 | 26 | 26 | 26 |
| Gigantis | 25 | 25 | 25 | 25 |
| Berserker | 25 | 25 | 25 | 25 |
| Kentauros | 24 | 24 | 24 | 24 |
| Blade Hunter | 23 | 23 | 23 | 23 |
| Satyros | 22 | 22 | 22 | 22 |
| Iron Rider | 21 | 21 | 21 | 21 |
| Splinter Wolf | 20 | 20 | 20 | 20 |

Berserker Warrior resiste a raio em 150. Se seu ataque principal for baseado em raio, você vai notar isso aqui — leve um segundo tipo de dano ou escolha alvos diferentes.

#### Onde Cada Monstro Nasce

As coordenadas são as próprias entradas de spawn do servidor. Um intervalo significa que o monstro percorre aquela região em vez de ficar parado em um ponto fixo.

| Monstro | Pontos de spawn | Coordenadas |
| --- | --- | --- |
| Splinter Wolf | 23 | 51,231; 188,218; 159,232; 36,234; 42,235; 118,232 +17 a mais |
| Iron Rider | 22 | 197,194; 207,187; 187,205; 172,205; 207,195; 198,179 +16 a mais |
| Satyros | 26 | 230,85; 217,141; 226,154; 218,164; 213,165; 195,152 +20 a mais |
| Blade Hunter | 23 | 206,38; 204,35; 221,47; 207,40; 189,14; 187,7 +17 a mais |
| Kentauros | 14 | 115,59; 176,41; 181,15; 153,15; 163,33; 181,27 +8 a mais |
| Gigantis | 10 | 85,24; 87,36; 77,28; 66,21; 59,40; 90,39 +4 a mais |
| Berserker | 30 | 165,36; 73,166; 188,11; 151,11; 154,41; 150,56 +24 a mais |
| Genocider | 12 | 60,45; 37,59; 45,70; 35,69; 63,101; 35,55 +6 a mais |
| Berserker Warrior | 12 | 68,164; 77,157; 79,166; 60,156; 58,135; 104,157 +6 a mais |
| Kentauros Warrior | 19 | 132,127; 74,162; 96,156; 102,150; 136,161; 133,127 +13 a mais |
| Gigantis Warrior | 17 | 73,166; 120,160; 141,159; 128,130; 81,125; 107,103 +11 a mais |
| Genocider Warrior | 15 | 132,127; 132,127; 145,133; 148,129; 167,114; 171,106 +9 a mais |

## Perguntas Frequentes

Como funciona o evento Kanturu?
Ele roda em um ciclo fixo do servidor: 20 minutos de standby, três ondas de Battle of Maya (15, 15 e 20 minutos) cada uma terminando em uma Maya Hand, depois 20 minutos para matar Nightmare (1.5M de HP). O sucesso abre a Tower of Refinement e o Kanturu Core por três horas; a falha reinicia o ciclo.

Como eu entro na Kanturu Refinery Tower?
Com um Moonstone Pendant, que dropa dos monstros de Kanturu Ruins e Relics, através do NPC Gateway Machine durante a fase de Battle Standby. O pendant é consumido ao entrar.

Quanto de HP Maya e Nightmare têm?
Maya Left Hand 400,000, Right Hand 350,000, Nightmare 1,500,000 na configuração da Season 21. Todos são nível 135.

O que Nightmare dropa?
Sets e armas tier 3 da Season 2 em +5 a +7, cerca de metade excellent: Great Dragon, Dark Soul, Red Spirit, Hurricane, Dark Steel, Dark Phoenix, Grand Soul, Holy Spirit, Knight Blade, Arrow Viper Bow, Great Lord Scepter e mais.

Onde ficam os NPCs de refino de Kanturu?
Elpis, Osbourne e Jerridon ficam em Aida em servidores Season 4 em diante. Elpis refina Gemstones em Jewels of Harmony e funde itens em Refining Stones, Osbourne fortalece opções de Harmony, Jerridon as remove.

Por quanto tempo o Kanturu Core fica aberto?
Três horas depois que Nightmare é morto, seguidas de um aviso de 5 minutos e uma fase de fechamento de 37 minutos antes do próximo ciclo.
