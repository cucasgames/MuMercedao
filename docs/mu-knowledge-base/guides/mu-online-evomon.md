---
title: "MU Online Evomon Event – Cadeia de Evolução, Spawns e Boxes de Recompensa"
url: "https://muonline.net/pt/guides/mu-online-evomon/"
category: "guides"
updated: "Última atualização: 26 de agosto de 2026"
---

Nesta página: O que é Evomon · Onde Ele Spawna · A Cadeia de Evolução · Status por Level · Golden Evomon · Boxes de Recompensa · Dicas · Perguntas frequentes

# MU Online Evomon Event – Cadeia de Evolução, Spawns e Boxes de Recompensa

Evomon é o monstro de evento evolutivo de MU Online: uma criatura que spawna em mapas de farm comuns, e toda vez que morre tem uma chance de respawnar um level mais forte. A cadeia pode subir mais de cem levels, o monstro fica mais resistente a cada passo, e a box de recompensa no final escala com o quanto a cadeia avançou. Todo número nesta página vem do próprio `EvolutionMonsterEvent.xml` do servidor.   A cadeia de evolução do Evomon — cada kill pode spawnar a próxima forma, mais forte.

## O Que É o Evento Evomon?

O evento funciona em um loop simples:

| Passo | O que acontece |
| --- | --- |
| 1. Spawn | Um ovo de Evomon aparece em um ponto aleatório em um dos cinco mapas de campo, no level 1. |
| 2. Kill | Qualquer um pode matá-lo. Quem o mata recebe o roll de recompensa. |
| 3. Recompensa | Nesta configuração, quem mata escolhe uma carta na UI de recompensa — você tem 10 segundos para escolher. |
| 4. Roll de evolução | O servidor faz um roll para decidir se a cadeia continua. Em caso de sucesso, o próximo Evomon spawna um level mais alto cerca de 15 segundos depois, anunciado no mapa. |
| 5. Repete ou termina | A cadeia sobe até que um roll de evolução falhe, ninguém mate a tempo, ou ele dê despawn. |

O timer é o verdadeiro inimigo. Um Evomon dá despawn depois de 300 segundos mais 10 por level — um level 1 vive cinco minutos, um level 60 vive quinze. Cadeias de level alto morrem mais para o relógio do que para rolls falhos.

## Onde Ele Spawna

Cinco mapas hospedam o evento, com cada cadeia começando no level 1:

| Mapa | Level inicial | Guia do mapa |
| --- | --- | --- |
| Dungeon | 1 | Monstros e mapa de spawn de Dungeon |
| Devias | 1 | Monstros e mapa de spawn de Devias |
| Tarkan | 1 | Monstros e mapa de spawn de Tarkan |
| Karutan 1 | 1 | Monstros & mapa de spawn de Karutan 1 |
| Debenter | 1 | Monstros e mapa de spawn de Debenter |

A janela de atividade configurada neste servidor cobre a maior parte do dia (horários 1–22 nas configurações do evento), então fora da pequena janela noturna quase sempre há uma cadeia rodando em algum lugar.

## A Cadeia de Evolução

Se a cadeia continua ou não é um roll de probabilidade. Nesta configuração (`ChangePro 48, ProV 0.7`) a chance é alta em levels baixos e cai conforme a cadeia sobe — o servidor coloca um piso para que a cadeia sempre tenha *alguma* chance de continuar. Três limiares também mudam o próprio monstro:

| Level do Evomon | Comportamento |
| --- | --- |
| 1 – 20 | Usa uma habilidade. Fácil de matar sozinho. |
| 21 – 67 | Usa duas habilidades. |
| 68 – 124 | Usa três habilidades — trate como um boss. |

O level é lembrado. Este servidor roda no memorize mode 1: o maior level que uma cadeia alcança fica salvo, e as próximas cadeias continuam a partir desse progresso em vez de sempre começarem do zero. A longo prazo, o Evomon de um mapa vai cada vez mais longe.

## Status por Level – as Fórmulas Reais

O monstro base é modesto — level 1, 1,000 de HP, 35–60 de dano, 21 de defesa. O que importa é a escala, e a config define isso com exatidão:

| Status | Fórmula nesta configuração | Significado |
| --- | --- | --- |
| Dano | `base + 10 × (level − 1)` | Linear: +10 de dano por level. |
| Vida | `cresce ×1.05 por level` | Exponencial: dobra aproximadamente a cada 14 levels. |
| Defense | `cresce ×1.01 por level` | Crescimento exponencial lento. |
| Taxa de ataque | `level² / 8` | Cresce com o quadrado do level — cadeias altas acertam com facilidade personagens com defesa baixa. |
| Bloqueio | `level × 3.4` | Cadeias altas passam a bloquear ataques. |

Exemplos práticos dessas fórmulas:

| Nível | ~HP | Dano | Habilidades | Timer de despawn |
| --- | --- | --- | --- | --- |
| 1 | 1,000 | 35–60 | 1 | 5:00 |
| 10 | 1,551 | 125–150 | 1 | 6:30 |
| 25 | 3,225 | 275–300 | 2 | 9:00 |
| 50 | 10,921 | 525–550 | 2 | 13:10 |
| 75 | 36,983 | 775–800 | 3 | 17:20 |
| 100 | 125,239 | 1025–1050 | 3 | 21:30 |

Estes são os valores da config sem modificações. O formato da escala — dano linear, vida exponencial — se mantém em toda parte, mas servidores privados ajustam os multiplicadores.

## Golden (Special) Evomon

Cada evolução bem-sucedida também rola uma chance de 2% (`ChangeSpecPro 200`/10000) de que o próximo spawn seja o Special Evomon — uma variante dourada que é um bicho completamente diferente:

|  | Evomon Regular (base) | Special Evomon |
| --- | --- | --- |
| Vida | 1,000 | 24,000,000 |
| Dano | 35–60 | 2,200–5,500 |
| Defesa | 21 | 1,553 |

Chame sua guild. Vinte e quatro milhões de vida é coisa de raid, não de kill solo — e o relógio de despawn continua correndo.

## Boxes de Recompensa – a Escada de Tiers

O tier de recompensa é definido pelo level do Evomon no momento da morte (um tier a cada dez levels). Cada tier rola uma box, e as chances sobem conforme a cadeia avança:

| Level da cadeia na kill | Box que você recebe |
| --- | --- |
| up to ~10 | Minor Evomon Box |
| ~11 – 20 | 50% Minor / 50% Standard |
| ~21 – 30 | Standard |
| ~31 – 40 | 50% Standard / 50% Greater |
| ~41 – 50 | Greater |
| ~51 – 60 | 50% Greater / 50% Luxurious |
| ~61 – 70 | Luxurious |
| ~71 – 80 | 50% Luxurious / 50% Magnificent |
| ~81 – 90 | Magnificent |
| ~91 – 100 | 50% Magnificent / 50% Legendary |
| ~101+ | Legendary Evomon Box |

Nesta configuração, todas as seis boxes atualmente compartilham o mesmo pool de recompensas — Jewel of Soul, Scroll of Inferno ou Scroll of Decay. A escada de tiers existe na config, e muitos servidores preenchem as boxes mais altas com um loot bem mais rico, então confira o que o seu servidor colocou dentro antes de farmar uma cadeia até o 100.

## Dicas

| Dica | Por quê |
| --- | --- |
| Fique de olho no anúncio | Evoluções bem-sucedidas são anunciadas com cerca de 13 segundos de antecedência antes do próximo spawn. Essa é sua janela para se reposicionar. |
| Escolha sua carta rápido | A UI de recompensa te dá 10 segundos. Se hesitar, o roll é desperdiçado. |
| Leve burst nos levels altos | A vida cresce exponencialmente, mas o timer de despawn cresce linearmente — depois do level ~70, o relógio vira o boss. |
| Cadeias baixas são loot de graça | Levels 1–20 usam uma habilidade e morrem instantaneamente. Jogadores novos podem farmar com segurança em Devias e Dungeon. |
| Fique atento ao brilho dourado | O Special Evomon de 2% vale a pena interromper qualquer coisa — na maioria dos servidores, sua tabela de recompensas é a melhor do evento. |

## Perguntas Frequentes

### O que é Evomon em MU Online?

Um monstro de evento evolutivo que spawna em mapas de campo comuns no level 1. Cada kill dispara um roll para ele respawnar um level mais forte, formando uma cadeia que pode passar do level 100. As recompensas escalam com o level da cadeia no momento da kill.

### Onde o Evomon spawna?

Nesta configuração: Dungeon, Devias, Tarkan, Karutan 1 e Debenter, sempre começando no level 1. Ele aparece em um local aleatório do mapa.

### Quão forte o Evomon fica?

O dano cresce 10 por level, a vida cresce compostamente cerca de 5% por level e dobra aproximadamente a cada 14 levels, e depois do level 67 ele usa três habilidades. Uma cadeia de level 100 tem cerca de 125,000 de HP e causa mais de 1,000 de dano.

### O que é o Golden ou Special Evomon?

Um roll de 2% em cada evolução bem-sucedida substitui o próximo spawn pelo Special Evomon: 24 milhões de HP, 2,200-5,500 de dano e 1,553 de defesa. É um raid boss e precisa de um grupo.

### Quanto tempo até o Evomon desaparecer?

300 segundos mais 10 por level. Um level 1 dura cinco minutos; um level 60 dura quinze. Se o timer acabar, a cadeia termina.

### O que são as boxes de Evomon?

Seis tiers - Minor, Standard, Greater, Luxurious, Magnificent e Legendary - concedidas de acordo com o level da cadeia no momento da kill, uma faixa de tier a cada dez levels, com uma sobreposição de 50/50 entre tiers vizinhos. O conteúdo das boxes é configurado pelo servidor.

### A cadeia do Evomon reseta?

Nesta configuração, o maior level alcançado é lembrado (memorize mode 1), então as cadeias continuam a partir do progresso anterior em vez de sempre reiniciarem do level 1.

## Continue Lendo

| Guia | Por que ajuda |
| --- | --- |
| Todos os mapas | Os cinco mapas de Evomon com mapas de spawn e drops. |
| Invasões | Os outros eventos de monstros itinerantes. |
| Jewels | Quanto valem as jewels das boxes. |
| Todos os guias do MU Online | Todos os guias de classe, mapa, evento e temporada. |
