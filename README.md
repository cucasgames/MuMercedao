# ⚔️ MuMercedao 3D (MuMercedes Web Multiplayer)

Versão **3D Web Multiplayer** de **MU Online (Season 22 / IGCN)** rodando direto no navegador com **Three.js + WebGL**, servidor autoritativo **Python (FastAPI + WebSocket + SQLite)** e **MU Helper (Auto-Hunt / Idle)** integrado.

> **Servidor Ao Vivo (VPS São Paulo):** `http://143.95.5.203`
> **Roadmap & Progresso:** veja [ROADMAP.md](ROADMAP.md)

---

## 🏗️ Arquitetura do Projeto

```text
mu-web/
├── tools/
│   ├── mu_crypto.py          # Decodificador MU: BMD 0x0A/0x0C/0x0E (8 cifras Modulus) / 0x0F (LEA-256), MapFileDecrypt, BuxConvert
│   ├── mu_sboxes.py          # Tabelas S-Box CAST5 e MARS para ModulusCryptor
│   └── build_assets.py       # Pipeline 100% Season 22 (Cliente Full + Client Patch + XMLs IGCN -> Web Assets & game_db.json)
├── server/
│   ├── main.py               # FastAPI + WebSocket 10Hz + Static Server
│   ├── world.py              # Simulação autoritativa: A* pathfinding, colisão/Safe Zone, IA de monstros, combate (CalcCharacter.lua), drops, NPCs, Reset e MU Helper
│   ├── db.py                 # Persistência SQLite (contas PBKDF2, sessões, personagens, inventário, equipamentos, skills)
│   ├── config.py             # Rates configuráveis (EXP, DROP, ZEN, RESET_LEVEL, porta)
│   └── data/                 # world1_att.bin e game_db.json importados dos XMLs do IGCN Season 22
├── client/
│   ├── index.html            # Interface clássica do MU Online
│   ├── css/style.css         # Tema obsidian & ouro, globos líquidos HP/MP, janelas e minimapa
│   ├── vendor/               # Three.js r170 local (sem dependência de CDN)
│   ├── assets/               # Modelos .bmd decodificados, texturas .jpg/.png, mapa World1, ícones e áudios S22
│   └── js/
│       ├── main.js           # Boot 3D, Login/Seleção, Câmera isométrica, Raycasting, WebSocket e HUD
│       └── engine/
│           ├── BMDLoader.js      # Parser BMD em Three.js (SkinnedMesh, identidade bind-matrix, loop suave e root-motion lock)
│           ├── TerrainBuilder.js # Shader multi-tile de Lorencia + TerrainLight.OZB + 2.833 objetos 3D instanciados
│           ├── EntityManager.js  # Players, equipamentos 3D dinâmicos, monstros, NPCs, drops, VFX e labels 2D
│           └── AudioManager.js   # Trilha original de Lorencia + SFX (Joias, Level Up, Poção, Espada, Zen)
├── deploy/
│   ├── deploy_from_windows.ps1 # Deploy 1-clique do Windows para a VPS (com preservação de banco ou -CleanDb)
│   ├── install_vps.sh          # Provisionamento Linux: venv, systemd 24/7, Nginx (porta 80 + WS + gzip) e UFW
│   ├── Dockerfile              # Container Docker opcional
│   └── docker-compose.yml      # Orquestração Docker opcional
├── README.md
├── ROADMAP.md
└── requirements.txt
```

---

## 🚀 Como Rodar Localmente (Windows / Linux)

```powershell
# 1. Instalar dependências Python
pip install -r requirements.txt

# 2. (Opcional) Re-converter assets do Cliente Full Season 22 + XMLs IGCN
python tools/build_assets.py

# 3. Iniciar o servidor
python server/main.py
```
Acesse: `http://127.0.0.1:8080`

---

## 🌐 Deploy na VPS (1 Comando)

O banco SQLite de produção fica isolado em `/opt/mu-mercedes-data/mu_web.db`, então atualizar o código nunca apaga contas ou personagens:

```powershell
# Atualização normal (preserva contas e personagens dos amigos)
powershell -ExecutionPolicy Bypass -File C:\Projetos\MuMercedes\mu-web\deploy\deploy_from_windows.ps1

# Instalação limpa zerando também o banco de dados
powershell -ExecutionPolicy Bypass -File C:\Projetos\MuMercedes\mu-web\deploy\deploy_from_windows.ps1 -CleanDb
```

### Comandos úteis na VPS (`root@143.95.5.203`, porta SSH `22022`)
```bash
systemctl status muweb nginx          # Ver status dos serviços
journalctl -u muweb -f                # Acompanhar logs em tempo real
systemctl restart muweb               # Reiniciar o servidor de jogo
```

---

## ⚙️ Configuração de Rates (`server/config.py` ou variáveis de ambiente)

| Variável | Padrão | Descrição |
|---|---|---|
| `MUWEB_EXP_RATE` | `12.0` | Multiplicador de experiência (sobre a curva clássica `(L+9)*L²*10`) |
| `MUWEB_DROP_RATE` | `0.42` | Chance base de drop de item/poção/joia por monstro |
| `MUWEB_ZEN_RATE` | `4.0` | Multiplicador de Zen dropado |
| `MUWEB_RESET_LEVEL` | `50` | Nível mínimo para executar `/reset` |
| `MUWEB_RESET_BONUS_POINTS` | `120` | Pontos extras permanentes por Reset |

---

## 🎮 Controles e Comandos no Jogo

- **Clique Esquerdo**: andar pelo mapa, atacar monstro, falar com NPC ou coletar drop no chão
- **Clique Direito + Arrastar / Scroll**: girar câmera isométrica e ajustar zoom
- **`H`**: ligar/desligar **MU Helper** (caça, coleta e poções automáticas)
- **`Q` / `W`**: usar poção de HP / Mana
- **`1` – `5`**: selecionar/usar skill
- **`C`**: abrir janela de Status e distribuir pontos (`STR / AGI / VIT / ENE / CMD`)
- **`I`**: abrir Inventário e Equipamentos (clique para equipar, beber poção ou usar Joia de Bless/Soul)
- **`Tab`**: mostrar/esconder Minimapa (clique no minimapa para andar até lá)
- **Chat (`Enter`)**: conversar com amigos (gera balão sobre o boneco) ou comandos:
  - `/move safe` · `/move aranhas` · `/move touros` · `/move esqueletos` · `/move boss`
  - `/buff` · `/reset` · `/online`
