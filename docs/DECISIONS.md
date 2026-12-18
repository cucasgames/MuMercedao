# Decisões Técnicas & Preferências do Proprietário — Mu Mercedes

> 18/12 · Ao terminar uma sessão com código, dados ou documentação alterados, commitar toda a árvore de `mu-web`. Não incluir `.env`, bancos `.db` nem chaves. Não fazer push sem pedido explícito.

> 18/12 · Skills regulares UseType 0, 1 e 2 entram por `skills_s22.json` e são aprendidas ao cumprir requisito ou ao equipar a arma. Não sobrescrever as 11 skills de `game_db.json`. Chain Lightning e Drain Life continuam só por pergaminho. UseType de árvore master e 4ª classe ficam inativas até existir fórmula e ponto de skill.

> 18/12 · Preservar validação de movimento no servidor. Usar custos 5/7 com distância octil integral para garantir o alcance da rota do Helper dentro do orçamento de 380 nós.

> 18/12 · Publicar a pasta Effect completa para os mapas futuros. Carregar no navegador só os recursos necessários a cada uso.

> Separar Skill/skill.bmd (35 nomes antigos em 64 posições) de Local/skill.bmd e SkillList.xml. Manter arquivos homônimos OZJ/OZT em canais distintos. Conferir o conteúdo interno antes de associar efeitos.

> Importar toda a pasta Player, incluindo subpastas, em cada conversão. Manter a hierarquia e carregar as peças por demanda. Detectar variantes completas pelos cinco arquivos Class e pelo número da classe.

> Usar IGC.Server Suite-FULL-22.1.1.0 T2/Client/Cliente Test Season 22/Data/Local para exibição e Server/Files/Data para regras. Source/zClient somente para comparação. Não publicar conexão, XML bruto ou dados privados.

Registro de todas as decisões aprovadas e abordagens descartadas para que nenhum agente futuro reverta trabalho já validado.

---

## 1. Preferências do Proprietário (Preservar Sempre)

- **Nome oficial do projeto**: **Mu Mercedes** (não usar "MuSolo" e substituir referências visíveis antigas de "MuMercedao" gradualmente).
- **Idioma**: interface voltada para jogadores em **Português (BR)** (mantendo termos clássicos universais de MU como `SAFE ZONE`, `HP`, `MP`, `EXP`, `MU Helper`, `Account`/`Password` ou `OK`/`Cancel` onde faz sentido).
- **Autenticidade visual**: sempre priorizar modelos `.bmd`, cenários `World*`, texturas `.OZJ`/`.OZT` e dados XML oficiais do **IGCN Season 22**, em vez de assets genéricos ou inventados.
- **Progresso incremental validado**: trabalhar uma etapa por vez, testando no navegador e validando visualmente antes de avançar.
- **Expansão visual das classes**: as 10 classes adicionais podem ser disponibilizadas para identificação usando provisoriamente um dos 6 corpos S22 já existentes; o dono indicará o corpo correto depois. Esse rótulo não valida aparência, stats, skills ou progressão da classe.
- **Progressão atual do servidor**: teto de nível 2000, sem resets ativos por enquanto. Evoluções e skill trees devem seguir dados autoritativos do servidor S22.
- **Evoluções e árvore de skills**: nomes e sequência podem ser consultados na base local S21 como referência; requisitos, quests, recompensas e habilidades jogáveis só devem ser implementados após confronto com os arquivos S22 do servidor.
- **Cofre e itens**: inventário, equipamento, skills e eventuais dados de warehouse devem permanecer sob autoridade e persistência do servidor; não criar NPC/arte visual de cofre sem asset e configuração S22 correspondentes.
- **Preservação de dados na VPS**: nunca apagar `/opt/mu-mercedes-data/mu_web.db` sem pedido explícito do proprietário (contém personagens reais como `Cucas`).

---

## 2. Decisões Técnicas Aprovadas

| Área | Decisão | Motivo |
|---|---|---|
| **Base de Assets & Dados** | **IGCN Season 22.1.1.0** (`Cliente Test Season 22` + XMLs oficiais) | Curva clássica equilibrada e modelos/texturas oficiais mais completos |
| **Stack Frontend** | **Three.js r170 local + ES Modules** (sem Node/Webpack/Vite) | Zero dependência de build JS no Windows (Node.js não instalado na máquina do dono) e deploy trivial |
| **Stack Backend** | **Python 3.11 + FastAPI + Uvicorn + SQLite** | Simples, rápido de manter e roda com baixo consumo na VPS OCI (2 vCPU / 4 GB RAM) |
| **Cenário 3D de Login** | **`World95` / `Object95`** (Navio no Mar) + `Camera_Angle_Position.bmd` | É o cenário oficial S22 exato dos prints de referência |
| **Cenário 3D de Char Select** | **`World94` / `Object94`** (Floresta Roxa com Cachoeiras) + `Camera_Angle_Position.bmd` | É o cenário oficial S22 exato dos prints de referência |
| **Empunhadura de Espadas** | `bakeStaticBMD(..., { yUp: false })` + rotação **`E (-Y90)`** com ajuste local Z +90° na seção 0 | Revisão solicitada após a espada aparecer de lado. Validada com a Short Sword e o set Dragon |
| **Telhados de Construções** | Fade-out suave por cluster (`housewall05.bmd`, `housewall06.bmd`) | Comportamento fiel ao MU original ao entrar no Bar da Lumen e construções entráveis |
| **Proxy na VPS** | **Nginx** na porta 80 → `muweb` em `127.0.0.1:8090` | Substituiu um Caddy antigo que ocupava as portas 80/443 |
| **Referência de Shaders de Itens** | Seguir referência real do MU (`+3/+4` vermelho, `+5/+6` azul + botas `+5` correm, `+7..+15` chrome/glow, Excellent rainbow somado ao glow) usando `Chrome*`, `Shiny*`, `Rainbow00.OZJ` do S22 | Validado pelo proprietário; confirmar detalhes de `+11..+15` e auras antes de implementar |

---

## 3. Abordagens Descartadas (Não Repetir)

- **`MuSoloRZ` (servidor solo antigo)**: descartado como base principal porque tinha números muito customizados (espadas iniciais super fortes, bosses com 1M HP) e assets incompletos. Usado apenas como fonte opcional de ícones `.gif` em `ItemIcons`.
- **`World74` e `World75` como cenas de Login/CharSelect**: testados inicialmente, mas na Season 22 o cenário real do navio é **`World95`** e o da floresta roxa é **`World94`**. Pastas temporárias `object74`/`object75` foram removidas.
- **Usar `EncTerrain1.att` do cliente sem servidor**: substituído pelo `00_Lorencia.att` oficial do servidor IGCN para garantir 100% de precisão na colisão e Safe Zone.
- **Ajustar animações `player.bmd` agora**: adiado explicitamente pelo proprietário (*"ta vamos deixar a animaçao para depois"*).

- Validar lotes em produção sempre por https://mumercedes.duckdns.org/ e WSS do mesmo domínio. Versionar e preparar reversão antes de publicar.
