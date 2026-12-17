# Bugs Conhecidos & Soluções — Mu Mercedes

## 1. Bugs Ativos (Ainda em Aberto)

### 1.1 `GET /assets/models/npc/manlower01.bmd` → HTTP 404
- **Onde ocorre**: carregamento inicial dos NPCs de Lorencia (`EntityManager.js`).
- **Causa provável**: no cliente Season 22, a peça inferior masculina de NPC usa outro nome de arquivo em `Data/NPC/` (ex.: `manpant01.bmd` ou similar).
- **Solução proposta**: listar os arquivos `Data/NPC/*man*` / `*pant*` na pasta externa `IGCN`, ajustar o nome em `tools/build_assets.py` e `client/js/engine/EntityManager.js`.

### 1.2 Labels 2D de NPCs distantes sobrepostos no topo esquerdo da tela
- **Onde ocorre**: in-game em Lorencia (ex.: `Hanzo the Blacksmith` e `Shadow Phantom Soldier` aparecem amontoados atrás da barra superior quando o jogador está dentro do Bar da Lumen).
- **Causa**: `EntityManager.js` projeta labels de todos os NPCs do mapa sem limite de distância nem recorte seguro nas margens do frustum.
- **Solução proposta**: ocultar labels quando a distância 3D até o jogador for maior que ~`1600` unidades (~16 tiles) ou quando `ndc.x`/`ndc.y` ficar fora de `[-0.95, 0.95]`.

### 1.3 Bandeiras/Flâmulas e plantas de Lorencia com planos pretos/cinza
- **Onde ocorre**: flâmula na parede direita do Bar da Lumen e alguns canteiros na praça de Lorencia.
- **Causa**: texturas que deveriam usar `AdditiveBlending` ou `alphaTest` com recorte de fundo preto estão usando `MeshLambertMaterial` opaco padrão.
- **Solução proposta**: melhorar a detecção de texturas transparentes/aditivas em `tools/build_assets.py` e `BMDLoader.js` (similar ao que já fizemos para `*_r` em `build_scenes.py`).

### 1.4 Câmera da Criação de Personagem não reseta ao clicar em Cancel
- **Onde ocorre**: tela atual de Seleção de Personagem (`CharSelectStage.js`).
- **Status**: será eliminado automaticamente na **Etapa 2/3** ao reconstruir `CharSelectStage.js` sobre `World94` com controle explícito de câmera entre modo Seleção e modo Criação (retrato).

### 1.5 Animações de andar/correr/atacar do `player.bmd` Season 22
- **Onde ocorre**: in-game (`EntityManager.js`).
- **Situação**: temporariamente usando `#50/#51` (walk/run), `#79` (asas), `#113/#117` (melee), `#155/#163` (caster). O proprietário pediu explicitamente para deixar o mapeamento fino das animações para depois das telas e correções visuais principais.

### 1.6 Attachments de escudo, cajado, arco e asas
- **Situação**: espadas foram validadas e corrigidas (`E -Y90`), mas escudos (mão esquerda), cajados, arcos/bestas e asas ainda precisam de ajuste fino por categoria em `EntityManager.js`.

### 1.7 Erro do navegador embutido Antigravity ao fechar a aba
- **Sintoma**: `Uncaught Exception: TypeError: Cannot read properties of undefined (reading 'isDestroyed') at WcvBrowserRegistry.isTabEffectivelyAudible`.
- **Causa**: bug interno do Electron/WebView do aplicativo Antigravity quando uma aba tocando áudio é fechada. Não ocorre em Chrome, Edge ou Firefox normais.
- **Mitigação aplicada**: `AudioManager.stopAll()` em `pagehide` e `beforeunload` (`3090433`). Falta confirmar se a mitigação eliminou 100% o popup no Antigravity.

---

## 2. Problemas Já Resolvidos (Referência Histórica)

- **Texturas `.OZJ` escuras/corrompidas**: resolvido cortando exatamente os 24 bytes iniciais (`raw[24:]`).
- **404 de peças de armadura (`Pants/Gloves/Boots`)**: cliente MU usa singular (`PantClass02.bmd`, `GloveClass02.bmd`, `BootClass02.bmd`).
- **`SkinnedMesh` invisível**: resolvido passando `boneInverses` identidade ao `THREE.Skeleton`.
- **Terreno S22 não-andável**: `EncTerrain1.att` S22 usa `ATT\x01` + ModulusCryptor; resolvido usando `00_Lorencia.att` do servidor IGCN.
- **Telhado bloqueando visão dentro do Bar da Lumen**: resolvido com fade-out automático por cluster de construção em `TerrainBuilder.js` (`bce7cd3`).
- **Conflito de portas na VPS**: `caddy` antigo segurava portas 80/443; desabilitado em favor de `nginx` (80) → `muweb` (`127.0.0.1:8090`).
