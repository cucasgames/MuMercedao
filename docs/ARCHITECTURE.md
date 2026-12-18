# Arquitetura — Mu Mercedes

> 18/12 · tools/build_assets.py compartilha _convert_visual_library entre Skill e Effect. Catálogo em assets/data/effect_library.json, configurações em assets/data/effect/*.json com webTexture em cada emissor, texturas em assets/textures/effect/ e modelos em assets/models/effect/.

## 1. Visão Geral

**Mu Mercedes** é um jogo **3D Web Multiplayer** com arquitetura cliente-servidor autoritativa:

- **Cliente Web (`client/`)**: HTML5 + CSS3 + JavaScript ES Modules puro (sem bundler/Node.js), usando **Three.js r170** empacotado localmente em `client/vendor/three.module.js`.
- **Servidor (`server/`)**: **Python 3.11 + FastAPI + Uvicorn**, servindo API REST (autenticação e gestão de personagens), **WebSocket a 10 Hz** para simulação do mundo em tempo real e arquivos estáticos do cliente.
- **Banco de Dados**: **SQLite** (`server/db.py`), armazenado localmente em `server/mu_web.db` e em produção em `/opt/mu-mercedes-data/mu_web.db`.
- **Pipeline de Assets (`tools/`)**: scripts Python offline que decodificam arquivos proprietários do cliente **IGCN Season 22** (`.bmd`, `.ozj`, `.ozt`, `.ozb`, `EncTerrain*`, XMLs do servidor) para formatos leves consumidos diretamente pelo navegador.

---

## 2. Estrutura de Pastas

```text
mu-web/
├── AGENTS.md                   # Regras permanentes para agentes de IA
├── CHANGELOG.md                # Histórico real de versões
├── README.md                   # Visão geral, setup e deploy
├── requirements.txt            # Dependências Python (fastapi, uvicorn, pillow)
├── .env.example                # Variáveis de ambiente suportadas
├── .gitignore                  # Proteção contra segredos, .db e cache
├── docs/                       # Documentação técnica e handoff
├── tools/
│   ├── mu_crypto.py            # Decodificador BMD (0x0A/0x0C/0x0E/0x0F), ModulusCryptor (8 cifras), LEA-256, MapFileDecrypt, BuxConvert
│   ├── mu_sboxes.py            # S-Boxes CAST5 e MARS
│   ├── build_assets.py         # Conversão de World1 (Lorencia), player, itens, monstros, NPCs, áudio e XMLs IGCN -> game_db.json
│   └── build_scenes.py         # Conversão de World95 (Login — Navio) e World94 (CharSelect — Floresta Roxa) + Camera_Angle_Position.bmd
├── server/
│   ├── config.py               # Configurações e variáveis MUWEB_*
│   ├── db.py                   # SQLite: contas (PBKDF2-SHA256), sessões, personagens, delete_character
│   ├── world.py                # Loop autoritativo 10Hz, A* pathfinding, combate, drops, NPCs, lojas, Reset e MU Helper
│   ├── main.py                 # FastAPI app, endpoints /api/*, WebSocket /ws e StaticFiles
│   └── data/
│       ├── world1_att.bin      # Matriz 256x256 de colisão e Safe Zone de Lorencia (de 00_Lorencia.att)
│       └── game_db.json        # Banco consolidado dos XMLs IGCN S22
├── client/
│   ├── index.html              # 4 estágios (Loading -> Server Select -> Login -> Char Select) + HUD in-game
│   ├── css/style.css           # Estilos completos das 4 telas e HUD
│   ├── vendor/three.module.js  # Three.js r170 local
│   ├── assets/                 # Assets já convertidos para web
│   │   ├── data/game_db.json
│   │   ├── maps/{world1,login,charselect}/
│   │   ├── models/{object1,object94,object95,player,item,monster,npc}/
│   │   ├── textures/{object1,object94,object95,player,item,monster,npc}/
│   │   ├── icons/, audio/, ui/
│   └── js/
│       ├── main.js             # Boot 3D, troca de cenários, câmera, raycasting, WebSocket e HUD
│       └── engine/
│           ├── BMDLoader.js        # Parser BMD 0x0A, SkinnedMesh, bind identidade, bakeStaticBMD, texturas alpha/additive
│           ├── TerrainBuilder.js   # Shader multi-tile + lightmap + InstancedMesh + fade-out de telhados (Lorencia)
│           ├── EntityManager.js    # Players, equipamentos 3D dinâmicos, monstros, NPCs, drops, VFX e labels 2D
│           ├── CharSelectStage.js  # Palco 3D de Seleção e Criação de Personagens
│           └── AudioManager.js     # BGM (login/lorencia), SFX e stopAll() ao fechar aba
└── deploy/
    ├── install_vps.sh          # Provisionamento Ubuntu: venv, systemd (muweb), Nginx (porta 80 + WS + gzip), UFW
    ├── deploy_from_windows.ps1 # Script PowerShell de deploy para VPS (preserva DB por padrão)
    ├── Dockerfile
    └── docker-compose.yml
```

---

## 3. Caminhos Locais no PC do Proprietário (Arquivos Brutos do MU)

O jogo web roda de forma autônoma apenas com o conteúdo deste repositório (`client/assets/` e `server/data/`).  
Porém, **na máquina local do proprietário**, os arquivos originais do MU Online (não versionados no Git por tamanho/licença) ficam nos caminhos exatos abaixo — qualquer agente rodando localmente pode ler e converter novos mapas, modelos, sprites de interface, efeitos e XMLs diretamente deles:

| Recurso | Caminho no PC do Proprietário |
|---|---|
| **Repositório Web (este Git)** | `C:\Projetos\MuMercedes\mu-web\` |
| **Cliente Full Season 22 (`Data/`)** | `C:\Projetos\MuMercedes\IGCN\IGC.Server Suite-FULL-22.1.1.0 T2\Client\Cliente Test Season 22\Data\` |
| **Patch do Cliente (overlay opcional)** | `C:\Projetos\MuMercedes\IGCN\IGC.Server Suite-FULL-22.1.1.0 T2\Client\Client Patch\Data\` |
| **XMLs & Terrains do Servidor IGCN** | `C:\Projetos\MuMercedes\IGCN\IGC.Server Suite-FULL-22.1.1.0 T2\Server\Files\Data\` |
| **Ícones `.gif` de Itens (opcional)** | `C:\Projetos\MuMercedes\MuSoloRZ\server-files\Data\ItemIcons\` |

Subpastas principais dentro de `Cliente Test Season 22\Data\`:
- `World1/`, `Object1/` → Lorencia; `World95/`, `Object95/` → Cena 3D do Navio (Login); `World94/`, `Object94/` → Floresta Roxa (Seleção de Personagem); `World2/`..`World161/` → demais mapas S22.
- `Player/` → `player.bmd` (esqueleto + 417 ações) e armaduras (`HelmClass*`, `ArmorClass*`, `PantClass*`, `GloveClass*`, `BootClass*` — **nomes no singular**!).
- `Item/`, `Monster/`, `NPC/` → modelos `.bmd` e texturas `.ozj`/`.ozt`.
- `Effect/` → texturas oficiais de brilho/upgrade (`Chrome01..09.OZJ`, `Shiny01..06.OZJ`, `Rainbow00.OZJ`, `Spark01..05.OZJ`).
- `Interface/`, `Logo/` → sprites oficiais de HUD, botões, loading screen e telas.
- `Music/`, `Sound/` → músicas `.mp3` e efeitos `.wav`.

---

## 4. Como Abrir, Decodificar e Montar Cada Formato do MU (`.BMD`, `.OBJ`, `.MAP`, `.ATT`, `.OZJ`, `.OZT`, `.OZB`)

**Não reescreva decodificadores do zero** — todas as rotinas já estão implementadas e testadas em `tools/mu_crypto.py`, `tools/build_assets.py` e `tools/build_scenes.py`:

1. **Modelos 3D (`.bmd`)**:
   - **Decodificação (Python)**: `decrypt_bmd_to_plain(raw)` em `tools/mu_crypto.py` detecta automaticamente a versão no header (`0x0A` aberto, `0x0C` XOR, `0x0E` ModulusCryptor com 8 cifras, `0x0F` LEA-256 da Season 22) e devolve sempre um `BMD\x0A` aberto.
   - **Inspeção rápida**: `parse_bmd_metadata(plain)` retorna `(name, mesh_count, bone_count, action_count, texture_names)`.
   - **Exportação + texturas**: `export_bmd(src, dst, tex_search_dirs, tex_out_dir, manifest)` em `tools/build_assets.py`.
   - **Montagem no Three.js (`client/js/engine/BMDLoader.js`)**:
     - `fetchBMD(url, { bindPoseOnly, maxActions })` lê o `BMD\x0A` direto no navegador.
     - **Personagens/Monstros animados (`SkinnedMesh`)**: `buildSkeletonAndClips()` + `createSkinnedMeshesForSkeleton()`. Como os vértices do MU ficam no espaço local do osso, **sempre** usar `boneInverses` identidade (`new THREE.Matrix4()`) ao dar `sm.bind(skeleton, new THREE.Matrix4())`.
     - **Objetos estáticos de mapa**: `bakeStaticBMD(bmd, texDir, manifest)` (converte para Y-up por padrão).
     - **Armas/Escudos/Asas anexadas a ossos do personagem**: `bakeStaticBMD(bmd, texDir, manifest, { yUp: false })` porque o osso do esqueleto já está em Z-up nativo do MU. Espadas usam rotação `[0, -Math.PI / 2, Math.PI / 2]` (`E -Y90`).

2. **Posicionamento de Objetos no Mapa (`EncTerrain*.obj`)**:
   - **Decodificação**: `decrypt_modulus_cryptor(raw[4:])` se começar com `b"OBJ\x01"`, caso contrário `map_file_decrypt(raw)`.
   - **Layout binário**: cabeçalho `<BBh` (`ver, map_num, count`), seguido de `count` registros de tamanho `rec_size = {0:30, 1:32, 2:33, 3:45, 4:46, 5:54}[ver]`, cada um começando com `<h7f` (`otype, px, py, pz, ax, ay, az, scale`).
   - **Filtro obrigatório**: descartar registros sentinela/corrompidos com `NaN`, `abs(v) >= 1e6` ou `scale <= 0.001` (ver `tools/build_scenes.py`).
   - **Mapeamento `otype` → arquivo `.bmd`**: em `World1` (Lorencia) usa o dicionário `WORLD1_OBJECT_NAMES`; em mapas genéricos (`World94`, `World95`, etc.) usa `Object{otype + 1:02d}.bmd`.

3. **Camadas de Terreno (`EncTerrain*.map`)**:
   - **Decodificação**: `decrypt_modulus_cryptor(raw[4:])` se `b"MAP\x01"`, senão `map_file_decrypt(raw)`.
   - **Slices**: `layer1 = dec[2 : 2+65536]`, `layer2 = dec[2+65536 : 2+131072]`, `alpha = dec[2+131072 : 2+196608]` (grade `256×256`).

4. **Colisão e Safe Zone (`EncTerrain*.att` ou `Server/.../Terrains/*.att`)**:
   - **Preferir sempre** o `.att` aberto do servidor (`Server\Files\Data\Map\Terrains\00_Lorencia.att`, últimos `65536` bytes). Bits: `0x01` = Safe Zone, `0x04` = NoMove, `0x08` = NoGround.
   - Se precisar ler do cliente: `bux_convert(decrypt_modulus_cryptor(raw[4:]))` para `b"ATT\x01"` (entradas de 16 bits; pegar o byte baixo).

5. **Heightmap, Lightmap e Câmera de Cena (`*.OZB`, `Camera_Angle_Position.bmd`)**:
   - `TerrainHeight.OZB` → `parse_ozb_height(path)` (grade `256×256` bytes; altura no mundo = `byte * 1.5`).
   - `TerrainLight.OZB` → `parse_ozb_lightmap(path)` (RGB `256×256` aplicado como *vertex colors* no shader de `TerrainBuilder.js`).
   - `Camera_Angle_Position.bmd` → `MAP\x01` ModulusCryptor → `read_camera_config(path)` em `tools/build_scenes.py` retorna INI com `[CAMERA ANGLE]`, `[HERO POSITION]`, `[CAMERA POSITION]` e `[CAMERA FOV]`.

6. **Texturas (`.OZJ` e `.OZT`)**:
   - **`.OZJ` → `.jpg`**: sempre fatiar `raw[24:]` (o MU coloca um cabeçalho JPEG duplicado de 24 bytes; **nunca** usar `raw.find(b'\xff\xd8')`).
   - **`.OZT` → `.png`**: `Image.open(io.BytesIO(raw[4:])).convert("RGBA")`.
   - **Efeitos & Helpers**: texturas terminadas em `_r` (`*_R.OZJ`, `sunshin`, `light`, `beam`) usam `THREE.AdditiveBlending` (`depthWrite: false`); caixas `BosBB.OZJ` são emitters invisíveis ocultados em `BMDLoader.js`.

7. **Conversão de Coordenadas e Montagem no Three.js**:
   - MU `(px, py, pz)` (Z-up, `256 × 100 = 25600`) → Three.js `(px, pz, 25600 - py)` (Y-up).
   - Tile `(tx, ty)` → `((tx + 0.5) * 100, height(tx, ty), 25600 - (ty + 0.5) * 100)`.
   - Rotações `(ax, ay, az)` em graus de objetos de mapa → `mapObjectAngleToQuaternion(ax, ay, az)` usando `MU_TO_THREE_BASIS` em `TerrainBuilder.js`.
   - Para adicionar um novo mapa/cena: criar/estender um conversor baseado em `tools/build_scenes.py`, gerar `terrain.json` + modelos/texturas e carregar com `new LorenciaTerrain(json)` (`buildMesh()` + `loadObjects()`).

---

## 5. API REST, WebSocket e Infraestrutura de Produção (VPS)
- `GET /api/status` — jogadores online e rates do servidor.
- `POST /api/register` / `POST /api/login` — autenticação com hash PBKDF2-SHA256 e retorno de `token`.
- `GET /api/characters?token=...` — lista os personagens da conta e informa o limite em `maxCharacters` (8).
- `POST /api/characters/create` / `POST /api/characters/delete` — criação e exclusão de personagens.
- `WS /ws?token=...&charId=...` — loop de jogo a 10 Hz (`move`, `attack`, `skill`, `pickup`, `use_item`, `shop_buy`, `shop_sell`, `add_stat`, `toggle_autohunt`, `warp`, `chat`).

### Infraestrutura de Produção (VPS)
- **Host**: VPS OCI São Paulo (`143.95.5.203`), SSH porta `22022` (alias local `mu-vps` configurado no Windows do proprietário).
- **Serviços**: `muweb.service` (Uvicorn em `127.0.0.1:8090`) atrás de `nginx` na porta `80` (proxy reverso HTTP + WebSocket `/ws`, gzip e cache de 7 dias em `/assets/`).
- **Persistência**: `/opt/mu-mercedes-data/mu_web.db` (fora de `/opt/mu-mercedes/`).
- **Cache-busting**: alterações em JS/CSS exigem incrementar `?v=N` em `client/index.html` e nos imports ES modules alterados.

### Carregamento por etapa

O login pede o cenário World95 e a API de status. Depois da autenticação, o cliente carrega o catálogo, os modelos de personagem e World94. Ao conectar, carrega World1, NPCs e os manifestos de jogo. O áudio começa sob demanda. O minimapa só é desenhado após abrir. A cena de Lorencia fica na memória durante a sessão. Entre visitas, o navegador pode reutilizar os assets conforme o cache HTTP. Na VPS, os assets têm expiração de sete dias e revalidação por ETag.
