---
title: "MU Online Dark Horse e Dark Raven – Como Fazer, Upar e Usar os Pets do Dark Lord"
url: "https://muonline.net/pt/guides/mu-online-dark-horse-dark-raven/"
category: "guides"
updated: "Última atualização: 26 de setembro de 2026"
---

# MU Online Dark Horse e Dark Raven – Como Fazer, Upar e Usar os Pets do Dark Lord

Nesta página: Dark Horse · Dark Raven · Como fazer · Níveis e status · Divine Horse e Spirits · Durabilidade e reparo · Perguntas frequentes

O Dark Horse e o Dark Raven são os dois pets que definem o Dark Lord: o cavalo é uma montaria que adiciona defesa, absorve dano e conjura o ataque em área Earthquake; o corvo é uma ave que luta ao seu lado com ataque próprio, direcionado pelo seu status Command. Os dois são feitos na Chaos Machine a partir de um item Spirit, os dois sobem do nível 1 ao 50 lutando, e a Season 16 adicionou as versões aprimoradas deles, o Divine Horse e os Divine Spirits. As renderizações abaixo são visualizações rotativas do client da Season 21; os números vêm dos arquivos de fórmula do servidor e de configuração dos pets. Dark Horse — renderização do client da Season 21Dark Raven — renderização do client da Season 21Divine Horse — renderização do client da Season 21Fire Divine Spirit — renderização do client da Season 21

## Dark Horse

| Propriedade | Valor |
| --- | --- |
| Classe | Somente Dark Lord (Season 1) |
| Slot | Slot de pet — você monta nele; não pode ser usado junto com Fenrir, Dinorant ou Uniria ao mesmo tempo |
| O que ele dá | Defesa que cresce com o nível do pet, absorção de dano que cresce com o nível do pet, velocidade de movimento montado, e a skill Earthquake (dano em área ao redor do cavalo, que escala com o nível do pet e o Command) |
| Níveis | 1 a 50, ganha experiência com seus kills enquanto estiver invocado |
| Durabilidade | 255, cai com os hits recebidos e com o Earthquake; reparado com Jewel of Bless no pet trainer |
| Earthquake nesta configuração | Dano da skill × 250% (`DarkHorseDamageMultiplier = 250` no CalcCharacter.ini) — o oficial é 100% |

## Dark Raven

| Propriedade | Valor |
| --- | --- |
| Classe | Somente Dark Lord (Season 1) |
| Slot | Slot de ajudante (o item “Dark Spirit”) — funciona junto com o cavalo |
| O que faz | Ataca sozinho, com dano baseado no nível do pet, no nível do personagem, em Energy e Command; a velocidade de ataque e a taxa de acerto também escalam com Command |
| Modos de ataque | Normal (ataca o que você ataca), Random, alvo Weakest (mais fraco), alvo Strongest (mais forte), Idle (parado) — troca pela janela de comando do raven |
| Níveis | 1 a 50; experiência própria, vinda dos próprios kills |
| Durabilidade | 255, cai a cada ataque; reparado com Jewel of Bless |
| Nesta configuração | Ataque do raven × 250%, e taxa de dano PvM do Dark Spirit em 200% (`[DarkSpirit] PvMDamageRate`) — um buff de servidor privado, o oficial é 100% |

## Como Fazer (Chaos Machine)

Os dois vêm de um item Spirit que dropa de monstros (o Spirit do cavalo em mapas de nível 60–80, como Lost Tower e Tarkan; o Spirit do raven nas faixas de nível de Dungeon e Atlans — é o mesmo item “Spirit”, só muda o nível: Spirit +0 = Dark Horse, Spirit +1 = Dark Raven). Leve até o Chaos Goblin:

| Pet | Ingredientes | Zen | Sucesso (oficial) |
| --- | --- | --- | --- |
| Dark Horse | Spirit (Dark Horse) + 1 Jewel of Chaos + 5 Jewel of Bless + 5 Jewel of Soul + 5 Jewel of Creation | 5,000,000 | 60% |
| Dark Raven | Spirit (Dark Raven) + 1 Jewel of Chaos + 2 Jewel of Bless + 2 Jewel of Soul + 2 Jewel of Creation | 1,000,000 | 60% |

Se falhar, todos os ingredientes são perdidos, incluindo o Spirit. Muitos servidores privados vendem os dois pets na loja ou no cash shop e aumentam a taxa de mix para 100%; a configuração da Season 21 usada nestes guias utiliza o mix padrão. O resultado sempre começa no nível 1 do pet.

## Níveis e Status

- A experiência do pet vem de kills de monstros enquanto o pet está invocado; o raven só ganha nível com os kills que ele mesmo faz, então deixe-o em Strongest ou Normal, não em Idle.
- Os dois têm limite no nível 50. O nível fica salvo no item: um cavalo nível 50 vendido ou trocado mantém o nível.
- Dark Horse: defesa e absorção sobem a cada nível — um cavalo nível 50 é o maior bônus defensivo isolado que um Dark Lord tem antes do equipamento de mastery. O dano do Earthquake sobe com o nível do pet e com Command.
- Dark Raven: o dano é nível do pet e nível do personagem, multiplicado por Energy e Command. Command é o status que faz o raven acertar: ele aumenta dano, velocidade de ataque e taxa de acerto ao mesmo tempo, por isso as builds de Dark Lord colocam 500+ pontos em Command.
- A velocidade para upar depende do mapa: mate muitos monstros fracos em vez de poucos fortes, já que a experiência do pet é por kill.

## Divine Horse e Divine Spirits (Season 16+)

A Season 16 substituiu a dupla clássica, no topo, pelo Divine Horse e três Divine Spirits elementais (Fire, Ice, Holy). Mesma ideia, fórmulas novas — extraídas da seção de pets do `FormulaData.xml` do servidor:

| Pet | Nível máximo | Efeito | No nível 50 |
| --- | --- | --- | --- |
| Divine Horse | 50 | Aumento de defesa `2.75% + 0.25% × level`; aumento de defesa elemental `1.75% + 0.25% × level`; acumula com o Dark Lord Mastery Shield, com limite de +1,500 de defesa / +500 de defesa elemental | +15.25% de defesa, +14.25% de defesa elemental |
| Divine Spirits (Fire / Ice / Holy) | 50 | Poder de ataque `(level × 4 + character level × 2.5) × (1 + (Energy/100 + Command/5)/100)`; velocidade de ataque `80 + level × 0.6 + Command/60` (limite 200); a taxa de acerto escala com o nível total e o nível do pet | Um Dark Lord nível 1,000 com 1,000 de Command e 500 de Energy: cerca de 8,235 de ataque, velocidade 126 |

Experiência do pet para alcançar um nível: `(level × 750,000 × (level − 1)) / 10 + (level − 1) × 1,000,000` — cerca de 233 milhões para chegar ao nível 50. Os pets divinos vêm de boxes de boss e de evento da Season 16+ (o Divine Fall Bead / Miracle Box nesta configuração), em vez de um mix na Chaos Machine; os spirits Fire, Ice e Holy diferem só no elemento do golpe. O *Holyangel Spirit* e o *Ancestral Spirit* da loja de Ruud são materiais de set de mastery, não pets.

## Durabilidade e Reparo

Os dois pets têm 255 de durabilidade. O cavalo perde durabilidade quando você recebe hits e conjura Earthquake; o raven perde a cada ataque. Em 0, o pet para de funcionar, mas não é perdido. Repare no NPC pet trainer (Lorencia, Noria, Devias) — pagando em Zen, ou alimentando com um Jewel of Bless, que restaura uma boa parte de uma vez. Nesta configuração, a perda de durabilidade está ativada para os dois (`DurDownDisable_DarkHorse / DarkRaven = 0`); alguns servidores desativam isso por completo.

## Continue Lendo

| Guia | Por que ajuda |
| --- | --- |
| Dark Lord | A classe à qual os dois pets pertencem. |
| Pets e Montarias | Todos os outros pets comparados. |
| Fenrir | A outra opção de montaria do Dark Lord. |
| Chaos Machine | Todas as combinações em um só lugar. |

## Perguntas Frequentes

Como fazer um Dark Horse no MU Online?
Chaos Machine: Spirit of Dark Horse + 1 Jewel of Chaos + 5 Jewel of Bless + 5 Jewel of Soul + 5 Jewel of Creation + 5,000,000 de Zen, 60% de sucesso nas regras oficiais. O Spirit dropa de monstros pela região de Lost Tower e do nível do Tarkan.

Como fazer um Dark Raven?
Chaos Machine: Spirit of Dark Raven (o item Spirit em +1) + 1 Jewel of Chaos + 2 Jewel of Bless + 2 Jewel of Soul + 2 Jewel of Creation + 1,000,000 de Zen, 60% de sucesso.

O que o Dark Horse faz?
É a montaria do Dark Lord: adiciona defesa e absorção de dano que crescem com o nível dele até 50, dá velocidade de montaria e conjura Earthquake, um ataque em área que escala com o nível do pet e o Command.

O que o Dark Raven faz?
Ele luta sozinho ao lado do Dark Lord. O dano, a velocidade de ataque e a taxa de acerto dele escalam com o nível do pet, o nível do personagem, Energy e Command; você pode configurá-lo para atacar seu alvo, o mais fraco, o mais forte ou alvos aleatórios.

Qual é o nível máximo do Dark Horse e do Dark Raven?
Nível 50 para os dois, e também para o Divine Horse e os Divine Spirits da Season 16.

Como eu reparo um Dark Horse ou Dark Raven?
No NPC pet trainer, pagando em Zen, ou com um Jewel of Bless, que restaura a durabilidade de uma vez. A durabilidade é 255 e o pet nunca é destruído ao chegar em 0.

O que é o Divine Horse?
É a evolução da Season 16 do Dark Horse: até +15.25% de defesa e +14.25% de defesa elemental no nível 50, acumulando com o Dark Lord Mastery Shield. O equivalente dele é o Divine Spirit elemental (Fire, Ice ou Holy) que substitui o Dark Raven.
