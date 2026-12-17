---
title: "Sistema de PK de MU Online – Níveis de Outlaw, Status de Herói e Penalidades"
url: "https://muonline.net/pt/guides/mu-online-pk-system/"
category: "guides"
updated: "Última atualização: 26 de setembro de 2026"
---

# Sistema de PK de MU Online – Níveis de Outlaw, Status de Herói e Penalidades

Nesta página: Como o PK funciona · Níveis de PK e cores de nome · Penalidades · Status de Herói · Limpando o PK · Configurações do servidor · Dicas

MU Online tem PvP aberto desde 2001: em um servidor PvP você pode atacar qualquer um fora de uma zona segura com Ctrl + clique esquerdo. O que impede que isso vire uma guerra generalizada é o sistema de PK (player-kill) — um status de outlaw crescente que deixa seu nome laranja, depois vermelho, e acumula penalidades reais em cima: drops de item maiores quando você morre, mais experiência perdida, sem warp, sem lojas, e respawn em Lorencia. Por outro lado, caçar esses outlaws te transforma em um Hero. Este guia cobre toda a escada, o que cada nível custa e as formas mais rápidas de limpá-lo. A cor do nome mostra a todos o seu status de PK: azul Hero, azul claro Commoner, laranja Warning, vermelho Outlaw, vermelho escuro Murderer.

## Como um PK acontece

- Ataque forçado: segure Ctrl e clique com o botão esquerdo em um jogador (ou Ctrl + skill). Sem o Ctrl, o cliente não mira em jogadores fora de duelos, Castle Siege, guerra de guild e mapas de evento.
- Autodefesa: no momento em que alguém te ataca com ataque forçado, um temporizador de autodefesa começa nele. Se você matar o atacante enquanto ele está ativo, você não recebe penalidade — o jogo trata como se você estivesse se defendendo. Se o atacante vencer, ele recebe a penalidade de PK.
- Quem conta como PK: matar um jogador Hero, Commoner ou de nível Warning sem autodefesa sobe seu status de PK em um estágio. Matar um outlaw vermelho ou vermelho escuro nunca conta contra você.
- Zonas seguras: cidades e áreas de NPC são sem PvP. Guerra de guild, duelos, Castle Siege, Arca War e as arenas de evento têm suas próprias regras e nunca mudam seu status de PK.

## Níveis de PK e cores de nome

Todo mundo começa como Commoner. Cada abate injustificado te move um degrau na escada; os valores oficiais abaixo são os padrões consagrados da Webzen.

| Status | Cor do nome | Drop de item ao morrer | EXP perdida ao morrer | Tempo para limpar |
| --- | --- | --- | --- | --- |
| Hero | Blue | 1% | 2% | 1 hora |
| Commoner | Azul claro | 6.25% | 4% | — |
| Warning (1º estágio de outlaw) | Laranja | 12.5% | 6% | 3 horas |
| Outlaw (2º estágio) | Vermelho | 25% | 8% | 6 horas |
| Murderer (3º estágio) | Vermelho escuro | 50% | 10% | 9 horas |

Drop de item = chance de que uma peça do seu equipamento ou inventário caia no chão quando você morre. Isso vale tanto se um monstro quanto se um jogador te matou. Wings, itens period e itens lucky nunca dropam.

Pontos, não só abates. Por trás das cores, o servidor mantém um contador de pontos de PK. Nos arquivos da IGCN usados aqui como referência, um abate vale 21.600 pontos (seis horas), Outlaw começa em 43.200 e Murderer em 86.400; cada assassinato extra no nível máximo adiciona 3600 pontos (1 hora). O contador só diminui matando monstros — veja limpando o PK. A partir de Outlaw para cima, você entra em Lorencia em vez de onde você deslogou.

## O que cada nível custa a você

| Penalidade | Commoner | Warning | Outlaw | Murderer |
| --- | --- | --- | --- | --- |
| Drop de item ao ser morto por um monstro | 6% | 25% | 50% | 90% |
| Drop de item ao ser morto por um jogador | 0% | 25% | 50% | 90% |
| Zen perdido ao morrer (nível 11+) | 4% | 4% | 4% | 4% |
| Multiplicador de custo de warp | ×1 | ×1 | ×50 | ×50 |
| Invocação em party do Dark Lord | Sim | Sim | Não | Não |
| Teleporte de casamento | Sim | Não | Não | Não |
| EXP perdida ao morrer (nível 11–150 / 151–220 / 221+) | 3% / 2% / 1% | 5% / 5% / 5% | 10% / 10% / 10% | 20% / 20% / 20% |
| Lojas de NPC | Sim | Sim |  |  |
| Janela de Map Move (M) | Sim | Não — ande a pé ou use os portais |  |  |
| Party com não-PKs | Sim | Sim |  |  |

Valores de referência de uma configuração de servidor IGCN da Season 21 (PlayerKillSystem.xml). Servidores privados mudam isso livremente — muitos configuram o drop de item para 0 e deixam apenas as restrições de warp e loja. Servidores oficiais da Webzen usam a escada mais branda da tabela acima. O que mais dói: um Murderer morto por qualquer monstro tem 90% de chance de dropar uma peça de equipamento — e outlaws não podem usar warp para fugir, então um pull ruim em um mapa de nível alto pode custar um item. Itens excellent e ancient são excluídos do pool de drop nesta configuração; itens +1 ou superior nunca dropam.

## Status de Herói

Mate um outlaw vermelho ou vermelho escuro enquanto você é Commoner e você vira Hero: seu nome fica azul, sua chance de drop de item ao morrer cai para 1% e sua perda de EXP para 2%. O status de Hero volta a Commoner depois de cerca de uma hora sem outro abate de outlaw. É a recompensa por policiar o mapa — e o motivo pelo qual outlaws são caçados no momento em que ficam vermelhos. Heroes ainda recebem a penalidade completa de PK se matarem um Commoner, então não é uma licença para brigar.

## Limpando seu status de PK

1. Cace monstros. Cada abate de monstro remove pontos iguais ao nível dele dividido por 2 (oficial: um segundo de penalidade por nível do monstro). Um monstro de nível 100 limpa 50 pontos, então um PK de nível Warning (21.600 pontos) equivale a cerca de 430 abates de monstros de nível 100. Mapas de nível mais alto limpam mais rápido, mas lembre-se de que você não pode usar warp até lá.
2. Espere passar. Servidores oficiais também vão reduzindo o temporizador enquanto você está online: 3 / 6 / 9 horas para os três estágios.
3. Compre sua saída. Muitos servidores ativam um comando `/pkclear`: nesta configuração ele custa 1.000.000 de Zen multiplicado pela sua contagem de abates. Confira a lista de comandos do servidor.
4. Confira seus pontos.Pasi the Mage em Lorencia mostra seus pontos de PK restantes.

## Configurações do servidor que mudam as regras

| Configuração | O que faz | Valor de referência |
| --- | --- | --- |
| Servidores sem PvP | Canais separados onde o ataque forçado está desativado. Outlaws não conseguem entrar neles até se limparem. | Comum no oficial; raro em servidores privados |
| Nível mínimo para PK | Jogadores abaixo deste nível não podem virar outlaws (proteção para iniciantes). | 1 |
| Limite do contador de PK | Número máximo de abates que um personagem pode acumular antes de matar ser bloqueado até a contagem cair. | 9999 |
| Eventos com status de PK | Se outlaws podem entrar no Blood Castle, Devil Square, Chaos Castle e no resto. | Permitido |
| Áreas livres de PK | Retângulos do mapa onde abates nunca contam (usados para arenas e mapas de evento). | Nenhum ativo |
| Gens | Membros do Gens da facção oposta podem ser atacados sem Ctrl nos mapas do Gens, e esses abates nunca contam como PK. Veja o guia do Gens. | — |

## Dicas

- Antes de fazer PK, esvazie seu inventário. Os drops saem do inventário além do equipamento. Guarde jóias e equipamentos reservas no banco antes.
- Leve o dinheiro do warp. Os custos de warp multiplicam por 50× a partir de Outlaw nesta configuração — e a partir de Warning em muitos servidores você não consegue usar warp de jeito nenhum.
- Deixe eles baterem primeiro. Se alguém está procurando briga, espere o ataque forçado dele: matá-lo em autodefesa não custa nada para você e ele recebe a penalidade.
- Buffs de Dark Lord e Elf: um Murderer não pode ser invocado por um Dark Lord e não pode usar o teleporte de casamento, então a party precisa vir até você.
- Limpe o PK em um mapa que você consiga alcançar a pé com mobs densos e de morte rápida do nível mais alto que você consiga farmar: Aida, Kanturu ou Tarkan pelos portais do lado de Noria. A dedução de pontos é baseada em nível, não em quantidade de abates.

## Continue Lendo

| Guia | Por que ajuda |
| --- | --- |
| Sistema Gens | PvP de facção nos mapas do Gens onde abates nunca contam como PK. |
| Castle Siege | O maior evento de PvP sancionado do jogo. |
| Sistema de Guild | Guerra de guild e alianças - PvP sem a penalidade de PK. |
| Builds de Status | AGI, taxa de defesa e os números que decidem os duelos. |

## Perguntas Frequentes

O que é PK em MU Online?
PK significa player kill: atacar e matar outro jogador fora de duelos, guerra de guild ou eventos. Fazer isso sem autodefesa te dá status de outlaw, indicado por um nome laranja, vermelho ou vermelho escuro, com penalidades como drops de item maiores ao morrer, mais perda de EXP, impossibilidade de usar warp e respawn em Lorencia.

Como eu viro Hero em MU Online?
Mate um jogador vermelho (Outlaw) ou vermelho escuro (Murderer) enquanto você é Commoner. Seu nome fica azul e suas penalidades de morte caem para 1% de perda de item e 2% de perda de EXP. O status de Hero acaba depois de cerca de uma hora.

Como eu removo o status de PK?
Mate monstros: cada abate remove pontos de PK com base no nível do monstro (nível dividido por dois na configuração de referência, um segundo por nível nos servidores oficiais). Alguns servidores também oferecem um comando /pkclear em troca de Zen. Pasi the Mage em Lorencia mostra seus pontos restantes.

O PK me faz dropar itens?
Sim. Nos servidores oficiais, um Murderer tem 50% de chance de dropar uma peça de equipamento ou item do inventário ao morrer, um Outlaw 25%, e até um Commoner 6,25%. Wings, itens period e itens lucky são protegidos. Muitos servidores privados reduzem ou desativam o drop.

Um PK pode usar warp e lojas?
A partir do nível Warning, a maioria dos servidores bloqueia a janela de Map Move e multiplica os custos de warp (50 vezes nos arquivos de referência), e muitos também bloqueiam as lojas de NPC. Você tem que andar a pé, e respawna em Lorencia.
