# 🗺️ Roadmap & Progresso — MuMercedao 3D

> 18/12 · Skills regulares publicadas. Próximo corte: efeito visual por skill, fórmulas das árvores master e 4ª classe, e atributos das passivas. Conferir Poison, Hellfire, Soul Barrier e Teleport no domínio público.

> 18/12 · Inventário dos 103 CPP e 96 cabeçalhos em CLIENTDLL.md. Pendentes pose de ataque por classe, materiais e luz, bônus e efeitos do mapa.

> 18/12 · Effect importado integralmente. Levantar referências por mapa, conferir emissores e reproduzir no jogo com as configurações EIN.

> Verificar os efeitos de Skill e Effect em combate. Associar somente recursos comprovados. Fire01 é meteoro e Ball01 é uma bola de futebol.

> Vincular os corpos de evolução já importados às futuras mudanças de classe validadas no servidor. Validar skills e armas específicas por classe.

> Conferir os modelos de pets e joias ausentes e usar os caminhos normalizados dos sete capacetes na próxima conversão.

> Reconciliar as 17 opções e as diferenças de skills com XML. Mapear campos numéricos restantes das receitas, NPCs e eventos antes de ativar mecânicas.

> Publicação ad8e17c concluída. Próxima validação em jogo inclui efeitos dos acessórios.

> Verificar os efeitos e resistências dos acessórios nos dados IGCN e a apresentação dos auxiliares no mundo.

> MU Helper para etapa futura conforme print do proprietário. Prever caça, coleta e outras configurações, alcance de 1 a 8, posição de origem, poções, grupo, skills de ataque e buffs, salvar e restaurar. Quests adiadas.

> Versão 9a0025f publicada. Próxima rodada de validação em jogo inclui combinações com asas e outras armas.

> Validar encaixes de armas nas costas com asas, arcos e armas longas.

> Concluídos o acesso às três lojas e o teste das 107 ofertas. Restam confirmar preços, opções, efeitos dos novos pergaminhos, ícones ausentes e outras combinações de elmo e cajado.

> Validado o ataque básico do Dark Knight com Dragon contra Bull Fighter na VPS. Próximos testes incluem ataques por classe, habilidades com outras armas e morte. Manter os cálculos no servidor.

> Validada a fronteira da saída leste, com ataque e resposta do monstro fora da proteção.

## Lorencia jogável de ponta a ponta

- Fechar a leva de UI/persistência em branch separada; validar API, WebSocket, itens e skills em VPS de teste sem publicar em produção.
- Implementar a cadeia de evoluções e alocação Master/4th Skill Trees usando os catálogos S22 já importados; validar os níveis 400/800/1200 configurados para quests diante da decisão atual de nível 2000 sem resets.
- Teto atual de personagem: nível 2000, sem reset habilitado. Revisar a curva de EXP e pontos ao chegar perto do teto.
- Prototipar as classes adicionais só com os seis rigs S22 disponíveis. Aguardar o proprietário identificar os corpos; preencher fórmula/stats e habilidades por classe com dados autoritativos antes de declará-las finalizadas.
- Estudar compartilhamento do baú por conta e migração segura.

- Conferir posições de NPCs e portões com os XMLs e validar acesso, alcance de interação e colisão em caminhos reais.
- Completar os catálogos de lojas aprovados e testar conversar, comprar, vender e receber feedback com inventário cheio ou pouco Zen.
- Verificar cada classe disponível no ciclo de combate, gasto e recuperação de HP/MP/AG, aprendizado de skills, drops e progressão.
- Validar viagem dentro do mapa, Safe Zone, morte e volta à cidade. Revisar quais mecânicas de PvP fazem parte de Lorencia antes de integrar a absorção do SD.
- Fazer uma partida de ponta a ponta em instância de teste e verificar novamente o deploy público com banco preservado.


> Publicação 408272b — Chat recolhido, recursos 3D carregados por etapa e primeira rodada de skills publicados. A revisão visual do próximo servidor de referência e a comparação dos NPCs e lojas são as próximas tarefas.

> Carregamento por etapas — Carregamento separado por tela validado na VPS de teste. Para a expansão, medir downloads por mapa e considerar URLs versionadas por conteúdo para assets que mudam de versão.

> Rodada de dados do servidor — Priorizar dados de Lorencia. Cruzar posições de NPCs, catálogos e abas das lojas com o XML. A primeira rodada de skills está em feat/skills-igcn.

> Atualização de 17/12/2026 — Seleção World94 com oito slots, correções de Lorencia e primeira versão do HUD em produção. Próximos ajustes do HUD incluem atribuição de E/R e implementação de AG/SD.

> Atualização de 17/12/2026 — Primeira versão do HUD com sprites S22 validada na VPS de teste. Próximos itens do HUD incluem atribuição de E/R e barras de AG/SD quando os respectivos dados e mecânicas existirem no backend.

> Atualização de 17/12/2026 — Os ajustes de câmera, rótulos, transparência e interface em Lorencia passaram pelo teste na VPS. O HUD é a próxima etapa.

> Atualização de 17/12/2026 — World94 integrado e testado na VPS de teste. Falta a conferência visual do pedestal e da interface antes da publicação. A criação já tem aproximação de câmera e retorno à seleção.

> Atualização de 17/12/2026 — Domínio DuckDNS com HTTPS e rota WebSocket segura configurados. Backups automáticos do SQLite e suporte mobile continuam no planejamento.

> Atualização de 17/12/2026 — Etapa 1 publicada. Etapa 2 iniciada em feat/world94. Próximos passos — validar o alinhamento do herói, integrar a cena e a lista de oito slots e testar a volta da criação.

> 17/12/2026 — Para a seleção, usar World94 com um herói central. As referências antigas a World74 e World75 estão obsoletas. Login em World95 validado localmente.

Registro vivo de tudo que **já foi concluído** e tudo que está **agendado para as próximas fases**.

---

## ✅ Já Concluído

### 1. Pipeline de Decodificação & Conversão 100% Season 22 (IGCN)
- [x] Decodificador completo em Python ([tools/mu_crypto.py](tools/mu_crypto.py)):
  - Suporte a todas as versões de `.bmd`: `0x0A` (aberto), `0x0C` (XOR/MapFileDecrypt), `0x0E` (ModulusCryptor com todas as 8 cifras: TEA, ThreeWay, CAST5, RC5, RC6, MARS, IDEA e GOST) e `0x0F` (LEA-256 usado na Season 22).
  - Decodificação de terrenos (`EncTerrain*.att`, `.map`, `.obj`), heightmaps (`TerrainHeight.OZB`), lightmaps (`TerrainLight.OZB`) e texturas `.OZJ` (cabeçalho de 24 bytes) e `.OZT` (TGA com transparência alpha).
- [x] Migração 100% para **Cliente Full Season 22 + Client Patch** + **XMLs Oficiais do IGCN 22.1.1.0**:
  - **Lorencia (`World1`)**: 10 tiles, 107 modelos 3D únicos e 2.833 objetos posicionados (casas, bar, ponte, árvores, cercas, fontes, portões).
  - **Personagens e Equipamentos**: `player.bmd` S22 (60 ossos, 417 ações), 105 peças de sets/corpos das 6 classes e 84 armas/escudos/asas.
  - **Monstros e NPCs**: 10 modelos de monstros de Lorencia e 24 peças de NPCs compostos.
  - **Áudio e Ícones**: 10 arquivos de música/SFX S22 e 730 ícones de itens.
  - **Banco XML IGCN**: `ItemList.xml` (653 itens com atributos/requisitos/classes e `ModelFile` reais), `MonsterList.xml`, `MonsterSpawn.xml`, `SkillList.xml` e lojas XML oficiais (`Hanzo`, `Lumen`, `Pasi`).

### 2. Motor 3D Web (Three.js) & Interface Clássica
- [x] Shader multi-tile de Lorencia com mistura bilinear (`Layer1` + `Layer2` + `Alpha`), água animada e `TerrainLight.OZB`.
- [x] Renderização `InstancedMesh` para os 2.833 objetos 3D de Lorencia rodando a 60 FPS.
- [x] `BMDLoader.js` com `SkinnedMesh`, matrizes de bind identidade, troca dinâmica de equipamentos/armas/asas 3D com brilho (`+5` a `+13`), travamento de *root motion* (personagem cravado na sombra) e suavização de loop (*wrap-around keyframe*).
- [x] Índices exatos de animação do `player.bmd` Season 22 (`Walk` na Safe Zone, `Run` no campo, `Idle` e `Attack` com cadência clássica).
- [x] HUD completo estilo MU Online: tela de login/criação de personagem com Lorencia 3D ao fundo, globos líquidos de HP/MP, barra de EXP, barra de skills (`1–5`), Status (`C`), Inventário & Equipamentos (`I`), Lojas NPC, Minimapa clicável (`Tab`), Chat com balões de fala e áudio original.

### 3. Servidor Multiplayer Autoritativo & Infraestrutura VPS
- [x] Servidor **FastAPI + WebSocket (10 Hz) + SQLite** com login seguro (`PBKDF2-SHA256`), múltiplas contas/personagens e autosave periódico.
- [x] Fórmulas oficiais portadas do **`CalcCharacter.lua`** (dano físico/mágico e defesa por classe), curva clássica de EXP `(L+9)*L²*10`, requisitos reais de atributos/classe nos itens e tabela de drops por `DropLevel`.
- [x] Combate em tempo real, skills de área (`Twisting Slash`, `Evil Spirit`, `Triple Shot`, `Fire Burst`, `Chain Lightning`, `Heal`), drops de Zen/Itens/Joias (`Bless`/`Soul`/`Life`), NPCs de loja, Buff do `Shadow Phantom Soldier`, `/reset`, `/move` e **MU Helper (Auto-Hunt)**.
- [x] **VPS OCI São Paulo (`143.95.5.203`)** configurada e online 24/7 com pacote **100% Season 22**, `systemd` (`muweb`), Nginx na porta `80` (proxy WebSocket + gzip + cache de assets), firewall `ufw` (SSH `22022`) e banco SQLite persistente em `/opt/mu-mercedes-data/mu_web.db`.
- [x] **Fluxo Clássico de 4 Etapas S22**: Loading S22 → Seleção de Servidor → Login com moldura de dragão → **Tela de Seleção de Personagens 3D** (santuário com fogueira, holofote, até 5 heróis equipados e criação com preview 3D).
- [x] **Correção de Empunhadura de Armas** (`bakeStaticBMD` sem dupla conversão Y-up + rotação `E -Y90`).
- [x] **Fade-out Automático de Telhados** (`housewall05.bmd` e `housewall06.bmd`) ao entrar no Bar da Lumen e construções entráveis de Lorencia.

---

## 🐛 Lista de Correções & Ajustes de Fidelidade (Prioridade Atual)

Itens identificados nos testes visuais no navegador e na comparação com o cliente oficial + referência `xulek/muonline-bmd-viewer`, já com o **plano técnico de como implementar**:

1. **Visual Oficial de Upgrade (`+0` a `+15`), Excellent (Rainbow) & Botas `+5`**:
   - **`+0` a `+2`**: textura/cor original normal.
   - **`+3` e `+4`**: tonalidade **vermelho escuro / bronze** (`PartObjectColor`).
   - **`+5` e `+6`**: tonalidade **azul escuro** + **Botas `+5` ou superior liberam corrida (`Run`)**, enquanto botas `< +5` fazem o personagem apenas andar (`Walk`).
   - **`+7` e `+8`**: início do **glow/reflexo espelhado** suave na cor do item (`Chrome01.OZJ` / `Shiny`).
   - **`+9` e `+10`**: **glow significativamente mais forte** e brilhante (`+10` full set já ativa **esferas de luz orbitando** o personagem).
   - **`+11` e `+12`**: glow intenso + **flashes brancos periódicos** cortando o metal (`+11` full set ativa **linhas/anéis de energia** ao redor do personagem).
   - **`+13` a `+15`**: brilho máximo tipo **chrome polido incandescente** com pulsos rápidos (`+13/+15` full set ativa a **aura completa** envolvendo o corpo).
   - **Itens Excellent (Rainbow + Glow)**: camada **rainbow/iridescente** (`RENDER_CHROME` / reflexão arco-íris animada) **somada** ao glow do nível (`+7` a `+15` continua brilhando por cima do efeito rainbow!), além do efeito **Ancient**.
   - **💡 Como implementar**:
     - Exportar em `tools/build_assets.py` as texturas oficiais de `Data/Effect/` (`Chrome01.OZJ`, `Chrome02.OZJ`, `Shiny01.OZJ`, `shiny05.OZJ`, `Rainbow00.OZJ`, `Spark01.OZJ`) para `client/assets/textures/effect/`.
     - Criar um `ShaderMaterial` / `onBeforeCompile` reutilizável em `EntityManager.js` (para `SkinnedMesh` de armaduras e `Mesh` de armas/escudos) usando *spherical environment mapping* (normal em *view-space* → UV) com uniforms `uItemLevel`, `uIsExcellent`, `uIsAncient` e `uTime`:
       - Multiplicador de cor para `+3/+4` (vermelho escuro) e `+5/+6` (azul escuro).
       - Pass aditivo com `Chrome01`/`Shiny05` para `+7..+15` (aumentando intensidade + pulso branco periódico em `+11+`).
       - Pass aditivo separado com `Rainbow00.OZJ` + ciclo RGB `sin(uTime)` quando `uIsExcellent === 1`, preservando o glow do `uItemLevel`.
     - **Botas `+5`**: em `server/world.py` (velocidade de movimento) e `EntityManager.js` (escolha entre `Walk` e `Run`), checar `equipped.boots?.level >= 5` fora da Safe Zone.
     - **Aura Full Set (`+10/+11/+13`)**: verificar `min(helm, armor, pants, gloves, boots).level` e anexar um `THREE.Group` leve com sprites `Spark01.OZJ` orbitando (para `+10`), anéis aditivos girando (`+11`) e halo energético (`+13/+15`).

2. **Animações do `player.bmd` Season 22** *(adiado a pedido, voltar depois dos ajustes visuais)*:
   - Mapear corretamente cada ação do `player.bmd` S22: `Idle`, `Walk` (Safe Zone / sem bota `+5`), `Run` (com bota `+5`), `Fly` (com Asa), `Attack` por tipo de arma (espada 1 mão, 2 mãos, cajado, arco/besta, cetro) e evitar ação de montaria/arco errada.
   - **💡 Como implementar**:
     - Usar o próprio `player.bmd` S22 (417 ações) comparando a tabela `PlayerAction` da Season 22 (`PLAYER_STOP_MALE`, `PLAYER_WALK_MALE`, `PLAYER_RUN`, `PLAYER_FLY`, `PLAYER_ATTACK_SWORD_RIGHT1`, `PLAYER_ATTACK_BOW`, `PLAYER_SKILL_HAND1`, etc.) e validar rapidamente em uma página de grade/preview local antes de travar o mapa `ACTION_MAP` em `EntityManager.js`.

3. **Fidelidade Visual das Telas de Login e Seleção de Personagens**:
   - Ajustar layout, câmera, cenário 3D, posição dos botões e elementos de UI conforme os prints reais do cliente MU Online.
   - **💡 Como implementar**:
     - Em `CharSelectStage.js` e `css/style.css`, alinhar os 5 pedestais/posições dos heróis, ângulo/FOV da câmera, iluminação/fogueira, cenário 3D de fundo (ex.: cena real de `World74`/`World94` ou Lorencia/barco/castelo conforme os prints S22) e posicionar os sprites oficiais (`login_back.png`, `b_connect.png`, `b_create.png`, `b_delete.png`, `cha_id.png`) com proporção idêntica ao cliente.

4. **Blending/Transparência de Objetos & Efeitos de Lorencia**:
   - Corrigir modo de blending (`AdditiveBlending` vs `AlphaTest`) em objetos de fogo/tochas/candelabros/bandeiras (ex.: o banner na parede do Bar da Lumen aparece com abas escuras sólidas em vez de recorte limpo).
   - **💡 Como implementar**:
     - Em `BMDLoader.js` (`bakeStaticBMD`), detectar texturas com transparência real (`.png` vindas de `.OZT`) ativando `alphaTest: 0.35, transparent: false, side: THREE.DoubleSide`, e detectar texturas de efeito/luz (`fire`, `light`, `flame`, `glow`, `flare`, `candle`, `effect`) ativando `blending: THREE.AdditiveBlending, depthWrite: false, transparent: true`.

5. **NPCs de Lorencia (`manlower01.bmd` 404) & Nomes na Tela**:
   - Corrigir o `404` de `manlower01.bmd` no carregamento de NPCs e evitar que placas de nomes distantes se amontoem no canto superior esquerdo (ex.: `Hanzo` e `Shadow Phantom Soldier`).
   - **💡 Como implementar**:
     - Verificar o nome exato da calça masculina dos NPCs na pasta `Data/NPC/` do cliente S22 em `tools/build_assets.py` (provavelmente `manpant01.bmd` ou `pantmale01.bmd`) e corrigir o mapeamento em `EntityManager.js`.
     - Em `EntityManager.js` (`updateLabels`), ocultar rótulos cuja distância 3D até o jogador exceda ~`1600` unidades (~16 tiles) ou que projetem fora do frustum (`ndc.x/y` fora de `[-0.96, 0.96]` ou `z > 1`), eliminando sobreposição nas bordas da tela.

6. **Câmera & Perspectiva Clássica**:
   - Ajustar ângulo/zoom padrão da câmera para bater com a perspectiva isométrica clássica do MU (permitindo ainda zoom/rotação suave no scroll e botão direito).
   - **💡 Como implementar**:
     - Calibrar `FOV` (~`35°`), `dist` e `height` em `main.js` (`updateCamera`) usando os valores do `CameraFOV = 35.0` e `CameraAngle` do cliente original.

7. **Ajuste fino de Attachments por Tipo de Item**:
   - Conferir posição/rotação individual de escudos (mão esquerda), cajados, arcos/bestas e asas nos ossos do esqueleto S22 (além das espadas que já ficaram corretas com `-Y90`).
   - **💡 Como implementar**:
     - Manter uma tabela `ATTACH_OFFSETS` em `EntityManager.js` indexada por categoria de item (`sword`, `axe`, `mace`, `spear`, `bow`, `crossbow`, `staff`, `shield`, `wing`) com `{ boneIdx, rot, pos, scale }` para ajuste cirúrgico sem quebrar as espadas (`[0, -Math.PI/2, 0]`).

8. **Telas no estilo do MU de referência (marca Mu Mercedes)**: cenário 3D do navio (World74, com câmera do `CWScript74.cws`) na seleção de servidor e no login, mais painel de notícias; floresta roxa (World75) na seleção de personagem, com pedestal e lista de slots à direita; criação com câmera de retrato, lista vertical de classes e status iniciais; HUD com os sprites reais do S22.
   - **💡 Como implementar**: os cenários já foram convertidos por `tools/build_scenes.py` (`assets/maps/login` e `assets/maps/charselect`). Falta deixar o diretório de texturas configurável em `TerrainBuilder.js` (`objectTextureDir`) e carregar o cenário certo em cada tela.

9. **Erro do Antigravity ao fechar a aba** (`isTabEffectivelyAudible` / `isDestroyed`): bug do navegador embutido quando a aba é fechada tocando áudio. Proteção já colocada: `AudioManager.stopAll()` em `pagehide`/`beforeunload`. Confirmar se resolveu.

---

## 📋 Agendado — Próximas Fases

### Fase 2 — Sistemas Clássicos de MU & Evolução Idle
- [ ] **Progresso Offline / Idle Real**: calcular ganhos de EXP, Zen e drops enquanto o navegador estiver fechado (resumo ao reconectar, estilo MU Idle).
- [ ] **MU Helper Avançado**: tela de configuração (raio de caça, lista de skills em rotação, filtro de coleta por Zen / Joias / Excellent / Itens, auto-buff e retorno automático se morrer).
- [ ] **Opções Excellent, Luck, Skill & Ancient**: importando `ExcellentOptions.xml` e `Ancient/` do IGCN, com itens verdes/azuis brilhantes e bônus reais (`+10% Exc Dmg`, `Damage Decrease`, `Zen +40%`, `HP Recovery`).
- [ ] **Chaos Machine (Goblin de Noria)**: combinação de itens `+10` até `+15`, criação de Asas Level 1 e Level 2, Dinorant/Fruits usando taxas reais do `ChaosBox.ini`.
- [ ] **Social & Multiplayer**:
  - **Party (Grupo)** com barra de HP dos amigos na lateral e bônus de EXP compartilhada.
  - **Baú (Vault)** no Safety Guardian para guardar joias e sets entre personagens da mesma conta.
  - **Trade (Troca)** direta entre jogadores e **Lojinha Pessoal (OffStore)**.
  - **Guilds** com brasão, chat de guild e ranking no site.
- [ ] **Mais Classes da Season 22**: habilitar `Rage Fighter`, `Grow Lancer`, `Rune Wizard`, `Slayer`, `Gun Crusher` e evoluções de classe (Quest 2ª e 3ª classe).

### Fase 3 — Expansão de Mapas, Eventos & Produção
- [ ] **Multi-Mapas 3D reais (`World*` da Season 22)** com teleporte (`M` / `/move`):
  - `Devias` (`World3`), `Noria` (`World4`), `Dungeon` (`World2`), `Lost Tower` (`World5`), `Atlans` (`World8`), `Tarkan` (`World9`), `Icarus` (`World11`), `Arena/Stadium` (`World7`) e `Kanturu`.
- [ ] **Eventos & Invasões Programadas**:
  - Invasão de **Golden Dragons** a cada hora com anúncio global e drop de *Box of Kundun +1 a +5*.
  - **Blood Castle**, **Devil Square** e **Boss Kundun / Selupan** em grupo.
- [ ] **Infraestrutura & Polimento Final**:
  - Domínio próprio com **HTTPS/WSS automático** (Let's Encrypt / Certbot no Nginx).
  - Página de **Ranking Online** (Top Resets, Top Level, Top Guilds) e backup automático diário do SQLite na VPS.
  - Suporte otimizado para **Mobile / Celular** (controles touch + HUD responsivo para acompanhar o farm Idle no celular).
