# Game Design — Mu Mercedes

## 1. Identidade e Objetivo

**Mu Mercedes** é um **MU Online Web 3D** pensado para jogar no navegador **solo ou com amigos**, combinando a fidelidade visual/mecânica do MU Online clássico (base Season 22 / IGCN) com a praticidade de jogos Idle através do **MU Helper**.

---

## 2. Fluxo de Telas (Referência Aprovada)

O proprietário forneceu 5 prints de referência definindo o estilo visual desejado (adaptado com a marca **Mu Mercedes** e textos em PT-BR):

1. **Loading Screen**: arte oficial Season 22 + barra de progresso inferior.
2. **Seleção de Servidor**: cenário 3D do **Navio no Mar (`World95`)**, logo metálico prata/dourado **Mu Mercedes**, botão vermelho do grupo (`Mu Mercedes`) conectado aos 3 canais (`Mu Mercedes-1 (PvP)`, `Mu Mercedes-2 (Idle · Non-PvP)`, `Mu Mercedes-3 (VIP · EXP 20x)`), painel **SERVER NEWS** à direita e barra inferior (`Menu`, aviso central, `Credit`).
3. **Login**: mesmo cenário 3D do navio + **SERVER NEWS**, caixa central limpa (`MU Online`, canal em dourado, `Account`, `Password`, `OK`, `Cancel` e link discreto para criar conta).
4. **Seleção de Personagem** *(a reconstruir na Etapa 2)*: cenário 3D da **Floresta Roxa com Cachoeiras (`World94`)**, personagem selecionado em destaque no pedestal central, lista de slots à direita, botões `Create` / `Menu` à esquerda e `Connect` / `Delete` à direita, e dica amarela rotativa embaixo.
5. **Criação de Personagem** *(a reconstruir na Etapa 3)*: câmera próxima (retrato/busto), lista vertical vermelha de classes à direita, tabela de atributos iniciais (`STR`, `AGI`, `STA`, `ENG`), campo de nome e descrição da classe embaixo.
6. **In-Game (Lorencia 3D)**: câmera isométrica clássica, fade-out automático dos telhados ao entrar em construções (ex.: Bar da Lumen), HUD inferior estilo Season 22 com globos de HP/MP (caveira/dragão), slots `Q W E R` e `1–5`, barras AG/SD/EXP e minimapa.

---

## 3. Mecânicas Implementadas

- **6 Classes Jogáveis**: Dark Wizard (`DW`), Dark Knight (`DK`), Fairy Elf (`ELF`), Magic Gladiator (`MG`), Dark Lord (`DL`) e Summoner (`SUM`), cada uma com corpo/set/arma inicial e skills próprias.
- **Combate & Fórmulas IGCN (`server/world.py`)**:
  - Cálculo de dano físico, dano mágico e defesa baseado no `CalcCharacter.lua` oficial do IGCN.
  - Curva clássica de EXP: `(Level + 9) * Level² * 10`, multiplicada por `MUWEB_EXP_RATE` (padrão `12x`).
  - Requisitos reais de atributos (`STR/AGI/VIT/ENE`) e classe lidos do `ItemList.xml` (653 itens).
- **Drops e Progressão**:
  - Drops por `DropLevel` de Zen, poções, equipamentos e Joias (`Bless`, `Soul`, `Life`) para aprimorar itens no inventário.
  - **Reset (`/reset`)**: a partir do nível `50` (`MUWEB_RESET_LEVEL`), concede `+120` pontos permanentes por Reset (`MUWEB_RESET_BONUS_POINTS`).
- **NPCs e Safe Zone de Lorencia**:
  - Colisão real e Safe Zone via `00_Lorencia.att` (`world1_att.bin`).
  - Lojas oficiais XML (`Lumen the Barmaid`, `Hanzo the Blacksmith`, `Pasi the Mage`) e buff gratuito do `Shadow Phantom Soldier` (`/buff`).
- **MU Helper (Auto-Hunt)**: tecla `H` liga/desliga caça automática, uso de skills, coleta de drops e consumo automático de poções.

---

## 4. Mecânicas Aprovadas para Próximas Etapas

- **Visual Oficial de Upgrade (`+0` a `+15`) + Excellent Rainbow + Botas `+5`**:
  - `+0` a `+2`: aparência padrão.
  - `+3` e `+4`: tonalidade vermelho escuro / bronze.
  - `+5` e `+6`: tonalidade azul escuro + **regra clássica: botas `+5` ou superior liberam corrida (`Run`) fora da Safe Zone**; abaixo de `+5` o personagem apenas anda (`Walk`).
  - `+7` a `+15`: brilho metálico/chrome progressivo (`Chrome01..09.OZJ`, `Shiny01..06.OZJ` já presentes no cliente S22).
  - **Itens Excellent**: camada **rainbow/iridescente** (`Rainbow00.OZJ`) **somada** ao glow do nível de upgrade (o brilho `+7..+15` não desaparece em itens Excellent).
  - **Aura de Full Set** (em níveis altos): esferas/anéis/aura ao redor do personagem. *(Detalhes exatos de `+11..+15` e auras a validar com o cliente real antes de codar.)*
- **Evolução Idle**: progresso offline real (cálculo de EXP/Zen/drops com navegador fechado), MU Helper configurável (filtros de coleta e rotação de skills), Chaos Machine, Party, Baú, Trade, Guilds e novos mapas 3D S22 (`Devias`, `Noria`, `Dungeon`, `Lost Tower`, etc.).
