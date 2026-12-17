---
name: mu-online-kb
description: >-
  Local Portuguese MU Online knowledge base (157 guides + 19 item database categories
  extracted from muonline.net/pt/, up to Season 21). Use this skill whenever the user
  asks about MU Online classes, skills, Master/4th Skill Trees, stat builds, items,
  weapons, armor sets, Ancient/Excellent/Socket/Mastery/Legendary equipment, wings,
  Chaos Machine recipes, jewels, Ruud, pentagrams, errtels, ability cards, quests,
  maps, bosses, invasions, events, or Season changelogs — or when configuring or
  developing MU Online server/web data in MuMercedao that requires accurate game data.
---

# MU Online Knowledge Base (`docs/mu-knowledge-base`)

Este repositório contém uma base de conhecimento local completa sobre **MU Online** (em português, extraída de `muonline.net/pt/`, cobrindo até a Season 21) localizada em:

`docs/mu-knowledge-base/`

## Estrutura da Base

- **`docs/mu-knowledge-base/INDEX.md`**: Catálogo completo dos 176 documentos agrupados por tema, com títulos e seções (`##`) de cada arquivo.
- **`docs/mu-knowledge-base/guides/`** (157 arquivos): Guias detalhados de todas as 16 classes, skills, Master Skill Tree, 4ª Skill Tree, evoluções de classe, asas (Small até 5th Level + Wing Cores/Relics), Chaos Machine, Jewels, sets, sistemas de poder, mapas, bosses, eventos e temporadas (Season 1 até Season 21).
- **`docs/mu-knowledge-base/item-database/`** (19 arquivos): Tabelas completas de itens com dano, magia, requisitos de status e classes (espadas, machados, cajados, arcos, escudos, armaduras, asas, jewels, muun, pets, scrolls, etc.).

## Como Consultar (Workflow)

1. **Localize o arquivo exato** lendo `docs/mu-knowledge-base/INDEX.md` (ou buscando termos específicos dentro de `docs/mu-knowledge-base/` com grep/`Select-String` quando precisar achar um item, skill ou receita específica).
2. **Leia apenas os arquivos relevantes** — nunca carregue toda a base de uma vez no contexto.
3. **Priorize os dados da base local** ao responder dúvidas sobre mecânicas, fórmulas, requisitos de status, tabelas de skills, receitas da Chaos Machine ou atributos de itens, citando o arquivo consultado quando útil.
4. **Confronte com o código/servidor local** (`server/`, `client/`) quando a tarefa for sobre regras customizadas do MuMercedao.
