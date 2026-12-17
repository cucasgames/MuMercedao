---
title: "MU Online Selupan – Guia do Boss do Raklion Hatchery"
url: "https://muonline.net/pt/guides/mu-online-selupan/"
category: "guides"
updated: "Última atualização: 26 de agosto de 2026"
---

Nesta página: O Chefe · Ciclo de Spawn · Como Chegar · Os Spider Eggs · Padrões de Skill · Drops · Estratégia · Perguntas frequentes

# MU Online Selupan – Guia do Boss do Raklion Hatchery

Selupan é o senhor-aranha gigante do Raklion Hatchery — um raid boss de nível 145 com 54.8 milhões de HP, uma mecânica de ninho de ovos que pune raids relaxadas, e uma das fontes clássicas de itens com socket do jogo. Todos os números desta página vêm do próprio `RaklionHatchery.xml` do servidor e dos dados dos monstros.      Selupan, renderizado a partir do client de jogo da Season 21.

## O Chefe

| Level | 145 |
| --- | --- |
| HP | 54,800,000 |
| Dano | 2,500 – 3,000 |
| Defense | 937 |
| Taxa de ataque | 2,000+ |
| Localização | Hatchery (mapa 58), o ninho selado no coração de Raklion |
| Ponto de spawn | O centro do ninho, nas coordenadas 145,31 |

O Selupan espera no centro do Hatchery cercado por 25 grupos de Spider Egg posicionados em um anel ao redor do ninho — e os ovos não são decoração. Cada grupo de ovos tem 5.54 milhões de HP próprio.

## Ciclo de Spawn

Neste servidor, o Hatchery roda em um ciclo de 6 horas (`EventStartBaseHour="6"` sem variação aleatória) — ou seja, quatro lutas contra o Selupan por dia, contra aproximadamente uma por dia nas configurações padrão (18 horas mais um aleatório de 0–6). Quando um ciclo abre, o chefe aparece após 5 minutos, e depois que o Selupan morre a zona do chefe fica aberta por 300 segundos antes de fechar para o próximo ciclo. Quatro janelas por dia significam competição. Em servidores padrão, o Selupan é um evento de guild de uma vez ao dia; aqui, o ciclo mais rápido faz dele uma rotação que vale a pena camperar — quem estiver lá dentro quando o chefe aparecer pega o pull.

## Como Chegar

| Passo | Requisito |
| --- | --- |
| Viaje até Raklion | Personagem nível 380, 15,000 de zen |
| Atravesse Raklion até a entrada do Hatchery | O portão do ninho fica na extremidade do campo de gelo — veja o mapa de spawn de Raklion |
| Entre no Hatchery (mapa 58) | Aberto apenas enquanto o ciclo do evento está ativo |

## Os Spider Eggs

O ninho tem 25 grupos de ovos em três tipos (o servidor posiciona Spider Eggs 1, 2 e 3 em um anel ao redor do chefe). A configuração do evento acompanha a contagem de ovos com dois limites — `Half="5"` e `Max="15"` — que definem a mecânica principal da luta: quanto mais ovos vivos ao redor dele, mais perigosas ficam as fases do Selupan, e ondas de eclosão despejam aranhas menores na raid.

| Propriedade | Valor |
| --- | --- |
| Grupos de ovos posicionados | 25 (três tipos) |
| HP por grupo | 5,540,000 |
| Limites de ovos na configuração | 5 (metade) / 15 (máximo) |

A divisão padrão de raid: um grupo limpa os ovos enquanto o dano principal fica no chefe. Ignorar os ovos completamente é como as raids acabam wipando aos 40%.

## Padrões de Skill por HP

O Selupan troca de padrão de ataque em porcentagens fixas de HP, direto do `SkillPatterns` na configuração do evento:

| HP do Chefe | O que acontece |
| --- | --- |
| 80% | Primeira troca de padrão — a fase inicial de investidas leves termina. |
| 60% | Segunda troca; ataques de veneno em área e teia entram na rotação. |
| 50% | Padrão da metade — a pressão dos ovos começa a importar. |
| 40% | Quarta troca; o dano causado aumenta. |
| 20% | Território de enrage — rotação de ataque mais pesada. |
| 10% | Padrão final — fase de burn, tudo de uma vez. |

Os golpes de skill dele carregam um delay interno de 1.5 segundos (`SelupanSkillHitDelay="1500"`), que é a janela que as classes com bastante esquiva usam para se reposicionar entre um cast e outro.

## Drops

O Selupan é o clássico boss de itens com socket — a luta foi adicionada ao jogo como fonte de armas e armaduras com socket, além de jóias de alto nível. Neste servidor, os arquivos de drop também dão ao Selupan uma condição de drop bônus exclusiva por cima das tabelas normais (uma rolagem especial de 15% em `Monster_DropCondition.xml`), então todo abate carrega loot exclusivo de boss.

## Estratégia

| Dica | Por quê |
| --- | --- |
| Chegue antes da marca de 5 minutos | O chefe aparece 5 minutos depois do início do ciclo — as raids que estiverem dentro do ninho no spawn controlam o pull. |
| Designe um time para os ovos | Cada grupo tem 5.5M de HP. Dois jogadores revezando nos ovos mantêm a contagem abaixo dos limites da configuração durante toda a luta. |
| Guarde o burst para os 20% | Os padrões de 20% e 10% são a corrida da janela de abate — empilhe buffs de dano e termine antes que a rotação desgaste a raid. |
| Energy Elves e buffs vencem essa luta | Com 2,500–3,000 de dano por golpe, a defesa e a cura da party decidem se a fase de burn é sobrevivível. |
| Campere a rotação de 6 horas | Quatro spawns por dia — anote o horário do abate e volte ao portão seis horas depois. |

## Perguntas frequentes sobre o Selupan

### Com que frequência o Selupan nasce?

Neste servidor, o Hatchery roda em um ciclo fixo de 6 horas - quatro lutas contra o Selupan por dia. Servidores padrão usam 18 horas mais um aleatório de 0-6, cerca de uma vez por dia.

### Que nível eu preciso para enfrentar o Selupan?

Você precisa do nível 380 para viajar até Raklion. Na luta em si, o Selupan é nível 145, tem 54.8 milhões de HP e causa de 2,500-3,000 de dano por golpe, então leve uma party de verdade.

### O que o Selupan dropa?

Armas com socket e armaduras com socket - o Selupan é a fonte clássica de itens com socket - além de jóias de alto nível, e neste servidor uma condição extra de drop exclusivo de boss de 15% por abate.

### Para que servem os Spider Eggs?

Os 25 grupos de ovos ao redor do ninho alimentam as fases dele e chocam aranhas menores; cada um tem 5.54 milhões de HP. As raids designam um time à parte para manter a contagem de ovos baixa.

### Onde fica o Hatchery?

Mapa 58, acessado pelo portão do ninho na extremidade de Raklion. Só fica aberto enquanto o ciclo do evento está ativo.

## Guias Relacionados

| Guia do Mapa de Raklion | Mapa de spawn e os nove monstros no caminho até o Hatchery. |
| --- | --- |
| Red Dragon Invasion | O clássico evento de invasão de dragão, cinco vezes ao dia. |
| Guia do Evento Evomon | O monstro de evento da cadeia de evolução e suas caixas de recompensa. |
| Todos os Mapas e Monstros | Todos os mapas, com mapas de spawn, status e tabelas de drop. |
