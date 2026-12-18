# Changelog — Mu Mercedes

> 18/12 · Catálogo jogável das skills regulares S22. `tools/skill_catalog.py` gera 179 habilidades. O servidor aprende, gasta recurso e resolve ataque, área, buff, cura e teleporte. Publicado na VPS com o banco preservado. Árvores master e de 4ª classe continuam fora do combate.

> 18/12 · Câmera ajustável e rótulos, caminho do Helper, interpolação, dicas de EXP e buff, ajuste de tooltip e reconexão WSS limitada. Inventário do ClientDLL em docs/CLIENTDLL.md.

> 18/12 · Importação completa de Effect S22 com 1.552 arquivos de origem, dependências externas e pesquisa de modelos, configurações e texturas pelo F1.

> 18/12 · Importação recursiva de Skill, ícones S22, prévia F1, flechas do Triple Shot e animação do lançador da Chain Lightning.

> 18/12 · Player completo da S22, prévias de evolução e 154 vínculos adicionais de equipamento. Testes em tests/test_player_library.py.

> 18/12 · Guia F1, dicas de skills e itens do Local S22. Gerar com python tools/local_bmd.py. A base local tools/local-s22.db é apenas para inspeção e não vai à VPS.

## [Unreleased]

- Expansão em andamento: classes S22 além das seis primeiras usam corpos S22 provisórios rotulados; stats iniciais copiam um arquétipo só temporariamente.
- Limite configurável de nível, padrão 2000; reset desativado por padrão até nova decisão.
- Proteções adicionais em API/WebSocket, origem permitida, validação de entrada e persistência de ações críticas.
- Interfaces em andamento para skills aprendidas/atalhos, hover com dados do item, grade de loja e armazenamento persistente no personagem.
- Cadeias de quest de classe e árvores master de 3ª/4ª classes importadas dos XMLs S22. Execução das evoluções e investimento de pontos nas árvores ainda não estão ativos.
- Tela de skill aprendida permite atribuir cinco atalhos arrastando para slots; a API recebe e persiste os slots no servidor.
- Descrições hover de itens e catálogo de loja em grade usam dimensões e atributos do ItemList XML.
- Baú por personagem nos Safety Guardians de Lorencia. Preços de venda e restrições validados no servidor.

## [deploy/paineis-safezone-ad8e17c] — 2026-12-17

- Inventário com dois anéis, escolha de substituição, pingente e auxiliar.

- Ficha e inventário com moldura GFx S22, atributos do servidor e grade de oito colunas.
- Combate bloqueado na zona segura e saída do Helper ajustada ao portão leste.

## [deploy/lorencia-9a0025f] — 2026-12-17

- Arma nas costas em zona segura e na mão ao sair, usando o atributo de terreno de Lorencia.

- Lojas com alcance validado, ofertas dos XMLs e preço de revenda da pilha.
- Pad Helm mantém o rosto do mago. Skull Staff na pose de descanso 13 com duas mãos e escudo nas costas sem asas. TwoHand continua 0 no XML.

- Empunhadura da Short Sword ajustada nos dois cenários. Ataques do jogador e dos monstros sincronizados com os eventos do servidor. Caminhada dos monstros usa a ação 2 e ataque usa a 3.

- Câmera de Lorencia mais afastada, chamas com textura S22 nas pontes, HUD mais baixo, mensagens recentes sem reabrir o campo de chat e medidores AG/SD confirmados pelo servidor.

## [deploy/chat-skills-loading-408272b] — 2026-12-17

- O chat inicia recolhido. Enter abre o campo, Enter envia e recolhe, e Esc fecha. O painel também se recolhe após cinco segundos fora do foco.

- Separados os carregamentos de login, seleção e Lorencia. O minimapa inicia fechado e é desenhado sob demanda. O enquadramento no bar e a altura do chat foram ajustados.

- Seleção de skills confirmada pelo servidor. Corrigidos Drain Life e Chain Lightning e habilitado o aprendizado por pergaminhos dessas duas skills. Heal respeita mana e recarga, e o HUD indica falta de mana.

## [deploy/world94-hud-7a1d6d1] — 2026-12-17

- Publicadas seleção World94 com oito slots, correções de Lorencia e primeira versão do HUD com sprites S22.

- Integrados sprites do HUD Season 22 aos medidores de HP/MP, itens rápidos e cinco posições de habilidade. Ajustada a barra para janelas estreitas.

- Ajustados o enquadramento inicial de Lorencia, os rótulos de NPCs, os materiais de luz e vegetação e a interface em janelas estreitas. O modelo oficial Smith01 substitui a composição incompleta de Hanzo.

- Integrado World94 à seleção, com lista de oito slots, um herói em exibição e aproximação da câmera durante a criação.

- Habilitado HTTPS com Let's Encrypt no domínio DuckDNS. A instalação da VPS passou a preservar os demais sites do Nginx.

- Limite de oito personagens por conta, informado pela API. Seleção provisória de oito posições, com um herói por vez.

- Adicionado CharacterWorld.js para carregar World94 e sua câmera. Prévia isolada com 72 recursos disponíveis e FOV de 35 graus.

## [deploy/navio-ad2202b] — 2026-12-17

- Concluída a publicação da Etapa 1 com atualização do cache dos módulos de login.

Todas as alterações notáveis do projeto são documentadas neste arquivo.

## [0.2.0] — 2026-12-17 (Em desenvolvimento / Handoff)

### Adicionado
- **Etapa 1 — Tela de Login & Seleção de Servidor estilo MU S22 (`65405af`)**:
  - Conversor `tools/build_scenes.py` para exportar os cenários 3D reais **World95** (Navio no Mar — Login) e **World94** (Floresta Roxa com Cachoeiras — Seleção de Personagem), incluindo descriptografia do `Camera_Angle_Position.bmd` (`MAP\x01`).
  - Suporte a texturas aditivas (`*_r` → `THREE.AdditiveBlending`) e ocultação automática de caixas auxiliares invisíveis (`BosBB.OZJ`) em `BMDLoader.js`.
  - Suporte a múltiplos cenários (`objectTextureDir` + `rootGroup`) em `TerrainBuilder.js`.
  - Novo visual de **Seleção de Servidor** e **Login** com marca **Mu Mercedes**, botões vermelhos lado a lado (3 canais: Normal PvP, Idle Non-PvP e VIP), painel **SERVER NEWS** e caixa de login limpa.
- **Fade-out automático de telhados (`bce7cd3`)**: telhados das construções entráveis de Lorencia (`housewall05.bmd` / `housewall06.bmd` — Bar da Lumen e Casa de Lorencia Oeste) ficam transparentes suavemente ao entrar no interior.
- **Proteção de áudio ao fechar aba (`3090433`)**: `AudioManager.stopAll()` nos eventos `pagehide`/`beforeunload` para mitigar crash do navegador embutido.
- **Documentação completa de Handoff**: `AGENTS.md`, `CHANGELOG.md`, `.env.example` e suite `docs/` (`ARCHITECTURE`, `GAME_DESIGN`, `PROJECT_STATUS`, `ROADMAP`, `KNOWN_ISSUES`, `DECISIONS`, `HANDOFF`).

### Corrigido
- Sobreposição do texto de versão (`Ver S22`) sobre o botão `Credit` no rodapé da tela de login.
- Filtragem de registros `NaN` no cabeçalho de `EncTerrain94.obj` e `EncTerrain95.obj` em `build_scenes.py`.

---

## [0.1.5] — 2026-12-16

### Adicionado
- **Tela de Seleção de Personagens 3D (`62839f1`)**: palco isolado (`CharSelectStage.js`) com até 5 heróis equipados, fogueira 3D, holofote, seleção por clique/duplo-clique, preview 3D de criação de classe e exclusão de personagem (`/api/characters/delete`).
- **Fluxo de 4 etapas com sprites S22 (`a0c0048`)**: Loading Screen S22, Seleção de Servidor, Caixa de Login e Seleção de Personagem usando sprites reais convertidos de `Data/Interface` e `Data/Logo`.

### Corrigido
- **Empunhadura de armas (`5906440`, `15029cd`)**: corrigida dupla conversão Y-up em `bakeStaticBMD(..., { yUp: false })` e aplicada rotação `E (-Y90)` (`[0, -Math.PI/2, 0]`) aprovada pelo proprietário.
- **Animações iniciais S22 (`5a92f69` → `2d853ee`)**: removidos índices de montaria; uso temporário de `#50/#51` (walk/run), `#79` (asas), `#113/#117` (melee) e `#155/#163` (caster).

---

## [0.1.0] — 2026-12-16

### Adicionado
- **MVP Completo Mu Mercedes Web 3D (`64f919e`, `ec0e791`)**:
  - Pipeline Python completo (`tools/mu_crypto.py`, `tools/mu_sboxes.py`, `tools/build_assets.py`) para decodificar `.bmd` (`0x0A`, `0x0C`, `0x0E` ModulusCryptor com 8 cifras, `0x0F` LEA-256), `ATT\x01`/`MAP\x01`, `.OZJ`, `.OZT`, `.OZB` e XMLs oficiais do **IGCN Season 22.1.1.0**.
  - Motor 3D Three.js (`BMDLoader.js`, `TerrainBuilder.js`, `EntityManager.js`, `AudioManager.js`) renderizando Lorencia (`World1`) com 2.833 objetos instanciados, lightmap, água animada e 6 classes jogáveis.
  - Servidor autoritativo multiplayer (`FastAPI` + `WebSocket 10Hz` + `SQLite`) com pathfinding A* em `world1_att.bin`, fórmulas `CalcCharacter.lua`, curva clássica `(L+9)*L²*10`, combate, skills, drops, NPCs, lojas, `/buff`, `/reset`, `/move` e **MU Helper (Auto-Hunt)**.
  - Scripts de deploy e provisionamento para VPS Linux (`deploy/install_vps.sh`, `deploy/deploy_from_windows.ps1`, `Dockerfile`, `docker-compose.yml`).
