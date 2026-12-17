# Arquitetura — Mu Mercedes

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

## 3. Convenções Técnicas Críticas

### Sistema de Coordenadas (MU Online → Three.js)
- MU Online usa **Z-up** em escala `256 × 100 = 25600` unidades.
- Three.js usa **Y-up**:
  - Posição de objeto: `(px, py, pz)` → `(px, pz, 25600 - py)`.
  - Tile `(tx, ty)` → mundo `((tx + 0.5) * 100, height(tx, ty), 25600 - (ty + 0.5) * 100)`.
- Rotações de objetos de mapa são convertidas pela mudança de base `MU_TO_THREE_BASIS` em `TerrainBuilder.js`.

### Pipeline de Modelos `.bmd` e Texturas
- Todos os `.bmd` salvos em `client/assets/models/` já estão descriptografados para o formato aberto `BMD\x0A`.
- **SkinnedMesh**: vértices no `.bmd` ficam no espaço local do osso. Por isso `BMDLoader.js` passa matrizes `boneInverses` identidade (`new THREE.Matrix4()`) para `THREE.Skeleton`.
- **Attachments em ossos** (armas/escudos/asas): usar `bakeStaticBMD(..., { yUp: false })` porque o osso do rig já está no espaço Z-up nativo do MU. Rotação aprovada para espadas: `[0, -Math.PI / 2, 0]`.
- **Texturas `.OZJ`**: possuem cabeçalho de 24 bytes antes do JPEG real (`raw[24:]`).
- **Texturas aditivas (`*_r`)**: `build_scenes.py` marca texturas `*_r`, `sunshin`, `light`, `beam` com `"additive": true`, renderizadas em `BMDLoader.js` com `THREE.AdditiveBlending` + `depthWrite: false`. Caixas invisíveis auxiliares (`BosBB.OZJ`) são ocultadas automaticamente.

### API REST & WebSocket
- `GET /api/status` — jogadores online e rates do servidor.
- `POST /api/register` / `POST /api/login` — autenticação com hash PBKDF2-SHA256 e retorno de `token`.
- `GET /api/characters?token=...` — lista personagens da conta (até 5).
- `POST /api/characters/create` / `POST /api/characters/delete` — criação e exclusão de personagens.
- `WS /ws?token=...&charId=...` — loop de jogo a 10 Hz (`move`, `attack`, `skill`, `pickup`, `use_item`, `shop_buy`, `shop_sell`, `add_stat`, `toggle_autohunt`, `warp`, `chat`).

### Infraestrutura de Produção (VPS)
- **Host**: VPS OCI São Paulo (`143.95.5.203`), SSH porta `22022` (alias local `mu-vps` configurado no Windows do proprietário).
- **Serviços**: `muweb.service` (Uvicorn em `127.0.0.1:8090`) atrás de `nginx` na porta `80` (proxy reverso HTTP + WebSocket `/ws`, gzip e cache de 7 dias em `/assets/`).
- **Persistência**: `/opt/mu-mercedes-data/mu_web.db` (fora de `/opt/mu-mercedes/`).
- **Cache-busting**: alterações em JS/CSS exigem incrementar `?v=N` em `client/index.html` e nos imports ES modules alterados.
