# Inventário do ClientDLL da S22

Levantamento em IGCN/Source/zSources/ClientDLL. São 103 implementações e 96 cabeçalhos. Agrupamento por módulo com amostra automática de nomes de funções. A listagem não comprova paridade com a DLL instalada nem revisão manual de cada rotina.

## Comportamentos aproveitados

- CameraNew e Controller fornecem os ângulos, limites de zoom, passo de inclinação e atalhos. No Three.js a inclinação é uma elevação positiva limitada a 89,9° para evitar a singularidade vertical. O foco e a distância continuam calibrados para a projeção web. F6 alterna o controle livre e F7 restaura a vista.
- PathSystem fornece custos 5 e 7. A estimativa nativa de 75% esgotou o limite de 380 nós antes da saída de Lorencia. O servidor usa a distância octil integral com desempate pelo maior avanço. O servidor Python continua decidindo o caminho, a colisão e a zona segura.
- ExpToolTip, BuffToolTip e UIItemRender orientam as dicas baseadas em dados disponíveis. Sem bônus premium fictícios. ReconnectSystem inspira a retomada com token atual, três tentativas e sem guardar senhas nem reenviar comandos.

## Próximas verificações

Comparar matrizes das mãos e poses por classe em ModelAnimation e ModelTransform. Validar materiais e luz de MeshShading em Lorencia. Conferir metadados de ItemStaticOption antes de exibir bônus adicionais.

## Índice de módulos

Módulo | Arquivos | Área | Exemplos de funções
---|---|---|---
AntiHack | .cpp, .h | Infraestrutura nativa | —
BuffToolTip | .cpp, .h | Adaptado nesta versão | GCSetBonusRecv, GCLevelBonusRecv, GCPlayBonusRecv, GCGuildBonusRecv
CameraNew | .cpp, .h | Adaptado nesta versão | SetCamera3D, SetMapList, IsFreeCamera, SetFreeCamera
CharacterInfo | .cpp, .h | Modelos e personagens | SetMaxAttackSpeed, PatchOverrideDefense, SetDefenseValue, PatchNotAddMasterLevel
CharacterSelect | .cpp, .h | Modelos e personagens | SetDeleteMaxLevel, GetClassEnable, SetClassEnable, GCEnableCreationRecv
ClientModelRegistry | .cpp, .h | Modelos e personagens | Record, Find
Config | .cpp, .h | Infraestrutura nativa | —
Controller | .cpp, .h | Adaptado nesta versão | IsKeyDown, KeyboardProc, SetEnable, IsInRange
CustomJewels | .cpp, .h | Fora do escopo (Lua e Custom) | —
CustomMap | .cpp, .h | Fora do escopo (Lua e Custom) | —
CustomMonster | .cpp, .h | Fora do escopo (Lua e Custom) | —
CustomOptions | .cpp, .h | Fora do escopo (Lua e Custom) | —
CustomRank | .cpp, .h | Fora do escopo (Lua e Custom) | —
DailyReward | .cpp, .h | Eventos e interface | GetLangID, SetStatus
DecalRenderer | .cpp, .h | Renderização e desempenho | SetReduced, ClipRange, ClipFrustrumBounds, TestFrustrum2D
DllConsole | .cpp, .h | Infraestrutura nativa | —
dllmain | .cpp | Infraestrutura nativa | —
EncDec | .cpp, .h | Infraestrutura nativa | —
Engine | .cpp, .h | Infraestrutura nativa | —
EventManagerEx | .cpp, .h | Eventos e interface | SetBossBattleTime, PatchEventWindowMove, UpdateMusic, PlayMusic
ExpToolTip | .cpp, .h | Adaptado nesta versão | GCExpToolTipRecv, RenderTooltip, BuildTitle, GetPartyCount
ExtendedOption | .cpp, .h | Itens e comércio | GCExtendedOptionListRecv, AddLines, GetSlotKey, GetItemKey
FlagSystem | .cpp, .h | Eventos e interface | SetTradeEnable, UpdateTradeButton, OnLuaCall, GetFlagModel
FontRenderer | .cpp, .h | Eventos e interface | CheckFont, LoadFace, Clear, IsFaceUsable
FontWatch | .cpp, .h | Eventos e interface | WatchThread, OnGlyph, Watch, Report
FrameLimiter | .cpp, .h | Renderização e desempenho | UpdateFrame, Wait
GameProtocol | .cpp, .h | Infraestrutura nativa | —
GensExt | .cpp, .h | Eventos e interface | SetBattleZoneData, GCBattleZoneDataRecv, IsBattleZoneMap, IsCurrentBattleZoneMap
GrassRenderer | .cpp, .h | Renderização e desempenho | PrepareGrass, GetTextureScale, HashPosition, BuildQuad
HookManager | .cpp, .h | Infraestrutura nativa | —
IGCDashboard | .cpp, .h | Eventos e interface | Start, Cleanup, Worker, Publish
ItemBankMng | .cpp, .h | Itens e comércio | Clear, Set, ReadColor, GetCommission
ItemExt | .cpp, .h | Itens e comércio | GCItemPriceRecv, ApplyPriceRate, ClearTables, GetOptionBits
ItemSellSystem | .cpp, .h | Itens e comércio | Load, SetSellPriceText, SetBuyPriceText, CheckItemPrice
ItemStaticOption | .cpp, .h | Itens e comércio | ApplyHPRecoveryRate, BuildTooltipText, GetTooltipText, Load
LangExtension | .cpp, .h | Eventos e interface | SetCodePagePatches, GetCharset, ConvertChar, IgnoreCodePageReplacement
Language | .cpp, .h | Eventos e interface | Load, Clear, ReadFile, LoadTemplate
LuaConsole | .cpp, .h | Fora do escopo (Lua e Custom) | —
LuaEvent | .cpp, .h | Fora do escopo (Lua e Custom) | —
LuaGameBindings | .cpp | Fora do escopo (Lua e Custom) | —
LuaGameDrawing | .cpp | Fora do escopo (Lua e Custom) | —
LuaGameEffects | .cpp | Fora do escopo (Lua e Custom) | —
LuaGameMonster | .cpp | Fora do escopo (Lua e Custom) | —
LuaGameProperties | .cpp | Fora do escopo (Lua e Custom) | —
LuaGameScript | .cpp, .h | Fora do escopo (Lua e Custom) | —
LuaGameWorld | .cpp | Fora do escopo (Lua e Custom) | —
LuaInput | .cpp, .h | Fora do escopo (Lua e Custom) | —
LuaManager | .cpp, .h | Fora do escopo (Lua e Custom) | —
LuaNet | .cpp, .h | Fora do escopo (Lua e Custom) | —
LuaUIBindings | .cpp | Fora do escopo (Lua e Custom) | —
LuaUIButton | .cpp, .h | Fora do escopo (Lua e Custom) | —
LuaUIControl | .cpp, .h | Fora do escopo (Lua e Custom) | —
LuaUIDrawing | .cpp | Fora do escopo (Lua e Custom) | —
LuaUIGameInvoke | .cpp | Fora do escopo (Lua e Custom) | —
LuaUIGameWindow | .cpp | Fora do escopo (Lua e Custom) | —
LuaUIImage | .cpp, .h | Fora do escopo (Lua e Custom) | —
LuaUILabel | .cpp, .h | Fora do escopo (Lua e Custom) | —
LuaUIManager | .cpp, .h | Fora do escopo (Lua e Custom) | —
LuaUIModelBindings | .cpp | Fora do escopo (Lua e Custom) | —
LuaUIModelView | .cpp, .h | Fora do escopo (Lua e Custom) | —
LuaUIPanelBindings | .cpp | Fora do escopo (Lua e Custom) | —
LuaUIScrollPanel | .cpp, .h | Fora do escopo (Lua e Custom) | —
LuaUITextInput | .cpp, .h | Fora do escopo (Lua e Custom) | —
LuaUIUtilityBindings | .cpp | Fora do escopo (Lua e Custom) | —
LuaUIWindow | .cpp, .h | Fora do escopo (Lua e Custom) | —
MainGame | .h | Infraestrutura nativa | —
MainGFx | .h | Infraestrutura nativa | —
MainModel | .h | Modelos e personagens | —
MainPatch | .cpp, .h | Infraestrutura nativa | —
MapAttrExt | .cpp, .h | Mapas | GCMapAttrRecv, SetMapAttr, GetMapAttr, IsSkipped
MapEffects | .cpp, .h | Renderização e desempenho | AddTerrainLight, RenderTerrainLights, PlaySound, UpdateSounds
MapFog | .cpp, .h | Renderização e desempenho | Update, OverrideInfo, Load, SetEnable
MathOptimizer | .cpp, .h | Renderização e desempenho | VectorRotate, VectorTransform, R_ConcatTransforms, AngleMatrix
MeshBuffer | .cpp, .h | Renderização e desempenho | GetProcedure, HasLargeAddressSpace, CreateStorage, PrepareVertices
MeshGeometry | .cpp, .h | Renderização e desempenho | BuildChrome, BuildTextured, BuildVertices
MeshLayout | .cpp, .h | Renderização e desempenho | ReadInteger, GetNotEqualTarget, HasTextureAddition, HasHideSkinRead
MeshRenderer | .cpp, .h | Renderização e desempenho | GetRenderPath, RenderMesh, SetColor, SetChromeState
MeshShading | .cpp, .h | Renderização e desempenho | BuildChrome, UpdateLight
ModelAnimation | .cpp, .h | Modelos e personagens | QuaternionSlerp, QuaternionMatrix, Animation, TransformPosition
ModelLookup | .cpp, .h | Modelos e personagens | GetModelData
ModelTransform | .cpp, .h | Modelos e personagens | PrepareBoneColumns, Transform
ModelView | .cpp, .h | Modelos e personagens | Acquire, IsReady, IsMonsterType, ClearCharacter
MuCrypto | .cpp, .h | Infraestrutura nativa | —
MuLua | .cpp, .h | Fora do escopo (Lua e Custom) | —
NewUIBase | .h | Eventos e interface | —
NewUIManager | .cpp, .h | Eventos e interface | GetKeyEventOrder, IsVisible, IsEnabled, IsDragging
PathSystem | .cpp, .h | Adaptado nesta versão | SetEnabled, ClearCache, GCPathRecv, GCStateRecv
protocol | .h | Infraestrutura nativa | —
ProtocolParse | .cpp, .h | Infraestrutura nativa | —
RankBar | .cpp, .h | Eventos e interface | Clear, GCRankViewportRecv, FrameTick, Add
ReconnectSystem | .cpp, .h | Adaptado nesta versão | ThreadProc, ConnectSocket, Connect, GiveSocket
resource | .h | Infraestrutura nativa | —
ServerInfo | .cpp, .h | Infraestrutura nativa | —
ServerListDisplay | .cpp, .h | Infraestrutura nativa | —
SessionCryptor | .cpp, .h | Infraestrutura nativa | —
ShadowRenderer | .cpp, .h | Renderização e desempenho | SetDisabled, FrameTick, Begin, End
SpecialShop | .cpp, .h | Itens e comércio | GCItemListRecv, GCItemIdRecv, GCPointRecv, ParseSlots
SpriteRenderer | .cpp, .h | Renderização e desempenho | CreateSprite, DeleteSprite, DeleteSprites, ReleaseSlot
stdafx | .cpp, .h | Infraestrutura nativa | —
targetver | .h | Infraestrutura nativa | —
UIAddStats | .cpp, .h | Eventos e interface | AddStatRow, AddRowButton, GetFieldValue, AddPoints
UICommandWindow | .cpp, .h | Eventos e interface | AddCommand, Render, RenderFrame, RenderButtons
UIDailyReward | .cpp, .h | Eventos e interface | AddInfoLine, ClearInfo, Render, Update
UIElement | .cpp, .h | Eventos e interface | SetPosition, SetSize, OnClick, IsMouseOver
UIItemBank | .cpp, .h | Itens e comércio | Render, Update, InitLayout, CreateButtons
UIItemRender | .cpp, .h | Adaptado nesta versão | ReleaseItem, AddWindowCallback, HideTooltip, FrameTick
UIRankingPanelV2 | .cpp, .h | Eventos e interface | AddTab, Render, RenderFrame, RenderButtons
UIRender | .cpp, .h | Eventos e interface | IsFinite, CanTruncateToInt, ToScreenX, ToScreenY
ViewportExt | .cpp, .h | Modelos e personagens | Add, Remove, SetFlag, GCViewportPlayerRecv
WindowProc | .cpp, .h | Infraestrutura nativa | —
