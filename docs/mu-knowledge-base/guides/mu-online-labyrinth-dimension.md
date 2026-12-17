---
title: "MU Online Labyrinth of Dimensions Guia – Andares, Missões & Liga"
url: "https://muonline.net/pt/guides/mu-online-labyrinth-dimension/"
category: "guides"
---

# MU Online Labyrinth of Dimensions Guia – Andares, Missões & Liga

## O Que é o Labyrinth of Dimensions

O Labyrinth of Dimensions é a escalada de andares estilo roguelike de MU Online. Você entra em uma grade de salas montadas a partir de pedaços de locais de caça reais, cumpre o que cada sala exige e segue por uma porta adiante. Cada andar que você limpa deixa o próximo mais difícil — e essa escala está escrita nos arquivos do servidor, não é improvisada.

É a coisa mais próxima que MU tem de uma dungeon run: curta, repetível, pontuada, e não importa quanto equipamento você tem, contanto que consiga sobreviver ao andar em que está.

## Como uma Corrida é Montada

O labirinto não é ruído aleatório. O servidor já vem com 30 layouts prontos, cada um uma grade de 10×10 salas, e escolhe um por corrida.

| Tipo de sala | Salas por layout | O que faz |
| --- | --- | --- |
| Sala normal | 61 de 100 (61%) | Limpe ou atravesse |
| Sala de missão | 37 de 100 (37%) | Complete o objetivo para abrir as saídas |
| Sala de chefe | 1 de 100 (1%) | O chefe do andar |
| Entrada | 1 de 100 (1%) | Onde você entra |

Então pouco mais de um terço de cada andar é uma sala de missão trancada e o resto é terreno aberto — um andar nunca é um caminho reto, e também nunca é só objetivo atrás de objetivo.

## As Salas São Mapas Reais

Cada sala é um pedaço de um local de caça real de MU. O servidor define 38 modelos de sala tirados destes mapas: Os modelos de sala mais usados — pedaços destes mapas reais costurados em um andar de 10×10.

Lorencia, Noria, Lost Tower, Tarkan, Ferea, Aida, Kanturu Ruins, Karutan 1, Karutan 2, Raklion (Field), Raklion (Boss Zone), Swamp of Calmness, Acheron, Debenter, Uruk Mountain, Vulcanus, Land of Trials (Siege Hunting Zone), Nixie Lake, Dungeon, Devias, Arena, Devil SquaRE 1~4.

Eles não são usados de forma igual. Nos layouts existentes, os modelos de sala mais usados são Raklion (Boss Zone) (3 salas por andar), Dungeon (3 salas por andar), Uruk Mountain (3 salas por andar), Devias (3 salas por andar), Swamp of Calmness (3 salas por andar), Arena (3 salas por andar) — então se um trecho do labirinto parecer familiar, é porque é mesmo.

## Salas de Missão

Uma sala de missão trava as saídas até você terminar o objetivo. O servidor define estes tipos de objetivo:

| Objetivo | Meta neste servidor |
| --- | --- |
| Matar um número definido de monstros | 15 monstros |
| Matá-los dentro de um tempo limite | 15 monstros |
| Causar um total de dano | 1,500,000 de dano |
| Sobreviver por um tempo definido | 60 segundos |
| Matar sem ser atingido | 15 monstros |
| Matar um tipo específico de monstro | 15 monstros |
| Causar dano dentro de um tempo limite | 150,000 de dano |

Os objetivos de matar pedem uma mistura de três tipos de monstros ao mesmo tempo, então builds de alvo único demoram mais aqui do que builds de AoE. Os objetivos de dano — 1,500,000 em uma sala, ou 150,000 contra o relógio — são os que travam personagens mal equipados.

## O Dimension Goblin

Labyrinth Goblin
vende entradas e paga pontuaçõesPortal of Dimension
a porta entre as salas

Um goblin especial (índice de monstro 757) pode aparecer enquanto você corre, com 20% de chance por zona elegível, em até 10 zonas ao mesmo tempo. Matá-lo vale 2,000 pontos de liga — mais do que limpar qualquer andar único abaixo do 41º.

Na prática: se um goblin aparecer, largue o que estiver fazendo e mate-o. É a ação de maior valor disponível dentro do Labyrinth.

## Escala dos Andares — os Números Reais

Os monstros são multiplicados por um fator específico de cada andar. Essa é toda a curva de dificuldade, direto do `LabyrinthOfDimension.xml`:

| Andar | Vida | Dano | Defesa | Nível |
| --- | --- | --- | --- | --- |
| 1 | ×1.0 | ×1.1 | ×1.0 | ×1.0 |
| 5 | ×1.4 | ×1.8 | ×2.2 | ×1.4 |
| 10 | ×1.9 | ×3.3 | ×3.7 | ×1.9 |
| 15 | ×2.4 | ×4.3 | ×5.2 | ×2.4 |
| 20 | ×2.9 | ×5.3 | ×6.7 | ×2.9 |
| 25 | ×3.4 | ×6.3 | ×7.8 | ×3.4 |
| 30 | ×3.9 | ×7.3 | ×8.8 | ×3.9 |
| 35 | ×4.4 | ×8.3 | ×9.4 | ×4.4 |
| 41 | ×5.0 | ×9.5 | ×10.0 | ×5.0 |

O labirinto vai até o andar 41. Nesse ponto os monstros têm ×5.0 de HP, batem com ×9.5 e carregam ×10.0 de defesa. Note o formato disso: a defesa sobe mais rápido (×10.0 no final), o dano em segundo lugar, o HP é o que sobe mais devagar. Isso significa que a parede que você bate normalmente é o seu próprio dano, não a sua sobrevivência — um personagem tanque pode ficar parado no andar 41 e ainda assim não conseguir matar nada.

A experiência é definida como ×0 em todos os andares. O Labyrinth paga em recompensas e pontos de liga, nunca em níveis — não jogue nele para farmar exp.

## Pontuação da Liga

O Labyrinth funciona como uma liga mensal. Os pontos vêm de quatro lugares:

| Ação | Pontos |
| --- | --- |
| Matar um Dimension Goblin | 2,000 |
| Primeira corrida do dia | 1,000 |
| Terminar rápido (em menos de 20 minutos) | 250 |
| Limpar um andar | 50 × número do andar, reduzido pela metade em repetições |

Os pontos por andar escalam de forma linear — o andar 1 paga 50 na primeira limpeza e 25 em repetições, o andar 41 paga 2050 e 1025. Como as repetições valem exatamente a metade, a liga recompensa muito mais subir mais fundo do que farmar um andar que você já venceu.

O arquivo de agendamento roda um novo ciclo a cada 7 dias, com um dia de reset no início de cada semana, terminando no dia 29 do mês.

## Recompensas

Limpar andares dropa Labyrinth Boxes em três graduações — Lower, Medium e Higher — com as melhores graduações liberadas apenas em andares mais profundos. O conteúdo das caixas é configurado por servidor, então confira a lista de drops do seu próprio servidor, mas a graduação que você ganha é decidida apenas por até onde você chega.

Combinado com a classificação da liga no fim de cada ciclo, isso dá dois motivos separados para tentar chegar mais fundo: a graduação das caixas no caminho e a posição no ranking no final.

## Como Rodar Bem

- Leve AoE. Salas de missão pedem vários tipos de monstro ao mesmo tempo; dano de alvo único dobra seu tempo de limpeza.
- Corra atrás de todo goblin. Com 2,000 pontos, ele supera limpar vários andares.
- Faça a primeira corrida do dia. 1,000 pontos só por entrar uma vez por dia.
- Fique de olho no relógio. Terminar em menos de 20 minutos vale 250 pontos extras, então uma corrida rápida e rasa pode superar uma lenta e profunda.
- Pare de subir quando parar de matar. A defesa escala mais rápido que qualquer outra coisa; o andar onde seu dano trava é o seu teto real.
- Não jogue para conseguir experiência. Ela é zerada de propósito.

## Perguntas frequentes do Labyrinth of Dimensions

### Quantos andares tem o Labyrinth of Dimensions?

A configuração do servidor define 41 andares, cada um com seus próprios multiplicadores de monstros.

### O Labyrinth of Dimensions dá experiência?

Não. O multiplicador ExpLevel é 0.0 em todos os andares. As recompensas vêm das Labyrinth Boxes e da liga mensal, não de subir de nível.

### O layout do Labyrinth é aleatório?

As salas vêm de 38 modelos tirados de locais de caça reais, organizados em uma grade de 10×10. O servidor já vem com layouts prontos em vez de gerar um novo a cada corrida.

### Quanto vale o Dimension Goblin?

Matá-lo vale 2,000 pontos de liga nesta configuração — mais do que limpar qualquer andar antes do último.

### Por que eu não consigo matar nada nos andares mais profundos?

Porque a defesa escala mais forte que o HP. No último andar os monstros têm 10.0 vezes a defesa normal, mas apenas 5.0 vezes o HP normal, então o seu dano falha antes da sua sobrevivência.

### Como funcionam os pontos de liga?

Limpar um andar paga 50 pontos por número do andar, reduzido pela metade em repetições. Além disso: 2,000 por um goblin, 1,000 pela primeira corrida do dia e 250 por terminar em menos de 20 minutos.

## Continue Lendo

| Guia | Por que ajuda |
| --- | --- |
| Todos os eventos de MU Online | Todos os eventos com horário e recompensas. |
| Todos os mapas | Os locais de caça de onde as salas do Labyrinth são recortadas. |
| Ruud e Equipamento de Mastery | Onde as recompensas das caixas são gastas. |
| Todos os guias do MU Online | Todos os guias de classe, mapa e sistema. |
