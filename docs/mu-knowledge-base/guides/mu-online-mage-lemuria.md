---
title: "Lemuria Mage de MU Online – Skills, Orbs, Magic Circles & Guia"
url: "https://muonline.net/pt/guides/mu-online-mage-lemuria/"
category: "guides"
updated: "Última atualização: 7 de setembro de 2026"
---

Nesta página: Builds rápidas · História · Stats & Linha de Classe · O Bond · Magic Circles · Todas as Skills · Master Tree · Escada de Orbs · Mage Shields · Sets Iniciais · Escada de Sets · Sets Ancient · Asas · Como Jogar · Perguntas Frequentes · 4ª Skill Tree

# Lemuria Mage de MU Online – Skills, Orbs, Magic Circles & Guia

A Lemuria Mage é a única conjuradora de MU Online que carrega um escudo de verdade que também aumenta seu dano. O Imperial Mage Shield dela adiciona 157 de defesa e 382 de Poder Mágico ao mesmo tempo — o maior Poder Mágico entre todos os escudos do jogo. Todas as outras conjuradoras de geração mais recente abrem mão da mão secundária completamente ou preenchem o slot com um livro que não tem defesa nenhuma.

## Builds e status de Lemuria Mage – resumo rápido

| Build | Prioridade de status | Melhor para |
| --- | --- | --- |
| Circle mage | Energy → STR 164 → AGI 69 | Jogo geral — a opção padrão |
| Shield mage | Energy → Stamina → STR 164 | Sobrevivendo em parties e no PvP |
| Bond support | Energy → Stamina | Jogando em dupla fixa com um Illusion Knight |

Status-chave: 700 Energy – Unleash Marvel · 1,250 Energy – Ultimate Force

Também chamado de: LM · Lemuria · Arch Mage · Mystic Mage  |  Mais detalhes: como jogar cada build · pontos de status e fórmulas    O visual de 4ª classe do Lemuria Mage — renderizado a partir do cliente do jogo da Temporada 21.

## Como a Lemuria Mage Aparece em Cada Evolução

O modelo base do personagem em cada mudança de classe, renderizado a partir dos próprios arquivos de player do game client — sem nenhuma armadura equipada, para você ver exatamente o que a evolução em si muda.  Lemuria
Base War Mage
2ª classe Arch Mage
3ª classe Mystic Mage
4ª classe

## História

A Lemuria Mage chegou com a onda mais recente de classes, junto com o Illusion Knight. Ela é uma maga por herança — sua lista de magias base é o livro clássico do Dark Wizard, de Fire Ball até Inferno e Decay — mas as quatro skills construídas em cima disso são exclusivas dela: Magical Shot, Marvel Burst, Unleash Marvel e Ultimate Force.

Ela também é metade da única mecânica de classes em par do jogo. Faça party com um Illusion Knight e um *Bond* se forma entre os dois personagens — um cordão visível que aumenta o dano de ambos e machuca os monstros que o tocarem.

## Status & Linha de Classes

| Propriedade | Lemuria Mage |
| --- | --- |
| Arma | Orbs — 19 no total, e eles carregam tanto dano físico quanto Poder Mágico |
| Mão secundária | Escudos, 20 no total — 12 são Mage Shields que adicionam Poder Mágico |
| Master tree | 69 nodes |
| Slot das costas | Asas — Heaven, Soul, Eternal, Storm’s, Eternity |
| Velocidade de ataque | 30 em cada orb de mastery |
| Maior requisito | 1,250 de Energy para Ultimate Force |
| Mecânica de assinatura | O Bond com o Illusion Knight — a única mecânica de classes em par de MU |

As missões de troca de classe seguem o esquema padrão: 400 para a 3ª classe, 800 para a 4ª, 1,200 para a 5ª.

| Tier | O que se abre |
| --- | --- |
| 1º | A lista de magias herdadas do wizard até Plasma Storm no nível 110; sets Mage Pad, Sphinx, Legendary e Noble Pixie |
| 2º | Teleport Ally, Ice Storm, Decay, Expansion of Wizardry; o set Finesse no nível 380 |
| 3º | Nível 400 – 800: Eternal Wings, o set Geist, de Blood Angel a Holy Angel Mage, e os primeiros Mage Shields |
| 4ª | Nível 800 – 1,500: Storm’s Wings, de Soul a Lightning Mage, e o sistema de Magic Circle que todas as classes compartilham |
| 5ª | Nível 1,200+: Wings of Eternity, Temple Guard e Imperial Mage |

## O Bond – A Única Mecânica de Classes em Par de MU

Quatro entradas de buff separadas em `BuffEffectManager.xml` existem unicamente para descrever o que acontece quando uma Lemuria Mage e um Illusion Knight entram na mesma party. Nada mais no jogo funciona assim.

| Buff | O que o arquivo do servidor diz que ela faz |
| --- | --- |
| Bond – Inativo | O estado padrão. O buff de bond fica dormente até que uma Lemuria Mage e um Illusion Knight estejam na mesma party. |
| Bond | O dano aumenta para os dois personagens em Bond. |
| Bond – Membro da Party | O dano também aumenta para o resto da party, em uma taxa diferente da da dupla em Bond. |
| Bond – Monstros | Um cordão visível se forma entre os dois personagens. Monstros que tocam o cordão sofrem dano. |

Esse é o motivo mais forte para criar uma Lemuria Mage em um servidor com uma população ativa de Illusion Knight. O bond não custa mana, AG ou pontos de skill — ele é ativado só pela composição da party, e o cordão é uma fonte de dano em área que você ganha de graça enquanto anda. Em uma conta duo, isso funciona como um buff de party permanente somado a um campo de dano que se move. Os números exatos ficam do lado do servidor. As definições de buff nomeiam o efeito, mas as porcentagens de dano ficam nos arquivos de cálculo do servidor e são frequentemente reajustadas pelos servidores privados. Trate a mecânica em si como confirmada, e a magnitude como algo para testar no seu próprio servidor.

## Magic Circles – O Sistema de Debuff da 4ª Classe

Para deixar claro o que isso é: as Magic Circles não são exclusivas da Lemuria Mage. Todas as treze classes recebem os mesmos 55 nodes na 4ª classe — conferimos todas as flags de classe em `SkillList.xml` e a contagem é idêntica para todas elas. Estamos documentando isso aqui porque é o sistema menos explicado do MU moderno e porque ele importa mais para ela do que para a maioria: sua skill de spam não tem cooldown, então ela planta círculos mais rápido do que uma classe construída em torno de golpes pesados e lentos.

Todo ataque tem uma chance de deixar um magic circle no chão. Os círculos vêm em três tipos, cada um com uma forma base e uma forma evoluída:

| Trilha | Círculo base | Círculo evoluído | Finalizador |
| --- | --- | --- | --- |
| Poison | Poison Magic Circle | Addiction | Poison Storm |
| Cold | Chilling Magic Circle | Freezing | Frozen Slayer |
| Blood | Bleeding Magic Circle | Hemorrhage | Bloodying Hit |

Cada trilha recebe os mesmos oito tipos de node, e é por isso que o bloco é tão grande:

| Tipo de node | Efeito |
| --- | --- |
| Aumenta a chance de criação | Com que frequência seus ataques chegam a criar um círculo |
| Aumento de Dano | Dano bruto causado pelo círculo |
| Aumenta a Duração | Quanto tempo o círculo permanece no chão |
| Aumenta o alcance do debuff | Qual o tamanho do círculo |
| Aumenta a quantidade de alvos do debuff | Quantos inimigos um único círculo pode afetar |
| Aumenta a Taxa de Sucesso do Debuff | Chance de o debuff realmente acertar |
| Aumenta a chance de evolução | Chance de um círculo base evoluir para Addiction / Freezing / Hemorrhage |
| Efeito de Infecção por Explosão | O finalizador detona o círculo e o espalha |

Escolha uma trilha e complete-a. Os nodes são por trilha, então distribuir pontos entre as três te dá três círculos fracos em vez de um que acerta, evolui e detona com consistência. Os nodes de chance de criação e de taxa de sucesso são os que fazem o sistema funcionar de verdade — nodes de dano não valem nada em um círculo que nunca aparece. Poison Storm, Frozen Slayer e Bloodying Hit custam todos 40 de mana e 30 de AG, com 1 segundo de cooldown e alcance 6. Elas são idênticas em custo; a única diferença é qual círculo cada uma detona. A trilha em que você investiu é o finalizador que você usa.

## Todas as Skills da Lemuria Mage – Nível, Custo, Alcance & Função

Retirado diretamente da tabela de skills do servidor (arquivos da Season 21), na ordem de desbloqueio: toda skill que a linha da Lemuria Mage pode aprender, da criação até a 5ª classe, e para que ela serve. Lv é o nível do personagem, Req é a exigência de status, AG é o custo de ability gauge, Range é o alcance em tiles, CD é o cooldown (duração do buff entre colchetes). Utilitários compartilhados (Stun, Swell Mana, Invisibility, as magias de Crywolf) e skills da master tree não são repetidos aqui.

| Skill | Classe | Lv | Req | Dmg | Mana | AG | Alcance | CD | Aprendida com | O que significa na prática |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Lance | Lemuria Mage | — | — | 90 | 150 | 10 | 6 | — | Início | 90 de dano base por 150 de mana. |
| Magical Shot | Lemuria Mage | 2 | — | 30 | 1 | — | 6 | — | Orb de skill / scroll / quest | Seu primeiro ataque de verdade, 30 de dano por 1 de mana. |
| Fire Ball | Lemuria Mage | 5 | ENE 40 | 8 | 3 | — | 6 | — | Scroll of Fire Ball | 8 de dano base por 3 de mana. |
| Beginner Bless | Lemuria Mage | 8 | ENE 52 | — | 20 | — | 6 | — | Beginner Bless Bead | Buff / utilitária, alcance 6. |
| Power Wave | Lemuria Mage | 9 | ENE 56 | 14 | 5 | — | 6 | — | Scroll of Power Wave | 14 de dano base por 5 de mana. |
| Beginner Basic Defense Improvement | Lemuria Mage | 13 | ENE 72 | — | 30 | — | 6 | — | Orb de skill / scroll / quest | Buff / utilitária, alcance 6. |
| Lightning | Lemuria Mage | 13 | ENE 72 | 17 | 15 | — | 6 | — | Lightning Orb | 17 de dano base por 15 de mana. |
| Beginner Attack Power Improvement | Lemuria Mage | 18 | ENE 92 | — | 40 | — | 6 | — | Orb de skill / scroll / quest | Buff / utilitária, alcance 6. |
| Meteorite | Lemuria Mage | 21 | ENE 104 | 21 | 12 | — | 6 | — | Scroll of Meteorite | 21 de dano base por 12 de mana. |
| Marvel Burst | Lemuria Mage | 25 | ENE 104 | 70 | 5 | — | 6 | — | Orb de skill / scroll / quest | 70 de dano por 5 de mana. Substitui tudo o que vem antes dela. |
| Ice | Lemuria Mage | 25 | ENE 120 | 10 | 38 | — | 6 | — | Scroll of Ice | 10 de dano base por 38 de mana. |
| Poison | Lemuria Mage | 30 | ENE 140 | 12 | 42 | — | 6 | — | Scroll of Poison | 12 de dano base por 42 de mana. |
| Flame | Lemuria Mage | 35 | ENE 160 | 25 | 50 | — | 6 | — | Scroll of Flame | 25 de dano base por 50 de mana. |
| Twister | Lemuria Mage | 40 | ENE 180 | 35 | 60 | — | 6 | — | Scroll of Twister | 35 de dano base por 60 de mana. |
| Unleash Marvel | Lemuria Mage | 45 | ENE 700 | 135 | 50 | — | 6 | 10 s | Orb de skill / scroll / quest | 135 de dano, 10s de cooldown, exige 700 de Energy. |
| Blessing of Experience | Lemuria Mage | 50 | — | — | 5 | — | 8 | — | Orb de skill / scroll / quest | Buff de experiência em party; quase de graça para manter ativo. |
| Hellfire | Lemuria Mage | 60 | ENE 260 | 120 | 160 | — | 3 | — | Scroll of Hellfire | 120 de dano, mas o alcance cai para 3. |
| Inferno | Lemuria Mage | 88 | ENE 724 | 100 | 200 | — | 4 | — | Scroll of Inferno | 100 de dano base por 200 de mana. |
| Archangel's will | Lemuria Mage | — | — | — | 100 | 150 | próprio | 90 s (30 min) | Skill de item | Buff próprio de 30 minutos com recast de 90 segundos — use antes de sair da cidade. |
| Teleport Ally | Warmage | 83 | ENE 644 | — | 90 | 25 | 6 | — | Scroll of Teleport Ally | Buff / utilitária, alcance 6. |
| Ice Storm | Warmage | 93 | ENE 849 | 80 | 100 | 5 | 6 | — | Scroll of Ice Storm | 80 de dano base por 100 de mana. |
| Decay | Warmage | 96 | ENE 953 | 95 | 110 | 7 | 6 | — | Scroll of Decay | 95 de dano base por 110 de mana. |
| Beginner Recovery | Warmage | 100 | ENE 168 | — | 40 | 10 | 6 | — | Beginner Recovery Bead | Buff / utilitária, alcance 6. |
| Plasma Storm | Warmage | 110 | — | 60 | 50 | 20 | 6 | 1.5 s | Orb de skill / scroll / quest | Controle barato, com cooldown de 1.5s. |
| Expansion of Wizardry | Warmage | 220 | ENE 1,058 | — | 200 | 50 | 6 | — | Orb de skill / scroll / quest | 1,058 de Energy. O grande buff de pré-luta. |
| Ultimate Force | Archmage | 160 | ENE 1,250 | 180 | 92 | 4 | 7 | — | Skill de 3ª classe | Alcance 7 e 180 de dano — se você tiver 1,250 de Energy. |
| Ultimate Storm of Saturation | 5ª classe | 160 | ENE 1,250 | 180 | 95 | 6 | 7 | — | Mudança para 5ª classe | Evolução de 5ª classe de Ultimate Storm. |

Preste atenção na coluna de AG, não na de mana. Marvel Burst, Unleash Marvel e todas as magias herdadas custam zero de AG. Os finalizadores de círculo custam 30 de AG cada, com 1 segundo de cooldown, que é a única coisa no kit dela capaz de te deixar sem recurso de verdade — dez detonações são 300 de AG. Expansion of Wizardry custa mais 50 de uma vez.

## Master Skill Tree – 69 Nodes

De `SkillTreeData_3rd.xml`, class ID 4096. Sessenta e nove nodes a deixam empatada em quarto lugar com o Grow Lancer, atrás do Magic Gladiator (77), da Elf (75) e do Dark Knight (70).

| Grupo | Nós | O que tem nela |
| --- | --- | --- |
| Núcleo defensivo | 13 | Defense Increase, Defense Success Rate, Armor Set Bonus, Steel Armor, Protection Shield, Shield Block, Max HP Boost, Maximum Life / Mana / AG Increase, Elemental DEF Increase |
| Orb e escudo | 4 | Orb Strengthener, Orb Mastery, Shield Strengthener, Shield Mastery |
| Os ataques dela | 4 | Marvel Burst Strengthener + Mastery, Unleash Marvel Strengthener + Mastery |
| Magias herdadas | 5 | Flame Strengthener, Ice Strengthener, Ice Storm Strengthener, Inferno Strengthener, Magic Mastery |
| Poder de Wizardry | 4 | Minimum / Maximum Wizardry Increase, Grand Magic PowUp, Absorb Life |
| Expansion of Wizardry | 2 | Power Up and Mastery — 40 pontos em um único buff |
| Asas | 2 | Eternal Wings Defense Strengthener, Eternal Wings Attack Strengthener |
| Buffs de Beginner | 5 | Defense Improvement Strengthener + Mastery, Attack Power Improvement Strengthener + Mastery, Beginner Bless Strengthener |
| Utilidade | 4 | Cure, Earth Prison, Earth Prison Strengthener, Intensive Care Strengthener |
| Status e recuperação | 13 | Energy / Stamina / Agility / Strength Increase, as três Durability Reductions, os nodes de recuperação de SD, HP, Mana e AG |
| Procs de dano | 9 | Taxa de dano crítico, excelente, duplo e triplo, chance de ignorar defesa, Vengeance, Attack Rate, Attack Success Rate, Mana Reduction |
| PvP e outros | 4 | PvP Defense Rate, Maximum SD, SD Absorption, os três incrementos de Monster Attack |

Os quatro nodes de orb e escudo são os que ninguém espera que importem. Como os Mage Shields dela carregam Poder Mágico em vez de serem peso morto, Shield Strengthener e Shield Mastery estão alimentando um item que já contribui para o seu dano. Em um Dark Knight, esses dois nodes são pura defesa; nela, são as duas coisas.

## 4ª Master Skill Tree da Lemuria Mage (Season 20+)

A 4ª skill tree da Season 20 substituiu a antiga master tree passiva por ramos específicos de cada skill. A Lemuria Mage recebe 3 ramos contendo 3 Enhancement Skills — Marvel Burst Mastery, Unleash Marvel Mastery, Ultimate Force — cada um construído em torno de uma *Enhancement Skill* (uma versão melhorada da skill base) com *link nodes* que a modificam, um *debuff proc* (um magic circle que aparece ao acertar) e passivas que evoluem o debuff. O Grupo 4 contém as skills finalizadoras compartilhadas Poison Storm, Frozen Slayer, Bloodying Hit. Os pontos vêm dos master levels; cada node lista seu limite e o que precisa estar desbloqueado antes. O texto é o tooltip do client, com o valor por ponto mostrado como N.

### Ramo 1 – Marvel Burst Mastery

| Nó | Tipo | Máx | Requisitos | Efeito |
| --- | --- | --- | --- | --- |
| Marvel Burst Enhancement Skill | Enhancement Skill | 20 | Marvel Burst Mastery 10 pts | Increases the DMG of Marble Burst by N. |
| DMG Count +1 | Nó de ligação | 15 | 15 pts no ramo | Ataques da skill conectada adicionam 1 de DMG de skill. |
| Increase Additional DMG Rate | Nó de ligação | 20 | — | Ataques da skill conectada aumentam a Additional DMG Rate em N%. |
| Aumenta o Alcance | Nó de ligação | 10 | 10 pts no ramo | Aumenta em N tile(s) o alcance de ataque da habilidade conectada. |
| Increase Target | Nó de ligação | 10 | 10 pts no ramo | Ataques da skill conectada aumentam em N o número de alvos que recebem o DMG. |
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

### Ramo 2 – Unleash Marvel Mastery

| Nó | Tipo | Máx | Requisitos | Efeito |
| --- | --- | --- | --- | --- |
| Unleash Marvel Enhancement Skill | Enhancement Skill | 20 | Unleash Marvel Mastery 10 pts | Increases the DMG of Unleash Marble by N. |
| Adiciona Dano em Área (Splash) | Nó de ligação | 10 | 10 pts no ramo | Adiciona dano em área (splash) às habilidades conectadas. |
| Increase Additional DMG Rate | Nó de ligação | 20 | — | Ataques da skill conectada aumentam a Additional DMG Rate em N%. |
| Aumenta o Alcance | Nó de ligação | 10 | 10 pts no ramo | Aumenta em N tile(s) o alcance de ataque da habilidade conectada. |
| Increase Target | Nó de ligação | 10 | 10 pts no ramo | Ataques da skill conectada aumentam em N o número de alvos que recebem o DMG. |
| Increase Skill DMG | Nó de ligação | 20 | — | Ataques da skill conectada aumentam o DMG da skill em N. |
| Weapon Magic DMG Increase | Nó de ligação | 20 | — | Aumenta o DMG Mágico da arma em N% ao atacar com uma skill encadeada. |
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

### Ramo 3 – Ultimate Force

| Nó | Tipo | Máx | Requisitos | Efeito |
| --- | --- | --- | --- | --- |
| Ultimate Force Enhancement Skill | Enhancement Skill | 20 | Ultimate Force (aprendida) | Increases the DMG of Ultimate Force by N. |
| DMG Count +1 | Nó de ligação | 15 | 15 pts no ramo | Ataques da skill conectada adicionam 1 de DMG de skill. |
| Increase Additional DMG Rate | Nó de ligação | 20 | — | Ataques da skill conectada aumentam a Additional DMG Rate em N%. |
| Aumenta o Alcance | Nó de ligação | 10 | 10 pts no ramo | Aumenta em N tile(s) o alcance de ataque da habilidade conectada. |
| Increase Target | Nó de ligação | 10 | 10 pts no ramo | Ataques da skill conectada aumentam em N o número de alvos que recebem o DMG. |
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

## Escada de Orbs – Todos os Tiers Renderizados

Os orbs dela são incomuns: carregam tanto uma faixa de dano físico quanto um valor de Poder Mágico, e o número físico é o maior dos dois em todos os tiers de mastery. Renderizados a partir dos próprios modelos do client.  Royal Orb
41 Poder Mágico Spinel Orb
Lv 380 · 130 Poder Mágico Almandin Orb
Lv 400 · 150 Poder Mágico Blessed Archangel's Absolute Orb
258 Poder Mágico Blood Angel Orb
Lv 400 · 155 Poder Mágico Dark Angel Orb
Lv 600 · 175 Poder Mágico Holy Angel Orb
Lv 800 · 223 Poder Mágico Soul Orb
Lv 900 · 255 Poder Mágico Blue Eye Orb
Lv 1,000 · 278 Poder Mágico Silver Heart Orb
Lv 1,100 · 300 Poder Mágico Manticore Orb
Lv 1,200 · 322 Poder Mágico Brilliant Orb
Lv 1,300 · 343 Poder Mágico Apocalypse Orb
Lv 1,400 · 366 Poder Mágico Lightning Orb
Lv 1,500 · 386 Poder Mágico Temple Guard Orb
Lv 1,500 · 498 Poder Mágico Imperial Orb
Lv 1,600 · 594 Poder Mágico

A mesma escala em números:

| Orb | Nível | Magic Power | Dano | Passo | STR | AGI | Energia |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Royal Orb | – | 41 | 17–18 | – | 31 | 0 | 21 |
| Myotis Orb | – | 70 | 23–25 | +29 | 73 | 27 | 40 |
| Spinel Orb | 380 | 130 | 66–74 | +60 | 93 | 35 | 159 |
| Almandin Orb | 400 | 150 | 86–94 | +20 | 99 | 41 | 217 |
| Blessed Archangel's Absolute Orb | – | 258 | 283–293 | +108 | 97 | 42 | 167 |
| Blood Angel Orb | 400 | 155 | 210–220 | +-103 | 82 | 13 | 277 |
| Dark Angel Orb | 600 | 175 | 225–235 | +20 | 86 | 21 | 291 |
| Holy Angel Orb | 800 | 223 | 245–255 | +48 | 87 | 23 | 318 |
| Soul Orb | 900 | 255 | 275–285 | +32 | 87 | 25 | 325 |
| Blue Eye Orb | 1,000 | 278 | 304–314 | +23 | 160 | 65 | 523 |
| Silver Heart Orb | 1,100 | 300 | 334–344 | +22 | 164 | 69 | 535 |
| Manticore Orb | 1,200 | 322 | 364–374 | +22 | 164 | 69 | 535 |
| Brilliant Orb | 1,300 | 343 | 394–404 | +21 | 164 | 69 | 535 |
| Apocalypse Orb | 1,400 | 366 | 424–434 | +23 | 164 | 69 | 535 |
| Lightning Orb | 1,500 | 386 | 454–464 | +20 | 164 | 69 | 535 |
| Temple Guard Orb | 1,500 | 498 | 579–589 | +112 | 159 | 64 | 530 |
| Imperial Orb | 1,600 | 594 | 704–714 | +96 | 159 | 64 | 530 |

O Blessed Archangel's Absolute Orb é a melhor coisa que você pode segurar durante a maior parte do mid-game. Com 258 de Poder Mágico e sem requisito de nível, ele supera facilmente Blood Angel (155), Dark Angel (175) e Holy Angel (223), e chega quase no nível do Soul Orb de nível 900 (255) — exigindo apenas 167 de Energy contra os 325 do Soul. Se você conseguir um, pule três tiers de mastery. Os dois orbs Legendary são mais fáceis de usar do que os orbs de mastery abaixo deles. Temple Guard e Imperial exigem 159 STR / 64 AGI / 530 ENE; de Silver Heart a Lightning, todos exigem 164 / 69 / 535. Você não precisa guardar status para o salto — se você consegue usar um Lightning Orb, já consegue usar um Imperial.

## Mage Shields – A Parte Que a Torna Diferente

Doze escudos que carregam Poder Mágico além de defesa. Só mais uma classe em MU Online tem isso — o Rune Wizard, cujo melhor escudo chega no máximo a 363 contra os 382 dela.  Blood Angel Mage Shield
Lv 400 · 26 def · 50 MP Dark Angel Mage Shield
Lv 600 · 36 def · 65 MP Holy Angel Mage Shield
Lv 800 · 46 def · 85 MP Soul Mage Shield
Lv 900 · 56 def · 98 MP Blue Eye Mage Shield
Lv 1,000 · 66 def · 110 MP Silver Heart Mage Shield
Lv 1,100 · 76 def · 122 MP Manticore Mage Shield
Lv 1,200 · 86 def · 134 MP Brilliant Mage Shield
Lv 1,300 · 96 def · 146 MP Apocalypse Mage Shield
Lv 1,400 · 106 def · 160 MP Lightning Mage Shield
Lv 1,500 · 116 def · 174 MP Temple Guard Mage Shield
Lv 1,500 · 123 def · 285 MP Imperial Mage Shield
Lv 1,600 · 157 def · 382 MP

| Escudo | Nível | Defesa | Magic Power | Salto de MP |
| --- | --- | --- | --- | --- |
| Blood Angel Mage Shield | 400 | 26 | 50 | – |
| Dark Angel Mage Shield | 600 | 36 | 65 | +15 |
| Holy Angel Mage Shield | 800 | 46 | 85 | +20 |
| Soul Mage Shield | 900 | 56 | 98 | +13 |
| Blue Eye Mage Shield | 1,000 | 66 | 110 | +12 |
| Silver Heart Mage Shield | 1,100 | 76 | 122 | +12 |
| Manticore Mage Shield | 1,200 | 86 | 134 | +12 |
| Brilliant Mage Shield | 1,300 | 96 | 146 | +12 |
| Apocalypse Mage Shield | 1,400 | 106 | 160 | +14 |
| Lightning Mage Shield | 1,500 | 116 | 174 | +14 |
| Temple Guard Mage Shield | 1,500 | 123 | 285 | +111 |
| Imperial Mage Shield | 1,600 | 157 | 382 | +97 |

O nível 1,500 é o único pico de poder enorme dela, e ele acontece três vezes ao mesmo tempo. A passagem de Lightning para Temple Guard adiciona 112 de Poder Mágico no orb, 111 no escudo e 343 de defesa no set — em um único salto, no mesmo nível. Nada mais na progressão dela chega perto disso; o salto para Imperial, no nível 1,600, adiciona apenas 116 de defesa de set em comparação.

## Sets Iniciais – O Que Usar Antes do 400

A armadura própria dela, abaixo dos tiers de mastery, usada no personagem.  Mage Pad
24 def Mage Sphinx
75 def Mage Legendary
174 def Noble Pixie
Lv 1 · 136 def Finesse
Lv 380 · 190 def Geist
Lv 400 · 238 def  O Geist, no nível 400, supera o primeiro set de mastery. Ele tem 238 de defesa total contra os 222 do Blood Angel Mage, então trocar assim que você chega na 3ª classe é, na verdade, um downgrade. O problema é que o Geist exige 1,140 de Energy e 298 de Strength — mais difícil de vestir do que qualquer set de mastery do jogo, que ficam todos fixos em 220 STR / 52 AGI / 888 ENE. Fique com o Geist até o Dark Angel Mage, no nível 600, se você conseguir bancar os status.

## Escada de Sets da Lemuria Mage – Todos os Tiers Vestidos

Todos os doze tiers compostos no personagem a partir dos próprios arquivos de modelo do client — dez níveis de mastery e os dois sets Legendary, cinco peças cada.  Blood Angel Mage
Lv 400 · 222 def Dark Angel Mage
Lv 600 · 348 def Holy Angel Mage
Lv 800 · 598 def Soul Mage
Lv 900 · 838 def Blue Eye Mage
Lv 1,000 · 1060 def Silver Heart Mage
Lv 1,100 · 1284 def Manticore Mage
Lv 1,200 · 1511 def Brilliant Mage
Lv 1,300 · 1733 def Apocalypse Mage
Lv 1,400 · 1955 def Lightning Mage
Lv 1,500 · 2185 def Temple Guard Mage
Lv 1,500 · 2528 def Imperial Mage
Lv 1,600 · 2644 def

A mesma escada em números, todos os cinco slots:

| Grade | Set | Nível | Helm | Armadura | Pants | Gloves | Boots | Total | Passo |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Mastery 1 | Blood Angel Mage | 400 | 41 | 56 | 48 | 37 | 40 | 222 | – |
| Mastery 2 | Dark Angel Mage | 600 | 67 | 81 | 74 | 62 | 64 | 348 | +126 |
| Mastery 3 | Holy Angel Mage | 800 | 119 | 132 | 123 | 110 | 114 | 598 | +250 |
| Mastery 4 | Soul Mage | 900 | 168 | 180 | 171 | 157 | 162 | 838 | +240 |
| Mastery 5 | Blue Eye Mage | 1,000 | 210 | 224 | 218 | 201 | 207 | 1060 | +222 |
| Mastery 6 | Silver Heart Mage | 1,100 | 255 | 270 | 260 | 247 | 252 | 1284 | +224 |
| Mastery 7 | Manticore Mage | 1,200 | 300 | 314 | 305 | 294 | 298 | 1511 | +227 |
| Mastery 8 | Brilliant Mage | 1,300 | 347 | 359 | 350 | 337 | 340 | 1733 | +222 |
| Mastery 9 | Apocalypse Mage | 1,400 | 394 | 404 | 395 | 380 | 382 | 1955 | +222 |
| Mastery 10 | Lightning Mage | 1,500 | 438 | 444 | 440 | 430 | 433 | 2185 | +230 |
| Legendary 1 | Temple Guard Mage | 1,500 | 507 | 513 | 509 | 498 | 501 | 2528 | +343 |
| Legendary 2 | Imperial Mage | 1,600 | 532 | 538 | 534 | 523 | 517 | 2644 | +116 |

O último salto Legendary dela é incomumente pequeno. De Temple Guard para Imperial soma apenas 116 de defesa, contra os 343 que a passagem de Lightning para Temple Guard dá — e contra os cerca de 225 de um nível de mastery comum. Se você está decidindo onde investir, o *orb* Imperial (+96 de Poder Mágico) e o *escudo* Imperial (+97 de Poder Mágico) valem muito mais para você do que a armadura Imperial.

## Sets Ancient da Lemuria Mage

Todos os sets ancient que a Lemuria Mage pode usar, lidos diretamente dos arquivos de set do servidor. Itens ancient têm exatamente a mesma aparência do set base (um Dragon Helm ancient continua sendo um Dragon Helm), então cada card mostra a armadura base equipada. As opções são desbloqueadas uma de cada vez conforme você equipa mais peças do mesmo set; o bônus de set completo exige todas as peças, incluindo qualquer arma, escudo, anel ou pingente que pertença a ele.     Theia Mage Sphinx Set
5 peças · nível de item 38 *Mage Sphinx Mask, Mage Sphinx Armor, Mage Sphinx Pants, Mage Sphinx Gloves, Mage Sphinx Boots*

- 2 peças – Increase Max. Life +30
- 3 peças – Increase Skill Damage +25
- 4 peças – Increases Defense +20
- 5 peças – Double Damage Chance +10
Set completo

- Increases Critical Damage Chance
- Increase Excellent Damage Chance
- Increase Critical Damage
- Increase Excellent Damage
Selene Mage Legendary Set
5 peças · item level 56 *Mage Legendary Helmet, Mage Legendary Armor, Mage Legendary Pants, Mage Legendary Gloves, Mage Legendary Boots*

- 2 peças – Increase Max. Life +50
- 3 peças – Increases Defense +40
- 4 peças – Double Damage Chance +15
- 5 peças – Increases Critical Damage Chance +15
Set completo

- Increase Excellent Damage Chance
- Increase Critical Damage
- Increase Excellent Damage
- Ignore Enemy's Defense
Freyya Noble Pixie Set
4 peças · item level 91 *Noble Pixie Armor, Noble Pixie Pants, Noble Pick Market, Noble Pixie Boots*

- 2 peças – Double Damage Chance +20
- 3 peças – Increases Defense +60
- 4 peças – Increase Wizardry Damage +10
Set completo

- Increases Critical Damage Chance
- Increase Excellent Damage Chance
- Increase Critical Damage
- Increase Excellent Damage
Maat Noble Pixie Set
4 peças · item level 91 *Noble Pixie Helmet, Noble Pixie Armor, Noble Pixie Pants, Noble Pick Market*

- 2 peças – Increase Wizardry Damage +15
- 3 peças – Double Damage Chance +10
- 4 peças – Increase Skill Damage +30
Set completo

- Increase Max. Life
- Increases Critical Damage Chance
- Increase Excellent Damage Chance
- Ignore Enemy's Defense

Itens ancient também trazem um bônus de status oculto por tier (Tier I +5, Tier II +10 no status do set) e só podem ser obtidos no Illusion Temple, Blood Castle, Chaos Castle e em drops de chefes.

## Asas

Cinco asas ao longo da progressão dela, renderizadas a partir do client. A master tree adiciona Eternal Wings Defense Strengthener e Eternal Wings Attack Strengthener, então o slot das costas também é um item ofensivo para ela.  Wings of Heaven
Lv 150 · 10 def Wings of Soul
Lv 215 · 30 def Eternal Wings
Lv 400 · 45 def Storm's Wings
Lv 800 · 155 def Wings of Eternity
Lv 1,200 · 175 def

| Asas | Nível | Defesa | Passo |
| --- | --- | --- | --- |
| Wings of Heaven | 150 | 10 | – |
| Wings of Soul | 215 | 30 | +20 |
| Eternal Wings | 400 | 45 | +15 |
| Storm's Wings | 800 | 155 | +110 |
| Wings of Eternity | 1,200 | 175 | +20 |

Storm's Wings, no nível 800, é o salto que importa — +125 de defesa em um único passo, mais de quatro vezes o que as Eternal Wings de nível 400 davam. As Wings of Eternity, no nível 1,200, adicionam só mais 20 em cima disso; pegue-as pelas opções de 5ª classe, não pelo número base.

## Como Jogar de Lemuria Mage

Energy é o status. Strength e Agility têm limites fixos que você atinge uma vez e esquece.

### 1. Circle mage – a build para a qual a classe foi desenhada

Limite Strength em 164 e Agility em 69 (suficiente para qualquer orb e escudo de mastery), e coloque tudo o mais em Energy. Você precisa de 1,250 para Ultimate Force, 1,058 para Expansion of Wizardry e 535 para o próprio orb. Gaste pontos de master em uma trilha de magic circle — primeiro chance de criação e taxa de sucesso, dano depois.

### 2. Shield mage

Os mesmos status, mas você pega Shield Strengthener, Shield Mastery, Shield Block, Protection Shield e Steel Armor. Como o Mage Shield carrega Poder Mágico, esse é o único investimento defensivo em MU Online que também aumenta o seu dano. É a build natural se você é o parceiro de Bond do Illusion Knight e precisa sobreviver ficando do lado dele.

### 3. Bond support

Construída em torno de uma dupla fixa. Você pega Expansion of Wizardry Power Up and Mastery (40 pontos), Cure, Earth Prison Strengthener e os nodes de buff de beginner, e deixa o Illusion Knight carregar o dano enquanto o cordão do bond faz o trabalho passivo. Só vale a pena se você realmente tiver um parceiro — sozinha, essa build é fraca.

| Build | Prioridade de status | Principais nodes de master | Melhor para |
| --- | --- | --- | --- |
| Circle mage | Energy → STR 164 → AGI 69 | Uma trilha de círculo completa, Orb Strengthener + Mastery, Min/Max Wizardry | Jogo geral — a opção padrão |
| Shield mage | Energy → Stamina → STR 164 | Shield Strengthener + Mastery, Shield Block, Protection Shield, Steel Armor | Sobrevivendo em parties e no PvP |
| Bond support | Energy → Stamina | Expansion of Wizardry Power Up + Mastery, Cure, Earth Prison Strengthener | Jogando em dupla fixa com um Illusion Knight |

Três erros para evitar. Primeiro, distribuir pontos de master entre as três trilhas de magic circle — você acaba com três círculos que raramente acertam, em vez de um que acerta com consistência. Segundo, tratar o escudo como opcional: ele dá 382 de Poder Mágico no Imperial, mais do que a maioria das classes tira da arma inteira. Terceiro, sair correndo do Geist para o Blood Angel Mage no nível 400 — isso é um downgrade de 16 pontos de defesa.

## Perguntas Frequentes

### A Lemuria Mage pode usar escudo?

Sim, e esse é o principal motivo para jogar com ela. Ela tem 20 escudos, 12 dos quais são Mage Shields que carregam Poder Mágico além de defesa. O Imperial Mage Shield dá 157 de defesa e 382 de Poder Mágico - o maior Poder Mágico entre todos os escudos de MU Online. Só o Rune Wizard tem algo comparável, e o dele chega no máximo a 363.

### O que é o Bond entre a Lemuria Mage e o Illusion Knight?

Uma mecânica de party exclusiva dessas duas classes. Quando uma Lemuria Mage e um Illusion Knight estão na mesma party, quatro entradas de buff são ativadas: os dois personagens em Bond causam mais dano, o resto da party recebe um bônus de dano menor, e um cordão visível se forma entre os dois, causando dano em monstros que o tocarem. Não custa nada - nem mana, nem AG, nem pontos de skill.

### O que são as Magic Circles, e elas são exclusivas da Lemuria Mage?

Elas são o sistema de debuff de 4ª classe, e NÃO são exclusivas dela - todas as treze classes recebem os mesmos 55 nodes. Os ataques têm chance de deixar um círculo no chão em uma de três trilhas: Poison, Chilling ou Bleeding. Cada uma pode evoluir para uma forma mais forte (Addiction, Freezing, Hemorrhage) e cada uma tem um finalizador que a detona - Poison Storm, Frozen Slayer e Bloodying Hit. Elas combinam bem com ela porque sua skill de spam, Marvel Burst, não tem cooldown, então ela planta círculos mais rápido do que uma classe baseada em golpes pesados e lentos.

### Devo distribuir os pontos de master entre as três trilhas de magic circle?

Não. Os nodes são por trilha, então distribuir os pontos te dá três círculos que raramente acertam, em vez de um que acerta, evolui e detona com consistência. Escolha uma trilha e pegue os nodes de chance de criação e taxa de sucesso do debuff antes de qualquer node de dano.

### Quanta Energy uma Lemuria Mage precisa?

Pelo menos 1,250, que é o requisito de Ultimate Force - seu único ataque com alcance 7 e o requisito mais alto da classe. Expansion of Wizardry exige 1,058, Decay 953, Ice Storm 849 e o set Geist 1,140. Na prática, Energy é o único status dela depois que Strength chega a 164 e Agility a 69.

### Qual é a melhor skill da Lemuria Mage?

Marvel Burst, em termos de eficiência - 70 de dano por 5 de mana no nível 25, sem cooldown e exigindo apenas 104 de Energy. Ultimate Force bate mais forte, com 180, e alcança uma casa a mais, mas custa 92 de mana e é travada atrás de 1,250 de Energy.

### Qual é a melhor arma da Lemuria Mage?

Imperial Orb, no nível 1,600 - 594 de Poder Mágico e 704-714 de dano físico. Os dois orbs Legendary são, na verdade, mais fáceis de usar do que os orbs de mastery abaixo deles: 159 STR / 64 AGI / 530 ENE contra os 164 / 69 / 535 que vão de Silver Heart a Lightning.

### Qual orb devo usar antes dos tiers de mastery?

O Blessed Archangel's Absolute Orb, com 258 de Poder Mágico. Ele não tem requisito de nível, supera facilmente Blood Angel (155), Dark Angel (175) e Holy Angel (223), e chega quase no nível do Soul Orb de nível 900 (255) exigindo mais ou menos metade da Energy.

### Devo correr para o primeiro set de mastery?

Não. O Geist, no nível 400, tem 238 de defesa total contra os 222 do Blood Angel Mage, então o primeiro set de mastery é, na verdade, um downgrade. O problema é que o Geist exige 1,140 de Energy e 298 de Strength, o que é mais difícil de vestir do que qualquer set de mastery - todos eles ficam fixos em 220 STR / 52 AGI / 888 ENE.

### Qual é o melhor set da Lemuria Mage?

Imperial Mage, no nível 1,600 - 2,644 de defesa somando as cinco peças. Mas o maior salto isolado dela é de Lightning para Temple Guard, com +343 de defesa, que acontece no nível 1,500 junto com um salto de 112 pontos de Poder Mágico no orb e 111 no escudo. O nível 1,500 é, de longe, o maior pico de poder dela; o salto para Imperial adiciona apenas 116 de defesa.

### Quão grande é a master tree da Lemuria Mage?

69 nodes, empatada em quarto lugar com o Grow Lancer. O Magic Gladiator tem 77, a Elf 75 e o Dark Knight 70. No outro extremo, o Gun Crusher tem 56 e o Slayer 58.

### Quais asas a Lemuria Mage usa?

Wings of Heaven no nível 150, Wings of Soul no 215, Eternal Wings no 400, Storm's Wings no 800 e Wings of Eternity no 1,200. Storm's Wings é o salto que realmente importa, com +125 de defesa; as Wings of Eternity adicionam só mais 20 em cima do número base.

## Continue Lendo

| Guia | Por que ajuda |
| --- | --- |
| Guia de Dark Wizard | De onde vem a lista de magias herdadas dela. |
| Guia do Rune Wizard | A outra classe com Poder Mágico nos escudos. |
| Guia do White Wizard | O conjurador que preenche a mão secundária com um livro. |
| Guia do Summoner | Uma comparação completa entre casters. |
| Todos os guias do MU Online | Todo guia de classe, season e sistema. |
