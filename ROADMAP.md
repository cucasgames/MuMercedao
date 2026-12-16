# 🗺️ Roadmap & Progresso — MuMercedao 3D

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
- [x] **VPS OCI São Paulo (`143.95.5.203`)** configurada e online 24/7 com `systemd` (`muweb`), Nginx na porta `80` (proxy WebSocket + gzip + cache de assets), firewall `ufw` (SSH `22022`) e script de deploy 1-clique (`deploy_from_windows.ps1`).

---

## 📋 Agendado — Próximas Fases

### Fase 2 — Sistemas Clássicos de MU & Evolução Idle
- [ ] **Atualizar a VPS com o pacote 100% Season 22** (rodar `deploy_from_windows.ps1` após validação das animações S22).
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
