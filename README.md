# ⚔️ Mu Mercedes — MU Online Season 22 Web 3D

Versão **3D Web Multiplayer + Idle (MU Helper)** inspirada no **MU Online (Season 22 / IGCN)**, rodando direto no navegador com **Three.js + WebGL** e servidor autoritativo **Python (FastAPI + WebSocket + SQLite)**.

> **Versão atual:** `0.2.0-dev`  
> **Servidor de produção (VPS São Paulo):** [mumercedes.duckdns.org](https://mumercedes.duckdns.org/)  
> **Para agentes de IA:** comece lendo [AGENTS.md](AGENTS.md) e [docs/HANDOFF.md](docs/HANDOFF.md).

---

## 📚 Documentação do Projeto

| Documento | Conteúdo |
|---|---|
| [AGENTS.md](AGENTS.md) | Regras permanentes e fluxo de trabalho para agentes de IA |
| [CHANGELOG.md](CHANGELOG.md) | Histórico real de versões e alterações |
| [docs/HANDOFF.md](docs/HANDOFF.md) | Ponto exato em que o projeto parou e próxima tarefa imediata |
| [docs/PROJECT_STATUS.md](docs/PROJECT_STATUS.md) | O que está concluído, parcial e pendente (sem suposições) |
| [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) | Arquitetura, tecnologias, coordenadas e protocolo WebSocket |
| [docs/GAME_DESIGN.md](docs/GAME_DESIGN.md) | Mecânicas, fórmulas e regras de design aprovadas |
| [docs/ROADMAP.md](docs/ROADMAP.md) | Próximas etapas priorizadas + planos técnicos |
| [docs/KNOWN_ISSUES.md](docs/KNOWN_ISSUES.md) | Bugs conhecidos, causas e soluções propostas |
| [docs/DECISIONS.md](docs/DECISIONS.md) | Decisões do proprietário e abordagens descartadas |

---

## 📋 Requisitos

- **Para rodar o jogo (usando assets já convertidos no repositório):**
  - Python `3.11+`
  - Dependências Python em [requirements.txt](requirements.txt) (`fastapi`, `uvicorn[standard]`, `pillow`)
  - Navegador moderno com suporte a WebGL (Chrome, Edge, Firefox)
  - *Não requer Node.js* (Three.js r170 está embutido em `client/vendor/three.module.js`)
- **Para re-converter assets do cliente MU (opcional):**
  - Pasta externa `IGCN/IGC.Server Suite-FULL-22.1.1.0 T2/` no diretório pai (`../IGCN/...`), contendo o Cliente Full Season 22 e os XMLs do servidor IGCN (não incluída no Git por tamanho e licença).

---

## 🚀 Instalação e Execução Local

```powershell
# 1. Instalar dependências Python
pip install -r requirements.txt

# 2. (Opcional) Configurar variáveis de ambiente
copy .env.example .env

# 3. Iniciar o servidor local
python server/main.py
```

Abra no navegador: `http://127.0.0.1:8080`

### Re-converter assets (somente se tiver a pasta externa `IGCN`)

```powershell
python tools/build_assets.py   # Lorencia (World1), player/itens/monstros/NPCs e XMLs IGCN
python tools/build_scenes.py   # Cenários 3D de Login (World95) e Seleção de Personagem (World94)
```

---

## 🌐 Deploy na VPS

O banco SQLite de produção fica isolado em `/opt/mu-mercedes-data/mu_web.db`, preservando contas e personagens entre atualizações:

```powershell
# Atualização padrão (preserva o banco de dados)
powershell -ExecutionPolicy Bypass -File deploy\deploy_from_windows.ps1

# Instalação limpa (apaga o banco de produção — usar com cuidado)
powershell -ExecutionPolicy Bypass -File deploy\deploy_from_windows.ps1 -CleanDb
```

---

## 🎮 Controles no Jogo

- **Clique Esquerdo**: andar, atacar monstro, falar com NPC ou pegar drop
- **Clique Direito + Arrastar / Scroll**: girar câmera e zoom
- **`H`**: ligar/desligar **MU Helper** (Auto-Hunt)
- **`Q` / `W`**: poção de HP / Mana
- **`1`–`5`**: selecionar skill
- **`C`** / **`I`** / **`Tab`**: Status / Inventário / Minimapa
- **Chat (`Enter`)**: `/move safe`, `/move aranhas`, `/move touros`, `/move esqueletos`, `/move boss`, `/buff`, `/reset`, `/online`
