# Bugs Conhecidos & Soluções — Mu Mercedes

> 18/12 · Skills novas acertam, curam, buffam ou teleportam com números do SkillList, sem o modelo 3D específico do golpe. A área usa a distância do XML e no máximo 8 alvos. Buff cobre um bônus genérico de ataque ou defesa, não cada BuffIndex. Passivas não mudam ficha. Teleporte de aliado só avisa. O aprendizado por requisito entrega orbs e scrolls antes do jogador usar o item. Não há backup `before.tar.gz` deste deploy. Recarregar a aba para pegar `main.js?v=43`.

> 18/12 · ClientDLL é referência parcial. Projeção web ainda requer comparação visual com o Windows. Reconexão abre nova sessão e não restaura estados transitórios como buffs. O cilindro verde do buff é provisório. Testes de rota cobrem o portão leste.

> 18/12 · A prévia EIN mostra as texturas dos componentes. Simulação de partículas e vínculos automáticos com mapas e skills ainda pendentes.

> A pasta Skill contém modelos de montarias, itens e cenários. Prévia de modelo não reproduz composição de partículas. As 12 animações sem malha aparecem como dados no guia. A animação de Chain Lightning é do lançador, os raios ainda usam o efeito anterior.

> Os corpos provisórios foram substituídos em b9343e4. As dez classes adicionais ainda usam atributos, armas e fórmulas em avaliação. Evoluções selecionáveis somente como prévia. Conferência de animação cobre a pose ociosa, sem validar cada ação de combate.

> Ver docs/bmd/itens.csv para 16 modelos ausentes, 7 nomes com pontuação ou espaço final e 6 referências Empty.

> A leitura de tabelas não ativa os sistemas. 17 opções adicionais sem confirmação. As habilidades 24 e 61 têm dano e MP distintos entre BMD e XML. No jogo valem os números do servidor. Textos em inglês do cliente.

> Dez classes provisórias. Evoluções e árvore ainda sem progressão ativa. Baú por personagem. Dicas sem desgaste dinâmico ou opções ausentes dos dados. Short Sword permite 15 classes, exceto Gun Crusher.

> A versão pública ad8e17c já contém o bloqueio ofensivo. Recarregar abas antigas para receber os novos painéis.

> O suporte novo é de equipamento e persistência. Não inclui efeitos especiais de anéis, resistências ou modelo 3D de auxiliar.

> A grade organiza visualmente os itens com w/h e expande em linhas adicionais. O limite do servidor permanece em 48 entradas. Ainda não há posições persistentes, arrastar itens ou painel expandido de efeitos. Ícones seguem o catálogo existente.

> Após a publicação 9a0025f, clientes com aba antiga precisam recarregar o jogo para usar o novo protocolo de lojas.

> A posição da arma guardada usa ajustes visuais por categoria. A combinação com asas e armas grandes ainda pode apresentar sobreposição.

> O alcance de três casas acomoda o balcão da Lumen e é uma escolha do web. Preços permanecem estimados. Oito ofertas sem ícone. Skill e durabilidade das ofertas ficam registradas, sem novas mecânicas. Pad Helm e pose do Skull Staff ajustados especificamente para Dark Wizard, ainda sem validação com asas.

> 594abbf corrige o golpe interrompido do jogador e a caminhada usada como ataque dos monstros. A primeira animação pode faltar se o evento chegar antes do carregamento do modelo. A orientação foi conferida na Short Sword. Faltam as demais espadas e armas de duas mãos. O navegador pediu /favicon.ico duas vezes e recebeu 404.

> Revisão de Lorencia — AG e SD vivem na sessão. O SD ainda não absorve dano por falta de PvP. As chamas da ponte usam Fire02 do cliente S22 e posições ajustadas ao modelo Bridge01. A próxima rodada de Lorencia inclui validação de lojas, spawns, combate e progressão.

> Carregamento por etapas — A referência de enquadramento foi conferida no bar, tile (124, 132), com janela de 800 × 628. O alvo vertical foi reduzido e o chat ficou mais compacto. Os assets podem sair do cache conforme o espaço do navegador e as preferências do usuário.

> Rodada de dados do servidor — As 11 skills ajustadas mantêm dano, mana e recarga próprios. As 179 regulares seguem SkillList.xml. Árvores master e de 4ª classe ainda não são jogáveis. A disponibilidade natural do pergaminho Chain Lightning depende de monstros do nível adequado.

> Atualização de 17/12/2026 — O estado em produção agora inclui os ajustes de câmera, rótulos e transparência em Lorencia e o novo HUD. Ainda faltam confirmar o enquadramento lado a lado com o cliente original e implementar AG, SD e atribuição E/R.

> Atualização de 17/12/2026 — Os slots E/R estão visíveis e sem item atribuído. O HUD ainda não usa barras de AG e SD porque a API de jogo não transmite esses recursos.

> Atualização de 17/12/2026 — Na versão de teste, o 404 de manlower01.bmd foi eliminado da composição de Hanzo com o modelo Smith01 do IGCN. A luz do bar usa mesclagem aditiva e as plantas usam as texturas com transparência. Os rótulos duplicados e os cortes da barra superior e do chat foram corrigidos no cenário e nos tamanhos de janela testados. A orientação clássica foi aproximada com os valores do IGCN. A comparação lado a lado com o cliente original continua pendente.

> Atualização de 17/12/2026 — O herói usa a posição HERO POSITION do cliente. O círculo luminoso permanece deslocado na cena e precisa de conferência com a referência antes de ajustar o enquadramento.

> Atualização de 17/12/2026 — World94 — na prévia isolada, o círculo luminoso aparece à esquerda do centro. Conferir a posição dos pés do herói antes da integração.

> 17/12/2026 — A seleção de canal altera o nome no login. O servidor ainda mantém um mundo único com taxas globais.

> Corrigido ataque de dentro da cidade. Em Y 127, X 164 ainda é seguro. O terreno libera combate a partir de X 173.

## 1. Bugs Ativos (Ainda em Aberto)

A seleção provisória exibe oito posições em um menu. A apresentação visual dos slots conforme a referência ainda está pendente.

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

### 1.5 Animações do `player.bmd` Season 22 (Revisão pendente)
- **Onde ocorre**: in-game (`EntityManager.js`) e Seleção de Personagem (`CharSelectStage.js`).
- **Situação**: temporariamente usando `#50/#51` (walk/run), `#79` (asas), `#113/#117` (melee), `#155/#163` (caster), mas ainda há ações incorretas/inconsistentes.
- **Solução proposta**: revisar e mapear completamente o `player.bmd` S22 (417 ações): `Idle`, `Walk` (Safe Zone / sem bota `+5`), `Run` (com bota `+5`), `Fly` (com asas) e ataques por categoria de arma (espada 1M/2M, cajado, arco/besta, cetro).

### 1.6 Empunhadura das armas & Attachments (Ainda precisa corrigir)
- **Onde ocorre**: mão direita/esquerda e costas do personagem (`EntityManager.js` e `CharSelectStage.js`).
- **Situação**: apesar do ajuste anterior para `E (-Y90)`, o proprietário confirmou que **a empunhadura ainda precisa ser corrigida/refinada**, além de ajustar individualmente escudos (mão esquerda), cajados, arcos/bestas e asas nos ossos corretos do esqueleto S22.
- **Solução proposta**: inspecionar o ponto de pivô/offset de posição + rotação no osso da mão (`r hand` / `l hand`) e criar uma tabela `ATTACH_OFFSETS` por tipo de arma/escudo/asa validada visualmente em 360°.

### 1.7 Câmera in-game (Avaliar fixar a câmera)
- **Onde ocorre**: `client/js/main.js` (`updateCamera` e controle de clique direito).
- **Situação**: o proprietário sugeriu **avaliar fixar a câmera** no ângulo isométrico clássico do MU (ou manter travada por padrão com opção de liberar), evitando que o jogador perca o enquadramento clássico.
- **Solução proposta**: calibrar o ângulo/distância/FOV clássicos do MU e travar a rotação por padrão (ou oferecer um botão/atalho simples para alternar Câmera Fixa / Câmera Livre).

### 1.8 Erro do navegador embutido Antigravity ao fechar a aba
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
