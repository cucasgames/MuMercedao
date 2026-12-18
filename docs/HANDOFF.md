# Handoff — Ponto Exato de Continuidade (Mu Mercedes)

> 18/12 · O proprietário pediu para commitar toda a árvore ao fim de cada sessão. Branch `feat/s22-gameplay`. O deploy `deploy/deploy_from_windows.ps1` publicou esta árvore em `/opt/mu-mercedes` e reiniciou `muweb` quando o HEAD ainda era `b2adb03`. Não houve `-CleanDb`, tag nem `before.tar.gz`. O banco segue em `/opt/mu-mercedes-data/mu_web.db`. HTTPS em https://mumercedes.duckdns.org respondeu 200. `assets/data/skills_s22.json` público tem 179 skills. `js/main.js?v=43` carrega esse arquivo. `install_vps.sh` reescreveu o vhost HTTP `sites-available/muweb`; `muweb-duckdns` permaneceu habilitado. A árvore também inclui `server/s22_stats.py`, `server/data/combat.json`, `tools/build_combat.py`, `tests/test_season22.py` e as peças `item892`. A documentação deste commit foi escrita depois do deploy.

> Próximo passo das skills: ligar o efeito visual de cada golpe aos modelos já importados de Skill e Effect, só quando o vínculo estiver comprovado. Não tratar o Damage das UseType 3, 4 e 7–11 como dano: é índice de fórmula. Passivas entram na lista e ainda não alteram atributos. Validar no navegador público Poison, Hellfire, Soul Barrier e Teleport com uma conta temporária e removê-la depois. Os 20 testes `tests.test_skills` e `tests.test_season22` passaram localmente; esta sessão não jogou o combate no Chrome.

> Como o catálogo funciona: `python tools/skill_catalog.py` lê `IGCN/.../Server/Files/Data/Skills/SkillList.xml` e grava o mesmo JSON em `server/data/skills_s22.json` e `client/assets/data/skills_s22.json`. UseType 0, 1 e 2. As 11 skills já ajustadas em `game_db.json` ficam de fora e vencem no `setdefault`: 4, 9, 11, 22, 24, 26, 41, 42, 61, 214 e 215. Contagem do arquivo novo: 123 ataques, 33 buffs, 20 passivas, 1 teleporte, 1 teleporte de aliado e 1 cura. O cliente mescla o arquivo em `prepareCharacterSelect` depois de `game_db.json?v=12`.

> Aprendizado em `GameWorld._sync_skills`: ao entrar, subir de nível, gastar ponto e equipar. Exige classe, nível, STR, AGI, VIT, ENE e CMD. `itemSkill` só entra se a arma equipada tiver o `skillIndex`. `parchment_skills` é lido antes de `_bind_scrolls` e hoje bloqueia só quem já tinha `learnSkill` no `game_db` (214 e 215). Orbs e scrolls das seções 12 e 15 ganham `learnSkill` pelo nome (`Orb of` / `Scroll of`), mas esse vínculo não impede o aprendizado por requisito. O flag `scroll` do JSON é informativo.

> Combate: `kind` `attack` usa dano da arma ou magia mais `Damage` e `StatType1/StatValue1` quando `scaled` é verdadeiro. `BeAttack` vira área, até 8 alvos nas skills novas e 5 nas 11 antigas. Buff soma ataque ou defesa por `Duration` ou 60 s. Teleporte anda `Distance` casas na direção do personagem. Aliado e passiva só avisam. Cura continua em `_cast_heal`, inclusive o bloqueio de zona segura. `action_for` cai na ação básica quando não há rota em `combat.json`. Não regravar as 11 skills ao rodar `tools/build_assets.py`: o final dela chama `write_catalog()`.

> 18/12 · Produção 5ed54ce, tag deploy/clientdll-s22-5ed54ce. Backup /opt/mu-releases/public-5ed54ce/before.tar.gz. Serviço muweb reiniciado sem jogadores conectados. 31 testes passaram. Chrome pelo domínio público com Elf, WSS, inclinação, limite de zoom, F7, EXP, inventário, caminho até 169/129, buff de 9:59 e reconexão WSS após fechamento simulado 1006. Contas temporárias removidas. Ver docs/CLIENTDLL.md. Próximo passo é validar ModelAnimation e ModelTransform com poses de ataque e armas.

> 18/12 · Produção 5304c9e em deploy/effect-s22-5304c9e. Backup /opt/mu-releases/public-5304c9e/before.tar.gz e added.json. 1.573 arquivos verificados pelo domínio público, 333 BMD lidos no Chrome, prévia 3D e textura EIN abertas. Oito testes passaram. Próximo passo é identificar vínculos de Effect nos mapas e skills.

> 18/12 · Produção 1883ab5 sobre fd7d5da. Backups /opt/mu-releases/public-<hash>/before.tar.gz. 13 testes de skills, 699 arquivos HTTPS e mais cinco do ajuste, todos os 249 modelos/animações lidos pelo navegador. Elf via WSS, ícones, prévia de Fenrir com seletor e eventos visuais simulados de 24/215. Conta removida. Sem mudança de fórmulas ou reinício. Próximo passo é validar em combate real e conferir a pasta Effect.

> 18/12 · Produção b9343e4 em deploy/player-s22-b9343e4. Backup /opt/mu-releases/public-b9343e4/before.tar.gz e added.json. 1196 arquivos conferidos na VPS, 91 via HTTPS. Dois testes Player e 60 prévias com movimento e material no navegador público. Crusader criado após prévia 416 entrou via WSS com corpo 16 e foi removido. Sem reinício, banco preservado. A seguir validar ações específicas, atributos e armas das dez classes em teste.

> Após 7294bc2 em produção, auditoria local de Data em docs/bmd. Não houve deploy. Usar Local para as tabelas. Verificar as 16 referências ausentes antes de adicionar itens.

> 18/12 · VPS e cliente local em 7294bc2, tag deploy/local-s22-7294bc2. Backup /opt/mu-releases/public-7294bc2/before.tar.gz e lista added.json. Deploy só de arquivos estáticos, sem reiniciar serviço. HTTPS conferiu nove arquivos. Cinco testes de importação passaram. Chrome em https://mumercedes.duckdns.org/ via WSS validou inventário, Cyclone e guia F1 com Pandora Box, skills, diálogos, pets e conjuntos. Na primeira tentativa o teste acessou a seleção antes de finalizar o login e expirou. Repetido após a cena inicial carregar. Contas de QA removidas.
>
> Fonte Cliente Test Season 22/Data/Local. Rodar python tools/local_bmd.py após mudar BMD ou XML. O script gera a base de inspeção tools/local-s22.db fora do Git, docs/LOCAL_S22.json e cinco JSONs públicos filtrados. Os 62 BMDs lidos incluem tabelas apenas separadas em registros binários e XMLs filtrados. Os três de conexão permanecem privados. Consultar o guia não libera ações. Próxima tarefa é revisar as 17 opções e as 77 habilidades com diferenças numéricas antes de integrar efeitos, priorizando 24 e 61. Receitas, quests, eventos e recompensas exigem implementação própria no servidor.

> Produção 87d5678 sobre 586d007. Backups em /opt/mu-releases/public-<hash>/before.tar.gz, banco prévio em public-586d007/backup.db. QA via domínio público HTTPS/WSS com Dark Knight, inventário, K e Bar da Lumen. Limite 2000 sem reset.

> Produção em ad8e17c, tag deploy/paineis-safezone-ad8e17c. Backup anterior em /opt/mu-releases/public-ad8e17c/before.tar.gz com before.sha256. Banco preservado. Passaram 15 testes e a verificação HTTPS de 20 arquivos.

> 8d7c1bd em feat/paineis-s22. Validados 13 testes na VPS e equipar, substituir e retirar acessórios no navegador. Produção ainda em 9a0025f.

> Branch feat/paineis-s22, código 3e2e26b. Ficha C e inventário I/V usam regiões de InventoryFrame_I1.ozd exportadas por tools/build_panels.py. Produção em 9a0025f. Não incluir quests nesta rodada.

> Produção em 9a0025f, tag deploy/lorencia-9a0025f. Backup anterior em /opt/mu-releases/public-9a0025f/before.tar.gz com before.sha256. Serviço ativo, banco preservado, 12 testes na VPS e 13 arquivos públicos conferidos. Próxima etapa é coletar o retorno dos jogadores.

> 9a0025f inclui a troca de arma de 07830fe. Validado na VPS isolada em Lorencia e no cemitério. Produção continua em 408272b.

> Branch fix/mago-s22 inclui lojas 9d1cf52 e mago c275749, ainda sem publicação pública. VPS isolada validada com banco de teste e equipamentos equivalentes aos do Cucas. Produção em 408272b. Publicar cliente e servidor juntos quando autorizado.

> 594abbf na branch fix/lorencia-combate inclui a revisão 54abbc9. Oito testes passaram localmente e na VPS isolada. Dark Knight com as cinco peças Dragon e Short Sword enfrentou Bull Fighter em (123, 79) pelo WebSocket. Produção segue em 408272b. Publicar cliente e servidor juntos quando autorizado.

> Revisão de Lorencia — A branch feat/lorencia-hud ajusta a câmera, acrescenta chamas na ponte, compacta o HUD e mostra mensagens recentes com o campo fechado. AG e SD são calculados no servidor. Testados na VPS com banco isolado e na ponte em (163, 127). A rodada ainda aguarda publicação. A próxima fase é fechar o ciclo de Lorencia conforme a lista no ROADMAP.md.

> Publicação 408272b — Produção em 408272b, tag deploy/chat-skills-loading-408272b. Backup anterior em /opt/mu-releases/public-408272b/before.tar.gz com before.sha256. Validados na VPS o chat oculto, a abertura e o envio com Enter, o histórico, o fechamento com Esc e o recolhimento após cinco segundos fora do foco. Foram publicados também as skills de Summoner e o carregamento por etapas.

> Carregamento por etapas — O carregamento por etapas e o minimapa fechado por padrão estão na branch feat/carregamento-por-etapas, criada sobre feat/skills-igcn. Na VPS de teste foi validado que o login carrega World95, a seleção pede World94 e o mapa de Lorencia só é solicitado no Connect. Botão e Tab controlam o minimapa e a reentrada na mesma sessão reutiliza a cena. O pacote ainda aguarda publicação.

> Rodada de dados do servidor — Skills em feat/skills-igcn. O inventário de fontes IGCN está em SERVER_DATA.md. Os cinco testes passaram localmente e na VPS. No navegador da instância isolada, a Summoner aprendeu Chain Lightning no inventário e selecionou o terceiro slot após confirmação do servidor. Falta revisar lojas, posições e conversão dos NPCs restantes de Lorencia. Publicação das skills pendente.

> Atualização de 17/12/2026 — Produção em 7a1d6d1, tag deploy/world94-hud-7a1d6d1. Backup verificado em /opt/mu-releases/public-7a1d6d1/before.tar.gz com before.sha256. O pacote passou pelo teste de oito slots na VPS, e 17 arquivos públicos foram comparados byte a byte via HTTPS após a publicação. O banco persistente fica fora do pacote. Próximos itens são definir a atribuição de E/R e o suporte do servidor para AG e SD.

> Atualização de 17/12/2026 — HUD com glifos e molduras de Interface do cliente S22. Na instância de teste da VPS, Q e W reduziram a contagem de poções e a tecla 2 selecionou a segunda habilidade. Inventário abriu normalmente. O HUD e o chat caberam na janela de 390 pixels. E e R continuam sem atribuição. AG e SD dependem de mecânicas e valores autoritativos no servidor.

> Atualização de 17/12/2026 — As correções de Lorencia estão nos commits 03c3fe3 e f489b31, testadas na instância temporária da VPS. Foi possível entrar, movimentar o herói, usar o zoom e conferir a interface. A publicação está pendente junto com a seleção World94. O próximo trabalho é o HUD.

> Atualização de 17/12/2026 — A branch feat/world94 integra o cenário World94 à seleção. Na instância de teste da VPS, foram validados o carregamento de 72 recursos, a troca de herói, a volta após cancelar e a criação do oitavo personagem. O endereço público continua em deploy/slots-6363b7d. Falta confirmar o alinhamento visual com a referência antes de publicar o cenário.

> Atualização de 17/12/2026 — O domínio público usa HTTPS e redireciona HTTP. A configuração está em deploy/muweb-duckdns.conf e o Certbot usa certbot.timer. O hook deploy/reload-nginx-after-cert-renewal.sh recarrega o Nginx após renovar o certificado do domínio. Para voltar ao vhost anterior, desabilitar somente o link sites-enabled/muweb-duckdns, testar com nginx -t e recarregar. A configuração anterior foi guardada em /opt/mu-releases/https-duckdns/muweb.before.conf.

> Atualização de 17/12/2026 — Produção em 6363b7d (tag deploy/slots-6363b7d). Teste funcional na VPS com banco temporário e conferência pública após o deploy. Backup verificado dos cinco arquivos substituídos em /opt/mu-releases/slots-6363b7d/before.tar.gz. Próxima tarefa visual — montar a seleção de oito slots conforme a referência.

> Atualização de 17/12/2026 — Produção em ad2202b (tag deploy/navio-ad2202b). A cópia before.tar.gz preserva o cliente parcial anterior, não uma versão estável. Para recuperar o navio validado, conferir e extrair ad2202b.tar em diretório separado e sincronizar apenas client/ sem exclusões. Na branch feat/world94, testar o herói no pedestal com CharacterWorld.js antes de ligar o cenário a CharSelectStage.js. O proprietário escolheu oito slots. O limite foi implementado e testado em banco temporário. A seleção atual usa um menu de personagens com oito posições. A apresentação do print e a ligação do cenário continuam pendentes. As notas do Antigravity abaixo são históricas.

> 17/12/2026 — Base 1d553f0. Login validado localmente. Backup da VPS em /opt/mu-releases/navio-1d553f0/before.tar.gz com before.sha256. Próxima etapa local — World94. O limite histórico de cinco foi substituído por oito.

> **Data do handoff:** 2026-12-17  
> **Motivo da pausa:** limite de cota da sessão atual; proprietário solicitou congelar novas features e preparar transferência completa via GitHub.

---

> Correção 658c11e isolada em fix/safezone, baseada em main. 14 testes na VPS. Produção 9a0025f ainda sem a correção.

## 1. Onde Exatamente Paramos

Estávamos executando o plano de **5 etapas** para deixar as telas do **Mu Mercedes** no estilo dos prints de referência enviados pelo proprietário:

1. **Etapa 1 (Concluída localmente, commit `65405af` — falta deploy na VPS e 1 checagem visual rápida)**:
   - Convertemos os dois cenários 3D oficiais do cliente Season 22 com `tools/build_scenes.py`:
     - `World95` → `client/assets/maps/login/` (Navio no Mar — Login)
     - `World94` → `client/assets/maps/charselect/` (Floresta Roxa com Cachoeiras — Seleção de Personagem)
   - Implementamos a nova tela de **Seleção de Servidor** e **Login** (`Mu Mercedes`, 3 canais, painel `SERVER NEWS`, caixa de login limpa) sobre o cenário 3D do Navio (`World95`).
   - Testamos no navegador local (`http://127.0.0.1:8080`): 0 erros de console, 0 falhas HTTP.
   - Em seguida aplicamos **3 ajustes finos** (`65405af`):
     1. Elevação da câmera do navio (`cy = cp.Z - 240 ≈ 1594`) para esconder a quilha submersa e mostrar melhor o convés/mastros.
     2. Ocultação da caixa auxiliar invisível `BosBB.OZJ` em `BMDLoader.js` (que aparecia como cubo cinza perto da popa).
     3. Remoção de regra CSS duplicada que fazia `Ver S22` sobrepor o botão `Credit`.
   - O `scp` para a VPS foi cancelado pelo usuário no meio para fazermos este handoff — portanto **a VPS (`http://143.95.5.203`) ainda NÃO recebeu a Etapa 1**.

---

## 2. Próxima Tarefa Recomendada (Passo a Passo para o Próximo Agente)

### Passo A — Validar e Subir a Etapa 1 na VPS (5 min)
1. Rodar `python server/main.py` e abrir `http://127.0.0.1:8080`.
2. Conferir visualmente se os 3 ajustes finais do commit `65405af` ficaram bons (câmera do navio sem quilha exposta, sem cubo cinza na popa, `Ver S22` sem sobrepor `Credit`).
3. Subir para a VPS (sem apagar o banco `/opt/mu-mercedes-data/mu_web.db`!) enviando os novos assets (`assets/maps/login`, `assets/models/object95`, `assets/textures/object95`) e arquivos client atualizados (`index.html`, `css/style.css`, `js/main.js`, `js/engine/BMDLoader.js`, `js/engine/TerrainBuilder.js`).

### Passo B — Etapa 2: Seleção de Personagem na Floresta Roxa (`World94`)
Os assets **já estão convertidos e versionados no repositório** (`client/assets/maps/charselect/terrain.json`, `models/object94/`, `textures/object94/`):
1. Carregar `assets/maps/charselect/terrain.json` via `LorenciaTerrain` em `CharSelectStage.js` (ou `main.js`).
2. Usar o `cameraConfig` descriptografado de `World94`:
   - Posição exata do herói no pedestal: `HERO POSITION = (14229.3, 12360.4, 158.4)` → Three.js `(14229.3, 158.4, 25600 - 12360.4)`.
   - Posição da câmera: `CAMERA POSITION = (15215.1, 12186.5, 529.4)` → Three.js `(15215.1, 529.4, 25600 - 12186.5)`, `FOV = 35`.
3. Mostrar **1 personagem por vez** no pedestal central e colocar a **lista vertical de slots à direita** (classe, nome, nível e slots vazios `"Basic character slot"` — 8 slots aprovados pelo proprietário).
4. Posicionar `Create` e `Menu` no canto inferior esquerdo, `Connect` e `Delete` no canto inferior direito, e barra de dicas rotativas em amarelo no rodapé.

### Passo C — Etapas Seguintes (conforme `docs/ROADMAP.md`)
- **Etapa 3**: Criação de Personagem (câmera retrato/busto, lista vertical vermelha de classes, tabela `STR/AGI/STA/ENG`, reset correto da câmera ao cancelar).
- **Etapa 4**: HUD in-game estilo Season 22 usando sprites reais de `Data/Interface`.
- **Etapa 5**: Ajustes finos e correções pendentes (ver `docs/KNOWN_ISSUES.md`):
  - **Corrigir empunhadura das armas** (e attachments de escudo, cajado, arco e asas).
  - **Avaliar fixar a câmera** no ângulo clássico do MU (ou opção travada por padrão).
  - **Revisar animações** do `player.bmd` S22 (`Idle`, `Walk`, `Run`, `Fly`, ataques).
  - Corrigir `manlower01.bmd` 404, filtro de distância nos labels de NPCs, blending de bandeiras e visual `+0..+15` + Excellent rainbow + Botas `+5`.

---

## 3. Arquivos Externos Necessários (Fora do Git)

O jogo roda **100% autônomo** apenas com o conteúdo deste repositório Git (os assets web já estão convertidos em `client/assets/` e `server/data/`).  
Somente se precisar converter **novos mapas, modelos, sprites de interface ou XMLs**, será necessária a pasta externa na máquina do proprietário:
- `C:\Projetos\MuMercedes\IGCN\IGC.Server Suite-FULL-22.1.1.0 T2\`

---

## 4. Lembrete de Regras para o Próximo Agente

Consulte `AGENTS.md` — especialmente:
- Sempre incrementar `?v=N` nos imports JS/CSS ao editar arquivos do cliente.
- Nunca commitar `.env`, `.db` ou chaves SSH.
- Nunca apagar `/opt/mu-mercedes-data/mu_web.db` na VPS.
- Atualizar `CHANGELOG.md`, `docs/PROJECT_STATUS.md` e `docs/HANDOFF.md` ao encerrar cada sessão.
