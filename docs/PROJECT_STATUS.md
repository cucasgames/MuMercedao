# Status do Projeto — Mu Mercedes

> 18/12 · 179 skills regulares S22 ativas na VPS junto com as 11 já ajustadas. Aprendizado por requisito, arma ou pergaminho 214/215. Ataque, área, cura, buff e teleporte gastam mana, AG e recarga. Árvores master e de 4ª classe continuam só no catálogo. A publicação saiu da árvore local não commitada de `feat/s22-gameplay`.

> 18/12 · Câmera S22 adaptada com F6, F7, PageUp e PageDown. Nomes projetados depois da câmera, rotação e interpolação ajustadas ao tempo. Custos 5/7 no servidor. HUD com dicas de EXP, buff com duração e reconexão limitada em falhas transitórias.

> 18/12 · Effect S22 no VPS. Guia F1 com 333 BMD (324 com malhas), 373 configurações EIN e 860 texturas incluindo 14 dependências. Recursos sob demanda.

> Skill S22 importada. 237 modelos, 12 animações sem malha, 440 texturas e atlas. F1 → Modelos de Skill carrega a prévia por demanda. K e HUD usam IconNumber. As 11 habilidades ajustadas continuam em `game_db.json`; as outras 179 regulares vêm de `skills_s22.json`.

> Player importado recursivamente com 689 BMDs, 498 texturas e 60 aparências nas 16 classes. A criação só salva a classe base. A prévia é local.

> Auditoria de Data em docs/bmd com 13.081 arquivos. Sem alteração de produção.

> Cliente Test Season 22/Data/Local alimenta dicas e guia F1 sob demanda. Os XMLs Server/Files/Data continuam como autoridade. Veja LOCAL_S22.json.

> Publicado ad8e17c com ficha C, inventário I/V, acessórios e bloqueio de ataque na zona segura.

> Lote de 17/12. Baú por personagem, barra de skills, dicas e limite 2000 sem reset. Dez classes com modelos provisórios.

> Classes extras partem do roster de SkillList.xml S22; seus corpos disponíveis têm rótulo provisório e copiam arquétipo apenas para fórmula inicial. ClassQuest.xml e as árvores master de 3ª/4ª classe S22 estão disponíveis no catálogo; a progressão de classe e alocação de master points ainda não está ativa.

> Dois anéis independentes, pingente e auxiliar com requisitos, troca e persistência. Classificação pelo Slot da seção 13 de ItemList.xml.

> Ficha à esquerda e mochila à direita com atalhos preservados. Oito espaços de equipamento e grade de oito colunas com dimensões dos itens. Testes em instância isolada da VPS com personagem temporário.

> Publicados em 9a0025f o HUD, AG/SD, câmera e iluminação, animações, lojas, rosto do mago e troca automática das armas em zona segura.

> Arma presa à coluna dentro da zona segura e à mão fora dela. Testados Skull Staff com Small Shield e Short Sword. Seleção mantém a pose com arma.

> VPS isolada validada com os 12 testes de servidor, abertura das três lojas e compra e venda na Lumen pelo navegador. Pad Helm e Skull Staff testados com Small Shield na seleção e em Lorencia.

> Espadas da seção 0 recebem correção local na seleção e em Lorencia. O evento combat_fx dispara uma reprodução por golpe. O servidor informa o atacante e o intervalo. O teste de animação com os dez tipos de monstro do catálogo confirmou caminhada, movimento dos ossos durante o ataque e retorno à espera.

> Revisão de Lorencia — Validado em instância de teste da VPS o HUD compacto com AG e SD, câmera ajustada, luz quente na ponte e prévia temporária do chat. AG é consumido conforme BPUsage e recupera no ciclo do jogo. SD calcula limite e recupera na zona segura.

> Publicação 408272b — Publicados em 408272b o chat recolhido, o minimapa sob demanda, o carregamento por etapas, o enquadramento ajustado e as mudanças de Heal, Drain Life e Chain Lightning. O banco persistente permanece fora do pacote.

> Carregamento por etapas — Na branch feat/carregamento-por-etapas, Lorencia e seus manifestos são carregados no Connect. O minimapa é montado na primeira abertura. A VPS pública já anuncia cache de sete dias nos assets e respondeu 304 à revalidação do modelo base de 4,56 MB.

> Rodada de dados do servidor — A branch feat/skills-igcn importa 11 habilidades selecionadas do catálogo IGCN. A primeira entrega cobre seleção autoritativa, Heal, Drain Life e Chain Lightning, pergaminhos e feedback de mana no HUD.

> Atualização de 17/12/2026 — A seleção World94, as correções de Lorencia e o HUD com sprites S22 estão publicados em 7a1d6d1. E/R aparecem sem item atribuído. AG e SD aguardam dados e mecânicas no servidor.

> Atualização de 17/12/2026 — HUD de Lorencia integrado na branch feat/world94 com sprites de vida, mana e atalhos, além de EXP e cinco slots de habilidades. Validado na VPS de teste. Publicação pendente. As barras de AG e SD aguardam suporte do servidor.

> Atualização de 17/12/2026 — Validados na VPS de teste o novo ângulo de Lorencia, a correção dos rótulos duplicados, a transparência do canteiro e das luzes do bar, o ajuste para janelas estreitas e as referências de modelos de NPC. A câmera passou a iniciar em 45 graus de azimute e 48,5 graus de inclinação para baixo.

> Atualização de 17/12/2026 — World94 integrado em uma prévia na VPS. A seleção mostra um herói por vez e lista oito slots. Troca, cancelamento e criação do oitavo verificados com conta temporária.

> Atualização de 17/12/2026 — HTTPS ativo no domínio mumercedes.duckdns.org, com certificado Let's Encrypt, redirecionamento de HTTP e renovação pelo Certbot.

> Atualização de 17/12/2026 — O limite de oito personagens foi publicado em 6363b7d. O teste na VPS aceitou oito criações, rejeitou a nona sob concorrência e reutilizou uma vaga após exclusão. O endereço público serve os arquivos do pacote.

> Atualização de 17/12/2026 — Etapa 1 publicada em ad2202b. Conferidos os 81 arquivos do pacote na VPS e os cinco arquivos de interface por HTTP. Navegador integrado bloqueou o IP público. Teste visual local. World94 renderizado isoladamente, ainda sem troca da tela de seleção.

> 17/12/2026 — Verificados localmente o enquadramento do navio, a popa, o rodapé e a volta por Cancel. A VPS recebeu parte da Etapa 1 antes da transferência.

> **Última atualização:** 2026-12-17  
> **Versão:** `0.2.0-dev`  
> **Compromisso de precisão:** este documento separa estritamente o que **já existe no código** do que está **em andamento** ou **apenas planejado**.

---

> Combate ofensivo e aquisição automática bloqueados dentro da zona segura. Helper sai até (173,127).

## ✅ Implementado e Funcionando (Local e VPS)

- **Pipeline de Conversão Season 22 (`tools/`)**:
  - Decodificação de `.bmd` (`0x0A`, `0x0C`, `0x0E` com todas as 8 cifras do ModulusCryptor, `0x0F` LEA-256), `ATT\x01`, `MAP\x01`, `.OZJ`, `.OZT`, `.OZB`.
  - Conversão completa de **Lorencia (`World1`)**: 10 tiles, 107 modelos 3D únicos, 2.833 objetos posicionados, heightmap e lightmap.
  - Conversão de `player.bmd` S22 (60 ossos, 417 ações), 105 peças de sets/corpos das 6 classes, 84 armas/escudos/asas, 10 monstros de Lorencia, 24 peças de NPCs, áudio S22 e 730 ícones.
  - Importação dos XMLs oficiais IGCN (`ItemList.xml`, `MonsterList.xml`, `MonsterSpawn.xml`, `SkillList.xml`, lojas `Hanzo`, `Lumen`, `Pasi` e `00_Lorencia.att`).
- **Servidor Multiplayer Autoritativo (`server/`)**:
  - FastAPI + WebSocket 10 Hz + SQLite (`PBKDF2-SHA256`), criação/listagem/exclusão de personagens.
  - Pathfinding A*, Safe Zone, combate (`CalcCharacter.lua`), curva clássica de EXP, skills, drops, NPCs, lojas, `/buff`, `/reset`, `/move`, chat com balões e MU Helper básico.
  - VPS OCI São Paulo (`http://143.95.5.203`) rodando 24/7 com `muweb` (`systemd`) + `nginx` + banco persistente em `/opt/mu-mercedes-data/mu_web.db`.
- **Motor 3D & Gameplay (`client/`)**:
  - Terreno Lorencia com shader multi-tile, água animada e `InstancedMesh`.
  - Troca dinâmica de equipamentos 3D, empunhadura de espadas corrigida (`E -Y90`).
  - **Fade-out automático de telhados** ao entrar no Bar da Lumen e casa de Lorencia Oeste (`TerrainBuilder.js`).
  - Proteção `AudioManager.stopAll()` ao fechar aba (`pagehide`/`beforeunload`).

---

## 🟡 Implementado Localmente (Pendente Deploy Completo na VPS)

- **Oito personagens por conta**. A API informa o limite, e a seleção atual mostra oito posições e um herói por vez. Validado com banco temporário e criações simultâneas.

- **Etapa 1 — Cena 3D do Navio (`World95`) & Nova Tela de Servidor/Login (`65405af`)**:
  - `World95` (44 objetos, 16 modelos, `Camera_Angle_Position.bmd`) e `World94` (234 objetos, 32 modelos, `Camera_Angle_Position.bmd`) já foram convertidos para `client/assets/maps/{login,charselect}/` e `client/assets/{models,textures}/object{94,95}/`.
  - Tela de **Seleção de Servidor** e **Login** com marca **Mu Mercedes**, botões vermelhos lado a lado, painel **SERVER NEWS** e caixa de login limpa validada localmente no navegador (0 erros de console, 0 falhas HTTP).
  - **Atenção**: o comando `scp` para enviar a Etapa 1 para a VPS foi interrompido pelo proprietário para priorizar o handoff no GitHub; portanto, a **VPS ainda está na versão anterior (`3090433`)** até rodar o próximo deploy!
  - Também foram aplicados 3 ajustes finais após o print da Etapa 1 (altura da câmera do navio para `cy ≈ 1594`, ocultação da caixa auxiliar `BosBB.OZJ` e correção de sobreposição do `Ver S22` sobre `Credit`) que ainda precisam de 1 verificação visual rápida antes do deploy.

---

## 🔲 Ainda Não Implementado (Planejado)

- **Etapa 2**: Tela de **Seleção de Personagem** usando o cenário 3D real da **Floresta Roxa (`World94`)** (já convertido em disco!), com 1 herói no pedestal central e lista vertical de slots à direita.
- **Etapa 3**: Tela de **Criação de Personagem** com câmera de retrato (busto), lista vertical vermelha de classes e painel de status iniciais (`STR/AGI/STA/ENG`).
- **Etapa 4**: HUD in-game no estilo **Season 22** usando sprites reais de `Data/Interface` (globos com caveira/dragão, slots `Q W E R` / `1–5`, barras AG/SD).
- **Etapa 5 (Ajustes Finos)**:
  - Visual de upgrade `+0` a `+15` + Excellent rainbow + Botas `+5` para correr + aura de full set.
  - Mapeamento fino das animações do `player.bmd` S22 (adiado a pedido do proprietário).
  - Correção do `404` de `manlower01.bmd`, filtragem de labels de NPCs distantes e blending de bandeiras/tochas em Lorencia.
- **Fase 2 & 3**: Progresso offline Idle real, MU Helper configurável, Chaos Machine, Party/Baú/Trade/Guild, Multi-Mapas 3D (`Devias`, `Noria`, `Dungeon`, etc.), Eventos, HTTPS e Mobile.
