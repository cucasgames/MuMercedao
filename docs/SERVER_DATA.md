# Dados do servidor IGCN Season 22

A origem consultada fica em `IGCN/IGC.Server Suite-FULL-22.1.1.0 T2/Server/Files/Data`. O conversor gera o catálogo de jogo compartilhado pelo backend e pelo cliente web.

| Arquivo ou diretório | Dados de referência | Integração atual |
|---|---|---|
| `Monsters/MonsterSpawn.xml` | 70 mapas e 12.793 registros de spawn no XML. Tipo 0 reúne os pontos de NPC em Lorencia. | O web importa o mapa 0 e filtra os NPCs e monstros pelos modelos suportados. |
| `Monsters/MonsterList.xml` | Identidade e atributos dos NPCs e monstros. | O catálogo web tem dez definições de monstros e 23 grupos de spawn. |
| `Shops/NPC(*).xml` | 35 arquivos. As entradas têm abas, categoria e índice do item, nível, durabilidade e opções. Há dois arquivos com o ID 250. | O web tem os catálogos de Hanzo, Lumen e Pasi. O conversor filtra itens sem versão web e preserva alguns itens iniciais adicionados pelo projeto. |
| `Items/ItemList.xml` e `Items/Drop/` | Itens, restrições, modelos e regras de queda. | O servidor web tem 653 itens e usa sua própria distribuição de drops. |
| `Skills/SkillList.xml` | 970 entradas com identificadores, requisitos, atributos e custos de mana/BP. | 11 habilidades foram selecionadas na branch de skills. |
| `Skills/SkillRequire.xml`, `SkillAOETargetting.xml`, `Skill_UseArea.xml` e `SkillTreeData_*.xml` | Requisitos de equipamento e árvore, regras de área, contexto e progressão. | Referência para as próximas etapas. |
| `Scripts/Skills/*.lua` e `Scripts/Character/CalcCharacter.lua` | Fórmulas e efeitos por classe. | A primeira rodada consultou os efeitos de Summoner e Fairy Elf. Algumas regras do protótipo web permanecem. |
| `Map/MapList.xml`, `Map/MapAttribute.xml` e `Map/Terrains/` | Identificação e regras dos mapas, colisão e zonas seguras. | A colisão de Lorencia usa a matriz derivada de `00_Lorencia.att`. |
| `Warps/GateSettings.xml`, `MoveLevel.xml` e `MoveReq.xml` | Portais, destinos e requisitos de teleporte. | Os atalhos atuais são preset locais de Lorencia. |

## NPCs de Lorencia

O XML contém 17 pontos do tipo NPC no mapa 0. O web renderiza seis desses pontos, com dois Safety Guardians (240) e quatro Shadow Phantom Soldiers (257). Também renderiza três mercadores com posições configuradas no conversor.

| NPC web | ID | Posição no web | Catálogo original / web |
|---|---:|---|---:|
| Hanzo | 251 | 116, 141 | 25 / 25 |
| Lumen | 255 | 123, 135 | 27 / 17 |
| Pasi | 254 | 119, 113 | 55 / 48 |

As contagens originais são de entradas XML. As contagens web são chaves únicas de itens suportados após o filtro e os acréscimos. Amy (253) tem 39 entradas em seu próprio XML. Esse catálogo ainda não foi ligado a um NPC em Lorencia. Antes de importar mais lojas, identificar o modelo de cada NPC, decidir como tratar as abas e opções e cruzar os IDs com os pontos dos mapas.

## Primeira rodada de skills

Drain Life (214) atinge um inimigo e recupera vida da Summoner. Chain Lightning (215) pode alcançar até três inimigos, com dano decrescente a cada salto. Os pergaminhos 15:20 e 15:19 usam os requisitos de classe, nível e Energia de suas skills. Habilidades já concedidas pelo jogo continuam no personagem. Heal consome a mana do catálogo e respeita a recarga de combate. O HUD recebe a seleção confirmada pelo servidor.

As duas skills de Summoner foram verificadas com fixtures de teste. O pergaminho de Chain Lightning tem DropLevel 75 e a obtenção natural ainda depende de inimigos elegíveis. O balanceamento global, os requisitos de uso e a curva de aprendizado das demais skills seguem em revisão.
