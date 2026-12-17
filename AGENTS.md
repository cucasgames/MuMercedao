# AGENTS.md — Instruções Permanentes para Agentes de IA

Este documento define as regras obrigatórias para qualquer agente de IA (Antigravity, ChatGPT/Codex, Claude Code, Cursor, etc.) que assumir ou contribuir com o projeto **Mu Mercedes**.

---

## 1. Leitura Obrigatória Antes de Alterar Código

Antes de fazer qualquer mudança, leia nesta ordem:
1. `docs/HANDOFF.md` — ponto exato onde o último agente parou e próxima tarefa imediata.
2. `docs/PROJECT_STATUS.md` — o que realmente funciona hoje vs. o que é apenas planejado.
3. `docs/DECISIONS.md` — preferências do proprietário e decisões que **não devem ser revertidas**.
4. `docs/KNOWN_ISSUES.md` — bugs já mapeados para não perder tempo redescobrindo.
5. `docs/ARCHITECTURE.md` — estrutura real de pastas, sistema de coordenadas e pipeline de assets.

---

## 2. Regras de Fluxo de Desenvolvimento

1. **Manter a documentação atualizada após cada implementação**: sempre atualizar `docs/PROJECT_STATUS.md`, `docs/ROADMAP.md` e `docs/KNOWN_ISSUES.md` quando concluir ou alterar algo.
2. **Registrar alterações importantes no `CHANGELOG.md`**: toda feature, correção relevante ou mudança de comportamento deve entrar em `[Unreleased]` ou na nova tag de versão.
3. **Utilizar commits descritivos**: usar prefixos claros (`feat:`, `fix:`, `docs:`, `refactor:`, `chore:`) explicando *o quê* e *por quê*.
4. **Testar as funcionalidades antes de concluir tarefas**:
   - Subir o servidor local (`python server/main.py` em `http://127.0.0.1:8080`) e validar visualmente/funcionalmente no navegador, verificando console sem erros JS e requisições sem 404 inesperados.
   - Sempre atualizar os query strings de cache-busting (`?v=N`) em `client/index.html` e imports ES modules alterados quando modificar JS/CSS.
5. **Preservar as decisões aprovadas pelo proprietário**:
   - Nome da marca: **Mu Mercedes** (não usar "MuSolo" nem reverter para "MuMercedao" em textos visíveis).
   - Autenticidade visual: usar assets/sprites/mapas reais do **Cliente Full Season 22 (IGCN)** sempre que existirem.
   - Empunhadura das espadas: manter rotação `E (-Y90)` (`[0, -Math.PI/2, 0]`) com `bakeStaticBMD(..., { yUp: false })`.
   - Idioma de comunicação com o proprietário: **Português (BR)**, objetivo e claro.
6. **Atualizar `docs/HANDOFF.md` ao final de cada sessão**: deixar explícito o último commit, o estado local vs. VPS, o que foi testado e qual é o próximo passo exato.
7. **Não sobrescrever trabalho existente inadvertidamente**:
   - Nunca apagar ou sobrescrever o banco SQLite de produção (`/opt/mu-mercedes-data/mu_web.db`) durante deploys na VPS (salvo pedido explícito com `-CleanDb`).
   - Não reescrever módulos inteiros sem necessidade; prefira edições cirúrgicas.
8. **Criar branches para alterações importantes**:
   - Para mudanças grandes (novos mapas, refatorações de engine, novos sistemas de combate/HUD), trabalhar em branch dedicada (`feat/...`, `fix/...`) e integrar em `main` após validação.

---

## 3. Segurança e Higiene do Repositório

- **Nunca commitar** senhas, tokens, chaves SSH (`id_ed25519`, `*.pem`, `*.key`), arquivos `.env` ou bancos `.db`.
- O cliente bruto do MU Online (`IGCN/...`) fica **fora** deste repositório Git (`c:\Projetos\MuMercedes\IGCN\`). Somente os assets já convertidos para web (`client/assets/` e `server/data/`) fazem parte do repo.
- Se rodar `tools/build_assets.py` ou `tools/build_scenes.py`, verificar antes se o diretório externo `IGCN` existe na máquina.

---

## 4. Caminhos Locais & Decodificação de Arquivos MU (Resumo Rápido)

- **Arquivos brutos do MU no PC do proprietário** (fora do Git):
  - Cliente Full S22: `C:\Projetos\MuMercedes\IGCN\IGC.Server Suite-FULL-22.1.1.0 T2\Client\Cliente Test Season 22\Data\`
  - XMLs/Terrains IGCN: `C:\Projetos\MuMercedes\IGCN\IGC.Server Suite-FULL-22.1.1.0 T2\Server\Files\Data\`
- **Guia completo de abertura, decodificação e montagem** (`.bmd`, `EncTerrain*.obj/.map/.att`, `.OZB`, `.OZJ`, `.OZT`, `Camera_Angle_Position.bmd` e Three.js): ver **`docs/ARCHITECTURE.md` (Seções 3 e 4)** e os módulos prontos `tools/mu_crypto.py`, `tools/build_assets.py` e `tools/build_scenes.py`.
- **Sistema de coordenadas**: MU `(px, py, pz)` (Z-up) → Three.js `(px, pz, 25600 - py)` (Y-up).
- **Texturas `.OZJ`**: sempre remover exatamente os 24 primeiros bytes (`raw[24:]`), nunca buscar `\xff\xd8`.
- **SkinnedMesh do MU**: vértices `.bmd` ficam em espaço local do osso → sempre usar matrizes `boneInverses` identidade em `THREE.Skeleton` e `sm.bind(skeleton, new THREE.Matrix4())`.
- **Nomes singulares do cliente MU**: `PantClass02.bmd`, `GloveClass02.bmd`, `BootClass02.bmd` (singular, não plural).
- **Animações `player.bmd` S22**: o proprietário pediu para deixar o ajuste fino das animações de andar/correr/atacar para uma etapa posterior dedicada.
