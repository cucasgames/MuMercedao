import { skillIcon } from './engine/SkillAssets.js?v=3';
import { bindGuide, addLocalLines, reference } from './localGuide.js?v=5';
import * as THREE from '../vendor/three.module.js';
import { LorenciaTerrain, TERRAIN_SIZE } from './engine/TerrainBuilder.js?v=16';
import { EntityManager } from './engine/EntityManager.js?v=26';
import { AudioManager } from './engine/AudioManager.js?v=12';
import { CharSelectStage } from './engine/CharSelectStage.js?v=20';

const PLAY_CAMERA_YAW = Math.PI / 4;
// CameraNew.cpp. Keep native zoom units separate from the web projection.
const PLAY_CAMERA_PITCH = 48.5;
const PLAY_CAMERA_ZOOM = 39;
const PLAY_CAMERA_RADIUS = 1830;
const PLAY_CAMERA_FOCUS_HEIGHT = -52;

const POTION_KEYS = {
    hp: ['14:3', '14:2', '14:1', '14:0'],
    mp: ['14:6', '14:5', '14:4'],
};
const HUD_SKILL_SLOTS = 5;
const CHAT_HIDE_DELAY_MS = 5000;
const CHAT_RECENT_MS = 6500;

const $ = (id) => document.getElementById(id);

class MuWebClient {
    constructor() {
        this.audio = new AudioManager();
        this.gameDb = null;
        this.terrain = null;
        this.loginTerrain = null;
        this.entities = null;
        this.charStage = null;
        this.selectedStageChar = null;
        this.accountChars = [];

        // Three.js core
        this.scene = null;
        this.camera = null;
        this.renderer = null;
        this.raycaster = new THREE.Raycaster();
        this.camZoom = PLAY_CAMERA_ZOOM;
        this.camPitch = PLAY_CAMERA_PITCH;
        this.camKeys = new Set();
        this.freeCamera = true;
        this.camYaw = PLAY_CAMERA_YAW;
        this.cameraNeedsSnap = true;
        this.isOrbiting = false;
        this.lastMouseX = 0;

        // Auth & Session
        this.authMode = 'login';
        this.selectedServer = 'Mu Mercedes-1 (PvP)';
        this.token = localStorage.getItem('muweb_token') || '';
        this.username = localStorage.getItem('muweb_user') || '';
        this.selectedClassId = 1; // Dark Knight default
        this.ws = null;
        this.selfChar = null;
        this.selectedMonsterId = null;
        this.currentShopId = null;
        this.lastPlayers = [];
        this.lastMonsters = [];
        this.minimapBg = null;
        this.chatHideTimer = null;

        this.bindUI();
        this.boot();
    }

    async boot() {
        this.refreshServerStatus();
        this.initThree();
        $('labels-layer').classList.add('hidden');
        await this.loadLoginScene();
        $('loading-overlay').classList.add('hidden');

        // Pre-fill saved username and show authentic Stage 2: Server Select
        if (this.username && $('auth-user')) {
            $('auth-user').value = this.username;
        }
        $('auth-screen').classList.remove('hidden');
        this.showAuthStage('servers');
    }

    showAuthStage(stage) {
        const isLoginScene = (stage === 'servers' || stage === 'login');
        $('auth-screen').classList.toggle('stage-chars', stage === 'chars');
        $('server-select-box').classList.toggle('hidden', stage !== 'servers');
        $('login-box').classList.toggle('hidden', stage !== 'login');
        $('char-select-box').classList.toggle('hidden', stage !== 'chars');
        $('mu-logo-header').classList.toggle('hidden', stage === 'chars');
        $('server-news-panel')?.classList.toggle('hidden', !isLoginScene);
        if (this.loginTerrain) this.loginTerrain.rootGroup.visible = isLoginScene;
        if (this.terrain) this.terrain.rootGroup.visible = false;
        if (isLoginScene) {
            this.scene.background = new THREE.Color(0x161c34);
            this.scene.fog = new THREE.FogExp2(0x1b2242, 0.000045);
        }
        if (stage !== 'chars' && this.charStage?.active) {
            this.charStage.hide();
            $('char-create-modal')?.classList.add('hidden');
        }
    }

    initThree() {
        const canvas = $('game-canvas');
        this.scene = new THREE.Scene();
        this.scene.background = new THREE.Color(0x11151d);
        this.scene.fog = new THREE.FogExp2(0x131822, 0.00013);

        this.camera = new THREE.PerspectiveCamera(38, window.innerWidth / window.innerHeight, 25, 22000);

        this.renderer = new THREE.WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' });
        this.renderer.setSize(window.innerWidth, window.innerHeight);
        this.renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
        this.renderer.outputColorSpace = THREE.SRGBColorSpace;

        // Warm medieval MU lighting
        const ambient = new THREE.AmbientLight(0xeef2ff, 0.72);
        this.scene.add(ambient);

        const hemi = new THREE.HemisphereLight(0xffeec8, 0x4a4236, 1.15);
        this.scene.add(hemi);

        const sun = new THREE.DirectionalLight(0xfff4dc, 1.45);
        sun.position.set(14000, 18000, 12000);
        this.scene.add(sun);

        const fill = new THREE.DirectionalLight(0x6b88cc, 0.45);
        fill.position.set(-8000, 9000, -10000);
        this.scene.add(fill);

        window.addEventListener('resize', () => {
            this.camera.aspect = window.innerWidth / window.innerHeight;
            this.camera.updateProjectionMatrix();
            this.renderer.setSize(window.innerWidth, window.innerHeight);
        });

        this.bindCanvasInput(canvas);

        // Start render loop
        let last = performance.now();
        const animate = (now) => {
            requestAnimationFrame(animate);
            if (document.hidden) { last = now; return; }
            const dt = Math.min(0.05, (now - last) / 1000);
            last = now;
            const sec = now * 0.001;
            if (this.charStage?.active) {
                this.charStage.update(dt, sec, this.camera);
            } else {
                if (this.loginTerrain?.rootGroup.visible) {
                    this.loginTerrain.update(sec, null, dt);
                }
                const focusPos = (this.selfChar && this.entities)
                    ? this.entities.players.get(this.selfChar.id)?.root.position || null
                    : null;
                if (this.terrain?.rootGroup.visible) this.terrain.update(sec, focusPos, dt);
                if (this.entities && this.terrain?.rootGroup.visible) {
                    this.entities.update(dt, this.selectedMonsterId);
                }
                this.updateCamera(sec, dt);
                if (this.entities && this.terrain?.rootGroup.visible) {
                    this.camera.updateMatrixWorld();
                    this.entities.projectLabels(this.camera, this.camZoom);
                }
            }
            this.renderer.render(this.scene, this.camera);
        };
        requestAnimationFrame(animate);
    }

    async refreshServerStatus() {
        try {
            const status = await this.getAssetJson('/api/status');
            $('server-status-pill').textContent = `Mu Mercedes Season 22 · ${status.online} jogador(es) online · EXP ${status.rates.exp}x`;
            $('srv-load-1').style.width = `${Math.min(100, Math.max(12, 12 + status.online * 8))}%`;
            $('srv-online-1').textContent = `${status.online} On`;
        } catch {
            $('server-status-pill').textContent = 'Servidor offline no momento';
        }
    }

    async getAssetJson(url) {
        const response = await fetch(url);
        if (!response.ok) throw new Error(`HTTP ${response.status} · ${url}`);
        return response.json();
    }

    showLoading(pct, message) {
        $('loading-overlay').classList.remove('hidden');
        $('loading-bar-fill').style.width = `${pct}%`;
        $('loading-status').textContent = message;
    }

    async loadLoginScene() {
        this.showLoading(10, 'Carregando o navio do login...');
        try {
            const data = await this.getAssetJson('assets/maps/login/terrain.json');
            const terrain = new LorenciaTerrain(data);
            await terrain.buildMesh();
            await terrain.loadObjects((done, total) => {
                this.showLoading(20 + Math.round(80 * done / Math.max(1, total)), 'Montando o navio do login...');
            });
            this.loginTerrain = terrain;
            this.scene.add(terrain.rootGroup);
        } catch (error) {
            console.warn('Cenário de login indisponível:', error);
        }
    }

    async prepareCharacterSelect() {
        const local = reference(this,'local').catch(() => null);
        this.gameDb ??= await this.getAssetJson('assets/data/game_db.json?v=12');
        const seasonSkills = await this.getAssetJson('assets/data/skills_s22.json?v=1').catch(() => ({}));
        for (const [id, skill] of Object.entries(seasonSkills)) {
            if (!this.gameDb.skills[id]) this.gameDb.skills[id] = skill;
        }
        this.localData = await local;
        if (this.localData) {
            for (const category of ['items','skills']) {
                for (const [id,row] of Object.entries(this.localData[category])) {
                    if (this.gameDb[category][id] && row.name) this.gameDb[category][id].name = row.name;
                }
            }
        }
        const entities = new EntityManager(this.scene, null, this.gameDb, $('labels-layer'));
        await entities.loadCharacterAssets();
        this.entities = entities;
        this.charStage = new CharSelectStage(
            this.scene,
            entities,
            this.gameDb,
            $('cs-labels-layer'),
            (character) => this.onSelectStageChar(character),
            (id) => this.enterWorld(id),
        );
        this.renderClassGrid();
    }

    async loadLorenciaWorld() {
        if (this.terrain) return;
        this.showLoading(10, 'Carregando Lorencia...');
        const data = await this.getAssetJson('assets/maps/world1/terrain.json?v=2');
        const terrain = new LorenciaTerrain(data);
        await terrain.buildMesh();
        await terrain.loadObjects((done, total) => {
            const progress = 25 + Math.round(65 * done / Math.max(1, total));
            this.showLoading(progress, `Montando Lorencia (${done}/${total})...`);
        });
        this.showLoading(90, 'Carregando NPCs e monstros...');
        await this.entities.loadWorldAssets(terrain);
        terrain.rootGroup.visible = false;
        this.scene.add(terrain.rootGroup);
        this.terrain = terrain;
    }

    resetCamera() {
        this.camKeys.clear();
        this.isOrbiting = false;
        this.camYaw = PLAY_CAMERA_YAW;
        this.camPitch = PLAY_CAMERA_PITCH;
        this.camZoom = PLAY_CAMERA_ZOOM;
        this.cameraNeedsSnap = true;
    }

    updateCamera(t, dt = 1 / 60) {
        let focus = null;
        if (this.selfChar && this.entities) {
            const selfEnt = this.entities.players.get(this.selfChar.id);
            if (selfEnt) focus = selfEnt.root.position;
        }
        if (!focus) {
            if (this.loginTerrain?.rootGroup.visible) {
                // Season 22 Ship-at-Sea Login Camera (World95 Camera_Angle_Position.bmd)
                const cfg = this.loginTerrain.data.cameraConfig || {};
                const hp = cfg['HERO POSITION'] || {};
                const cp = cfg['CAMERA POSITION'] || {};
                const swayX = Math.sin(t * 0.42) * 28;
                const swayY = Math.cos(t * 0.65) * 12;
                const tx = (hp['Position X'] ?? 21979) - 2100;
                const ty = (hp['Position Z'] ?? 178.5) + 520;
                const tz = 25600 - ((hp['Position Y'] ?? 10078) + 2200);
                const cx = (cp['Position X'] ?? 24475.8) - 420 + swayX;
                const cy = (cp['Position Z'] ?? 1834.5) - 240 + swayY;
                const cz = 25600 - ((cp['Position Y'] ?? 7581.6) + 280);
                this.camera.position.set(cx, cy, cz);
                this.camera.lookAt(tx, ty, tz);
                return;
            }
            if (!this.terrain?.rootGroup.visible) return;
            // Fallback Lorencia orbit
            const center = this.terrain.tileToWorld(133, 128, 70);
            const ang = t * 0.14;
            this.camera.position.set(center.x + Math.sin(ang) * 1400, center.y + 920, center.z + Math.cos(ang) * 1400);
            this.camera.lookAt(center);
            return;
        }

        const tilt = Number(this.camKeys.has('PageDown')) - Number(this.camKeys.has('PageUp'));
        this.camPitch = THREE.MathUtils.clamp(this.camPitch + tilt * dt * .242 / .012, 30, 89.9);
        const pitch = THREE.MathUtils.degToRad(this.camPitch);
        const radius = PLAY_CAMERA_RADIUS * this.camZoom / PLAY_CAMERA_ZOOM;
        const distance = radius * Math.cos(pitch);
        const targetHeight = focus.y + PLAY_CAMERA_FOCUS_HEIGHT;
        const offset = new THREE.Vector3(
            focus.x + Math.sin(this.camYaw) * distance,
            targetHeight + radius * Math.sin(pitch),
            focus.z + Math.cos(this.camYaw) * distance,
        );
        this.camera.position.lerp(offset, this.cameraNeedsSnap ? 1 : 1 - Math.pow(.82, dt * 60));
        this.cameraNeedsSnap = false;
        this.camera.lookAt(focus.x, targetHeight, focus.z);
    }

    // ---------------- Canvas Input ----------------

    bindCanvasInput(canvas) {
        canvas.addEventListener('contextmenu', e => e.preventDefault());

        canvas.addEventListener('wheel', (e) => {
            if (!this.selfChar || !this.freeCamera || e.ctrlKey) return;
            this.camZoom = THREE.MathUtils.clamp(this.camZoom + Math.sign(e.deltaY) * 1.15, 21.2, 70.65);
        }, { passive: true });

        canvas.addEventListener('dblclick', (e) => {
            if (!this.charStage?.active || this.charStage.previewMode) return;
            const rect = canvas.getBoundingClientRect();
            const ndc = new THREE.Vector2(
                ((e.clientX - rect.left) / rect.width) * 2 - 1,
                -((e.clientY - rect.top) / rect.height) * 2 + 1,
            );
            this.raycaster.setFromCamera(ndc, this.camera);
            this.charStage.handleCanvasClick(this.raycaster, true);
        });

        canvas.addEventListener('mousedown', (e) => {
            // Handle 3D click on Character Select heroes!
            if (this.charStage?.active && !this.charStage.previewMode && e.button === 0) {
                const rect = canvas.getBoundingClientRect();
                const ndc = new THREE.Vector2(
                    ((e.clientX - rect.left) / rect.width) * 2 - 1,
                    -((e.clientY - rect.top) / rect.height) * 2 + 1,
                );
                this.raycaster.setFromCamera(ndc, this.camera);
                if (this.charStage.handleCanvasClick(this.raycaster, false)) {
                    this.audio.play('click', 0.4);
                }
                return;
            }
            if (!this.selfChar || !this.ws || this.ws.readyState !== 1) return;
            this.audio.startBgm();

            if (this.freeCamera && (e.button === 2 || e.button === 1)) {
                this.isOrbiting = true;
                this.lastMouseX = e.clientX;
                return;
            }
            if (e.button !== 0) return;

            const rect = canvas.getBoundingClientRect();
            const ndc = new THREE.Vector2(
                ((e.clientX - rect.left) / rect.width) * 2 - 1,
                -((e.clientY - rect.top) / rect.height) * 2 + 1,
            );
            this.raycaster.setFromCamera(ndc, this.camera);

            // 1. Check monsters, NPCs, drops
            const hits = this.raycaster.intersectObjects(this.entities.getPickables(), false);
            if (hits.length > 0) {
                const ud = hits[0].object.userData;
                if (ud.kind === 'monster') {
                    this.selectedMonsterId = ud.id;
                    this.send({ type: 'attack', monsterId: ud.id });
                    return;
                }
                if (ud.kind === 'npc') {
                    this.onClickNpc(ud.npc);
                    return;
                }
                if (ud.kind === 'drop') {
                    this.send({ type: 'pickup', dropId: ud.id });
                    return;
                }
            }

            // 2. Otherwise click-to-move on terrain
            if (this.terrain?.mesh) {
                const thits = this.raycaster.intersectObject(this.terrain.mesh, false);
                if (thits.length > 0) {
                    const pt = thits[0].point;
                    const tile = this.terrain.worldToTile(pt.x, pt.z);
                    this.selectedMonsterId = null;
                    this.entities.showMoveMarker(tile.x, tile.y);
                    this.send({ type: 'move', x: tile.x, y: tile.y });
                }
            }
        });

        window.addEventListener('mousemove', (e) => {
            if (!this.isOrbiting) return;
            const dx = e.clientX - this.lastMouseX;
            this.lastMouseX = e.clientX;
            this.camYaw -= dx * 0.0065;
        });
        window.addEventListener('mouseup', () => { this.isOrbiting = false; });
    }

    onClickNpc(npc) {
        this.audio.play('click', 0.4);
        if (npc.role === 'shop' && npc.shopId) {
            this.selectedMonsterId = null;
            this.send({ type: 'shop_open', shopId: npc.shopId });
        } else {
            this.send({ type: 'npc_interact', npcId: npc.id });
        }
    }

    // ---------------- Auth & Character Select ----------------

    togglePanel(panel) {
        const target = $('win-' + panel);
        if (target.classList.contains('hidden') && window.innerWidth < 560) {
            $(panel === 'inv' ? 'win-stats' : 'win-inv').classList.add('hidden');
        }
        $('ring-choice').classList.add('hidden');
        target.classList.toggle('hidden');
        if (!target.classList.contains('hidden')) this.updateLiveBars();
    }

    bindUI() {
        bindGuide(this);
        const tip = document.createElement('div');
        tip.id = 'item-tooltip';
        tip.className = 'item-tooltip hidden';
        document.body.append(tip);
        for (const name of ['pointerdown', 'keydown', 'scroll'])
            document.addEventListener(name, () => tip.classList.add('hidden'), true);
        // Stage 2: Server Group & Channel Selection (real MU flow!)
        $('btn-srv-group')?.addEventListener('click', () => {
            this.audio.play('click', 0.4);
            this.audio.playBgm('login');
            $('srv-channels-list').classList.toggle('hidden');
        });

        document.querySelectorAll('.mu-srv-row').forEach(btn => {
            btn.addEventListener('click', () => {
                this.audio.play('click', 0.45);
                this.audio.playBgm('login');
                this.selectedServer = btn.dataset.server || 'Mu Mercedes-1 (PvP)';
                $('login-server-name').textContent = `[${this.selectedServer}]`;
                $('auth-error').textContent = '';
                this.authMode = 'login';
                this._syncAuthModeUI();
                this.showAuthStage('login');
                setTimeout(() => ($('auth-user').value ? $('auth-pass') : $('auth-user')).focus(), 60);
            });
        });

        $('btn-back-servers')?.addEventListener('click', () => {
            this.audio.play('click', 0.4);
            this.showAuthStage('servers');
        });

        $('btn-login-menu')?.addEventListener('click', () => {
            this.audio.play('click', 0.35);
            this.audio.toggleMute();
        });

        $('btn-login-credits')?.addEventListener('click', () => {
            this.audio.play('click', 0.35);
            $('server-status-pill').textContent = 'Mu Mercedes Web 3D · IGCN Season 22.1.1.0 · Three.js + Python Multiplayer';
        });

        // Stage 3: Clean Login Box mode toggle (Entrar / Criar conta)
        $('btn-toggle-register')?.addEventListener('click', () => {
            this.audio.play('click', 0.35);
            this.authMode = (this.authMode === 'login') ? 'register' : 'login';
            this._syncAuthModeUI();
            $('auth-error').textContent = '';
        });

        $('auth-form').addEventListener('submit', async (e) => {
            e.preventDefault();
            this.audio.play('click', 0.4);
            $('auth-error').textContent = '';
            const username = $('auth-user').value.trim();
            const password = $('auth-pass').value;
            const endpoint = this.authMode === 'login' ? '/api/login' : '/api/register';
            try {
                const res = await fetch(endpoint, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ username, password }),
                });
                const data = await res.json();
                if (!res.ok) throw new Error(data.detail || 'Erro na autenticação');
                this.token = data.token;
                this.username = data.username;
                localStorage.setItem('muweb_token', this.token);
                localStorage.setItem('muweb_user', this.username);
                if (!await this.loadCharacterSelect()) {
                    throw new Error('A seleção de personagens não carregou. Tente entrar novamente.');
                }
            } catch (err) {
                $('auth-error').textContent = err.message;
            }
        });

        $('btn-logout').addEventListener('click', () => {
            this.audio.play('click', 0.4);
            localStorage.removeItem('muweb_token');
            this.token = '';
            this.showAuthStage('servers');
        });

        $('btn-cs-connect')?.addEventListener('click', () => {
            if (!this.selectedStageChar) return;
            this.enterWorld(this.selectedStageChar.id);
        });

        $('btn-cs-create')?.addEventListener('click', () => {
            this.audio.play('click', 0.4);
            $('create-error').textContent = '';
            $('new-char-name').value = '';
            $('char-create-modal').classList.remove('hidden');
            $('cs-slots').classList.add('hidden');
            $('cs-empty-hint').classList.add('hidden');
            this.previewClass(this.gameDb.classes[this.selectedClassId]);
            setTimeout(() => $('new-char-name').focus(), 60);
        });

        $('btn-cancel-create')?.addEventListener('click', () => {
            this.audio.play('click', 0.35);
            $('char-create-modal').classList.add('hidden');
            this.charStage?.exitCreatePreview();
            $('cs-slots').classList.remove('hidden');
            if (!this.accountChars.length) $('cs-empty-hint').classList.remove('hidden');
        });

        $('btn-cs-delete')?.addEventListener('click', async () => {
            if (!this.selectedStageChar) return;
            const target = this.selectedStageChar;
            if (!confirm(`Tem certeza que deseja deletar o personagem "${target.name}" (Lv.${target.level})?`)) return;
            this.audio.play('click', 0.4);
            try {
                const res = await fetch('/api/characters/delete', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ token: this.token, charId: target.id }),
                });
                const data = await res.json();
                if (!res.ok) throw new Error(data.detail || 'Erro ao deletar');
                await this.loadCharacterSelect();
            } catch (err) {
                alert(err.message);
            }
        });

        $('create-char-form').addEventListener('submit', async (e) => {
            e.preventDefault();
            this.audio.play('click', 0.4);
            $('create-error').textContent = '';
            const name = $('new-char-name').value.trim();
            try {
                const res = await fetch('/api/characters/create', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ token: this.token, name, classId: this.selectedClassId }),
                });
                const data = await res.json();
                if (!res.ok) throw new Error(data.detail || 'Erro ao criar personagem');
                $('new-char-name').value = '';
                $('char-create-modal').classList.add('hidden');
                this.charStage?.exitCreatePreview();
                await this.loadCharacterSelect(data.character?.id);
            } catch (err) {
                $('create-error').textContent = err.message;
            }
        });

        // HUD controls
        const range = $('helper-range');
        for (let n=1;n<=8;n++) range.add(new Option(String(n),String(n)));
        $('helper-settings').onclick = () => {
            const c = this.selfChar;
            if (!c) return;
            const field = $('helper-skill');
            field.replaceChildren(new Option('Skill ativa','0'));
            for (const id of c.skills || []) {
                const skill = this.gameDb.skills[id];
                if (skill && !skill.heal && skill.classes.includes(c.classId))
                    field.add(new Option(skill.name,String(id)));
            }
            field.value = String(c.helperSkill || 0);
            range.value = String(c.helperRange || 8);
            $('helper-pick').checked = c.autoPick;
            $('helper-pot').checked = c.autoPot;
            $('win-helper').classList.toggle('hidden');
        };
        $('helper-save').onclick = () => {
            this.send({type:'helper_save', range:Number(range.value), skill:Number($('helper-skill').value),
                pick:$('helper-pick').checked, pot:$('helper-pot').checked});
            $('win-helper').classList.add('hidden');
        };
        $('btn-autohunt').addEventListener('click', () => {
            this.audio.play('click', 0.35);
            this.send({ type: 'toggle_autohunt' });
        });
        $('warp-select').addEventListener('change', (e) => {
            const v = e.target.value;
            if (v) {
                this.send({ type: 'warp', dest: v });
                e.target.value = '';
            }
        });
        $('btn-audio').addEventListener('click', () => {
            const muted = this.audio.toggleMute();
            $('btn-audio').textContent = muted ? '🔇' : '🔊';
        });
        $('btn-minimap').addEventListener('click', () => this.toggleMinimap());
        $('btn-switch-char').addEventListener('click', () => this.disconnectToCharSelect());

        $('btn-open-stats').addEventListener('click', () => this.togglePanel('stats'));
        $('btn-open-inv').addEventListener('click', () => this.togglePanel('inv'));
        this.bindTip($('exp-meter'), group => {
            const c = this.selfChar;
            if (!c) return;
            const fmt = n => n.toLocaleString('pt-BR');
            group(['Nível ' + c.level], '#ffd600');
            group(c.expNext ? [fmt(c.exp)+' / '+fmt(c.expNext)+' EXP',
                'Faltam '+fmt(Math.max(0,c.expNext-c.exp))+' EXP'] : ['Nível máximo']);
        });
        this.bindTip($('btn-buff-quick'), group => {
            group(['Shadow Phantom Soldier'], '#ffd600');
            group([this.selfChar?.buffSec ? 'Bônus de ataque e defesa ativo' : 'Aproxime-se do NPC para receber o bônus']);
        });
        $('btn-buff-quick').addEventListener('click', () => this.send({ type: 'npc_interact', npcId: 257 }));
        $('btn-open-skills')?.addEventListener('click', () => {
            this.renderLearnedSkills();
            this.send({ type: 'skills_open' });
            $('win-skills').classList.remove('hidden');
        });
        $('btn-pot-hp').addEventListener('click', () => this.drinkPotion('hp'));
        $('btn-pot-mp').addEventListener('click', () => this.drinkPotion('mp'));
        document.querySelectorAll('.win-close').forEach(btn => {
            btn.addEventListener('click', () => {
                if (btn.dataset.close === 'win-shop') this.send({ type: 'shop_close' });
                if (btn.dataset.close === 'win-vault') this.send({ type: 'vault_close' });
                $(btn.dataset.close).classList.add('hidden');
            });
        });

        $('chat-form').addEventListener('submit', (e) => {
            e.preventDefault();
            const inp = $('chat-input');
            const text = inp.value.trim();
            if (text) {
                this.send({ type: 'chat', text });
                inp.value = '';
            }
            this.setChatOpen(false);
        });

        const chat = $('chat-panel');
        chat.addEventListener('keydown', (event) => {
            if (event.key !== 'Escape' || event.isComposing) return;
            event.preventDefault();
            event.stopPropagation();
            this.setChatOpen(false);
        });
        chat.addEventListener('focusin', () => this.clearChatHideTimer());
        chat.addEventListener('focusout', (event) => {
            if (chat.classList.contains('hidden') || chat.contains(event.relatedTarget)) return;
            this.clearChatHideTimer();
            this.chatHideTimer = window.setTimeout(() => this.setChatOpen(false), CHAT_HIDE_DELAY_MS);
        });

        // Minimap click-to-walk
        $('minimap-canvas').addEventListener('click', (e) => {
            if (!this.selfChar) return;
            const rect = e.target.getBoundingClientRect();
            const tx = Math.floor(((e.clientX - rect.left) / rect.width) * 256);
            const ty = Math.floor((1 - (e.clientY - rect.top) / rect.height) * 256);
            this.selectedMonsterId = null;
            this.send({ type: 'move', x: tx, y: ty });
            this.entities?.showMoveMarker(tx, ty);
        });

        window.addEventListener('keyup', e => this.camKeys.delete(e.key));
        const stopOrbit = () => { this.camKeys.clear(); this.isOrbiting = false; };
        window.addEventListener('blur', stopOrbit);
        document.addEventListener('focusin', stopOrbit);
        // Keyboard shortcuts
        window.addEventListener('keydown', (e) => {
            if (!this.selfChar || document.activeElement?.tagName === 'INPUT') return;
            if (e.target?.closest?.('select,textarea,[contenteditable="true"]')) return;
            const k = e.key.toLowerCase();
            if (k === 'f6' || k === 'f7') {
                e.preventDefault();
                if (e.repeat) return;
                if (k === 'f7') this.resetCamera();
                else {
                    this.freeCamera = !this.freeCamera;
                    stopOrbit();
                    this.showToast(this.freeCamera ? 'Câmera livre' : 'Câmera travada');
                }
                return;
            }
            if (this.freeCamera && ['PageUp','PageDown'].includes(e.key)) {
                e.preventDefault();
                this.camKeys.add(e.key);
                return;
            }
            if (k === 'c') this.togglePanel('stats');
            else if (k === 'i' || k === 'v') this.togglePanel('inv');
            else if (k === 'k') { this.renderLearnedSkills(); this.send({ type: 'skills_open' }); $('win-skills').classList.remove('hidden'); }
            else if (k === 'h') this.send({ type: 'toggle_autohunt' });
            else if (k === 'q') this.drinkPotion('hp');
            else if (k === 'w') this.drinkPotion('mp');
            else if (k === 'tab') { e.preventDefault(); this.toggleMinimap(); }
            else if (k === 'enter' && !e.isComposing) { e.preventDefault(); this.setChatOpen(true); }
            else if (k >= '1' && k <= String(HUD_SKILL_SLOTS)) {
                const idx = parseInt(k, 10) - 1;
                const sid = this.selfChar.skillSlots?.[idx] || 0;
                if (sid) this.selectSkill(sid);
            } else if (k === 'escape') {
                $('win-guide').classList.add('hidden');
                $('win-helper').classList.add('hidden');
                $('win-skills').classList.add('hidden');
                if (!$('win-vault').classList.contains('hidden')) this.send({type:'vault_close'});
                $('win-stats').classList.add('hidden');
                $('win-inv').classList.add('hidden');
                if (this.currentShopId) this.send({ type: 'shop_close' });
                $('win-shop').classList.add('hidden');
            }
        });
    }

    previewClass(cls) {
        const panel = $('class-preview');
        panel.replaceChildren();
        for (const body of cls.appearanceStages || [cls.body]) {
            const btn = document.createElement('button');
            btn.type = 'button';
            btn.textContent = body === cls.body ? 'Base' : Math.floor(body / 100) + 'ª classe';
            btn.setAttribute('aria-pressed', String(body === cls.body));
            btn.onclick = () => {
                for (const item of panel.children) item.setAttribute('aria-pressed', String(item === btn));
                this.charStage.showCreatePreview(cls.id, body);
            };
            panel.append(btn);
        }
        this.charStage.showCreatePreview(cls.id);
    }

    renderClassGrid() {
        const grid = $('class-grid');
        grid.innerHTML = '';
        const available = Object.values(this.gameDb.classes);
        $('class-create-count').textContent = `${available.length} classes · a criação começa na forma base`;
        for (const cls of available) {
            const div = document.createElement('div');
            div.className = `class-opt ${cls.id === this.selectedClassId ? 'selected' : ''}`;
            div.innerHTML = `<strong>${cls.name}</strong><small>${cls.short}${cls.prototype ? ' · Em teste' : ''}</small>`;
            div.title = cls.desc;
            div.addEventListener('click', () => {
                this.audio.play('click', 0.35);
                this.selectedClassId = cls.id;
                grid.querySelectorAll('.class-opt').forEach(el => el.classList.remove('selected'));
                div.classList.add('selected');
                if ($('class-desc')) $('class-desc').textContent = cls.desc || '';
                if (this.charStage?.previewMode) {
                    this.previewClass(cls);
                }
            });
            grid.appendChild(div);
        }
        const curCls = this.gameDb.classes[String(this.selectedClassId)];
        if ($('class-desc') && curCls) $('class-desc').textContent = curCls.desc || '';
    }

    onSelectStageChar(ch) {
        this.selectedStageChar = ch;
        for (const slot of $('cs-slots').children) {
            const selected = !!ch && slot.dataset.characterId === String(ch.id);
            slot.classList.toggle('selected', selected);
            slot.setAttribute('aria-pressed', String(selected));
        }
        const connectBtn = $('btn-cs-connect');
        const deleteBtn = $('btn-cs-delete');
        const info = $('cs-selected-info');
        if (!ch) {
            if (connectBtn) connectBtn.disabled = true;
            if (deleteBtn) deleteBtn.disabled = true;
            if (info) info.textContent = 'Nenhum personagem selecionado · Clique em Create';
            return;
        }
        if (connectBtn) connectBtn.disabled = false;
        if (deleteBtn) deleteBtn.disabled = false;
        const cls = this.gameDb.classes[String(ch.classId)] || { name: 'Hero' };
        if (info) {
            info.textContent = `${ch.name} · ${cls.name} · Lv.${ch.level} · STR ${ch.str} · AGI ${ch.agi} · VIT ${ch.vit} · ENE ${ch.ene} · ${(ch.zen || 0).toLocaleString()} Zen`;
        }
    }

    async loadCharacterSelect(focusCharId = null) {
        try {
            const token = this.token;
            const data = await this.getAssetJson(`/api/characters?token=${encodeURIComponent(token)}`);
            if (!this.charStage) {
                this.showLoading(15, 'Carregando os modelos de personagens...');
                this.characterLoad ??= this.prepareCharacterSelect().finally(() => {
                    this.characterLoad = null;
                });
                await this.characterLoad;
            }
            if (token !== this.token) return false;
            this.accountChars = data.characters || [];
            $('account-welcome').textContent = data.account.username;
            $('cs-empty-hint').classList.toggle('hidden', this.accountChars.length > 0);
            const maxCharacters = data.maxCharacters ?? 5;
            const slots = $('cs-slots');
            slots.classList.remove('hidden');
            slots.replaceChildren();
            $('btn-cs-create').disabled = true;
            this.onSelectStageChar(null);
            for (let index = 0; index < maxCharacters; index++) {
                const character = this.accountChars[index];
                const slot = document.createElement('button');
                slot.type = 'button';
                slot.className = 'class-opt';
                slot.disabled = true;
                slot.textContent = character?.name ?? `Slot ${index + 1} · Vazio`;
                if (character) {
                    const meta = document.createElement('small');
                    const className = this.gameDb.classes[String(character.classId)]?.name ?? '';
                    meta.textContent = `${className} · Nv. ${character.level}`;
                    slot.append(meta);
                    slot.dataset.characterId = character.id;
                    slot.onclick = () => this.charStage.selectChar(character.id);
                    slot.ondblclick = () => this.enterWorld(character.id);
                }
                slots.append(slot);
            }
            $('char-create-modal').classList.add('hidden');

            this.showAuthStage('chars');
            if (this.charStage) {
                if (focusCharId) this.charStage.selectedCharId = focusCharId;
                await this.charStage.show(this.accountChars);
                if (token !== this.token) return false;
                for (const slot of slots.children) slot.disabled = !slot.dataset.characterId;
                $('btn-cs-create').disabled = this.accountChars.length >= maxCharacters;
            }
            return true;
        } catch (error) {
            console.warn('Seleção de personagens indisponível:', error);
            return false;
        } finally {
            $('loading-overlay').classList.add('hidden');
        }
    }

    // ---------------- WebSocket Gameplay ----------------

    _syncAuthModeUI() {
        const isReg = this.authMode === 'register';
        if ($('login-box-title')) $('login-box-title').textContent = isReg ? 'Criar Conta — Mu Mercedes' : 'MU Online';
        if ($('auth-submit')) $('auth-submit').textContent = isReg ? 'Criar' : 'OK';
        if ($('btn-toggle-register')) {
            $('btn-toggle-register').textContent = isReg
                ? 'Já tenho conta · Voltar ao Login'
                : 'Não tem conta? Criar conta';
        }
    }

    async enterWorld(charId) {
        if (this.enteringWorld || this.ws) return;
        this.enteringWorld = true;
        $('cs-load-error').textContent = '';
        const token = this.token;
        try {
            await this.loadLorenciaWorld();
            if (token === this.token) this.connectWorld(charId);
        } catch (error) {
            console.warn('Lorencia indisponível:', error);
            $('cs-load-error').textContent = 'Lorencia não carregou. Tente conectar novamente.';
        } finally {
            this.enteringWorld = false;
            $('loading-overlay').classList.add('hidden');
        }
    }

    connectWorld(charId, attempt = 0) {
        this.setMinimapVisible(false);
        if (!attempt) {
            this.resetCamera();
            this.audio.play('click', 0.45);
        } else this.cameraNeedsSnap = true;
        const proto = location.protocol === 'https:' ? 'wss:' : 'ws:';
        const url = `${proto}//${location.host}/ws?token=${encodeURIComponent(this.token)}&charId=${charId}`;
        const socket = new WebSocket(url);
        this.ws = socket;
        this.resuming = attempt > 0;

        socket.onopen = () => {
            if (this.ws !== socket) return;
            this.audio.playBgm('lorencia');
            this.charStage?.hide();
            if (this.loginTerrain) this.loginTerrain.rootGroup.visible = false;
            this.terrain.rootGroup.visible = true;
            this.scene.background = new THREE.Color(0x11151d);
            this.scene.fog = new THREE.FogExp2(0x131822, 0.00013);
            $('auth-screen').classList.add('hidden');
            $('hud').classList.remove('hidden');
            $('labels-layer').classList.remove('hidden');
        };

        socket.onmessage = (evt) => {
            if (this.ws !== socket) return;
            const msg = JSON.parse(evt.data);
            if (attempt && msg.type === 'self_update') {
                attempt = 0;
                this.resuming = false;
                this.showToast('Conexão restabelecida');
            }
            this.onServerMessage(msg);
        };

        socket.onclose = event => {
            if (this.ws !== socket) return;
            this.ws = null;
            if (this.selfChar && [1006,1011,1012,1013].includes(event.code) && attempt < 3) {
                const token = this.token;
                this.selectedMonsterId = null;
                this.currentShopId = null;
                for (const panel of ['shop','vault','inv','skills','stats','helper']) $('win-'+panel).classList.add('hidden');
                this.showToast('Reconectando… ' + (attempt+1) + '/3');
                this.reconnectTimer = setTimeout(() => {
                    if (!this.ws && token === this.token && this.selfChar?.id === charId)
                        this.connectWorld(charId, attempt + 1);
                }, 1500 * 2 ** attempt);
                return;
            }
            if (this.selfChar || this.terrain.rootGroup.visible) this.disconnectToCharSelect();
            $('cs-load-error').textContent = 'Conexão encerrada. Tente conectar novamente.';
        };
    }

    disconnectToCharSelect() {
        clearTimeout(this.reconnectTimer);
        this.resuming = false;
        this.resetCamera();
        $('item-tooltip').classList.add('hidden');
        this.setMinimapVisible(false);
        this.setChatOpen(false);
        $('chat-input').value = '';
        $('chat-recent').replaceChildren();
        this.selfChar = null;
        if (this.ws) {
            this.ws.close();
            this.ws = null;
        }
        $('hud').classList.add('hidden');
        $('labels-layer').classList.add('hidden');
        $('win-stats').classList.add('hidden');
        $('win-inv').classList.add('hidden');
        $('win-guide').classList.add('hidden');
        $('win-helper').classList.add('hidden');
        $('win-skills').classList.add('hidden');
        $('win-vault').classList.add('hidden');
        $('win-shop').classList.add('hidden');
        this.currentShopId = null;
        $('auth-screen').classList.remove('hidden');
        this.loadCharacterSelect();
    }

    send(payload) {
        if (['move','attack','warp','pickup','toggle_autohunt','shop_open','vault_close'].includes(payload.type))
            $('win-vault').classList.add('hidden');
        if (!this.resuming && this.ws && this.ws.readyState === 1) {
            this.ws.send(JSON.stringify(payload));
        }
    }

    onServerMessage(msg) {
        if (msg.type === 'self_update') {
            this.sellPrices = msg.sellPrices || {};
            this.selfChar = msg.char;
            if (msg.toast) this.showToast(msg.toast);
            if (msg.sfx) this.audio.play(msg.sfx, 0.45);
            this.renderFullHud();
            if (!$('win-vault').classList.contains('hidden')) this.renderVault();
            return;
        }

        if (msg.type === 'skills_data') {
            if (this.selfChar) {
                this.selfChar.skills = msg.skills || this.selfChar.skills || [];
                this.selfChar.skillSlots = msg.skillSlots || [];
            }
            this.renderLearnedSkills();
            this.renderSkillBar();
            if (msg.toast) this.showToast(msg.toast);
            return;
        }

        if (msg.type === 'vault_data') {
            if (this.selfChar) {
                this.selfChar.inventory = msg.inventory || [];
                this.selfChar.warehouse = msg.warehouse || [];
            }
            this.sellPrices = msg.sellPrices || {};
            this.renderSkillBar();
            this.renderVault();
            $('win-vault').classList.remove('hidden');
            this.renderInventoryWindow();
            return;
        }

        if (msg.type === 'toast') {
            this.showToast(msg.text);
            return;
        }

        if (msg.type === 'state') {
            this.lastPlayers = msg.players || [];
            this.lastMonsters = msg.monsters || [];
            const selfSnap = this.selfChar ? this.lastPlayers.find(p => p.id === this.selfChar.id) : null;
            if (selfSnap && this.selfChar) {
                Object.assign(this.selfChar, {
                    x: selfSnap.x, y: selfSnap.y, hp: selfSnap.hp, maxHp: selfSnap.maxHp,
                    mp: selfSnap.mp, maxMp: selfSnap.maxMp, exp: selfSnap.exp, expNext: selfSnap.expNext,
                    ag: selfSnap.ag, maxAg: selfSnap.maxAg, sd: selfSnap.sd, maxSd: selfSnap.maxSd,
                    level: selfSnap.level, resets: selfSnap.resets, zen: selfSnap.zen,
                    physical:selfSnap.physical, magical:selfSnap.magical, defense:selfSnap.defense,
                    dmgMin:selfSnap.dmgMin, dmgMax:selfSnap.dmgMax,
                    points: selfSnap.points, buffSec: selfSnap.buffSec, autoHunt: selfSnap.autoHunt,
                });
                this.updateLiveBars();
                if (selfSnap.shopId !== this.currentShopId) {
                    this.currentShopId = selfSnap.shopId;
                    if (selfSnap.shopId) this.openShop(selfSnap.shopId);
                    else $('win-shop').classList.add('hidden');
                }
            }
            if (this.entities && this.selfChar) {
                this.entities.syncPlayers(this.lastPlayers, this.selfChar.id);
                this.entities.syncMonsters(this.lastMonsters, this.selfChar.x, this.selfChar.y);
                this.entities.syncDrops(msg.drops || [], this.selfChar.x, this.selfChar.y);
            }
            $('hud-online').textContent = `👥 ${this.lastPlayers.length} Online`;
            this.drawMinimap();
            return;
        }

        if (msg.type === 'combat_fx') {
            this.entities?.handleCombatFx(msg, this.audio);
            return;
        }

        if (msg.type === 'chat') {
            this.appendChat(msg);
            if (msg.charId && !msg.system) {
                this.entities?.addSpeechBubble(msg.charId, msg.text);
            }
            return;
        }

        if (msg.type === 'autohunt_state') {
            if (this.selfChar) {
                this.selfChar.autoHunt = msg.enabled;
                this.updateHelperButton();
                this.showToast(msg.enabled ? '⚡ MU Helper ativado' : 'MU Helper desativado');
            }
            return;
        }

        if (msg.type === 'toast') {
            this.showToast(msg.text);
        }
    }

    // ---------------- HUD Rendering ----------------

    updateLiveBars() {
        const c = this.selfChar;
        if (!c) return;
        if (!$('win-stats').classList.contains('hidden')) {
            $('stat-phys').textContent = c.physical?.join(' ~ ') ?? '—';
            $('stat-magic').textContent = c.magical?.join(' ~ ') ?? '—';
            $('stat-dmg').textContent = [c.dmgMin,c.dmgMax].join(' - ');
            $('stat-def').textContent = c.defense;
            $('stat-hp').textContent = c.hp + '/' + c.maxHp;
            $('stat-mp').textContent = c.mp + '/' + c.maxMp;
            $('stat-level').textContent = c.level;
            $('stat-ag').textContent = c.ag + '/' + c.maxAg;
            $('stat-sd').textContent = c.sd + '/' + c.maxSd;
            $('stat-cd').textContent = c.atkCd?.toFixed(2).replace('.', ',') + ' s';
            $('stat-points').textContent = c.points;
        }
        if (!$('win-inv').classList.contains('hidden')) $('inv-zen').textContent = c.zen.toLocaleString('pt-BR');
        const hpPct = Math.max(0, Math.min(100, (c.hp / Math.max(1, c.maxHp)) * 100));
        const mpPct = Math.max(0, Math.min(100, (c.mp / Math.max(1, c.maxMp)) * 100));
        const expPct = c.expNext === 0 ? 100 : THREE.MathUtils.clamp(c.exp * 100 / Math.max(1,c.expNext || 100), 0, 100);

        for (const [kind, value, max, percent] of [
            ['hp', c.hp, c.maxHp, hpPct],
            ['mp', c.mp, c.maxMp, mpPct],
        ]) {
            $(`${kind}-fill`).style.setProperty('--vital-fill', `${percent}%`);
            $(`${kind}-text`).textContent = `${value}/${max}`;
            const meter = $(`${kind}-meter`);
            meter.setAttribute('aria-valuemax', max);
            meter.setAttribute('aria-valuenow', value);
        }
        this.updateSecondaryMeter('sd', c.sd, c.maxSd);
        this.updateSecondaryMeter('ag', c.ag, c.maxAg);
        const remaining = Math.max(0, Math.floor(c.buffSec || 0));
        const clock = Math.floor(remaining / 60) + ':' + String(remaining % 60).padStart(2,'0');
        const buff = $('btn-buff-quick');
        const caption = remaining ? clock : '/buff';
        if (buff.textContent !== caption) {
            buff.textContent = caption;
            buff.setAttribute('aria-label', remaining ? 'Shadow Phantom · ' + clock : 'Receber buff Shadow Phantom');
        }
        $('exp-fill').style.width = `${expPct}%`;
        $('exp-meter').setAttribute('aria-valuenow', expPct.toFixed(1));
        $('exp-text').textContent = `Lv.${c.level} · EXP ${expPct.toFixed(1)}%`;

        const tx = Math.round(c.x), ty = Math.round(c.y);
        $('hud-coords').textContent = `(${tx}, ${ty})`;
        const safe = this.terrain?.isSafeZone(tx, ty);
        const zEl = $('hud-zone');
        zEl.textContent = safe ? 'SAFE ZONE' : 'ÁREA DE CAÇA';
        zEl.className = safe ? 'badge-safe' : 'badge-safe danger';

        for (const button of $('skill-bar').children) {
            const skill = this.gameDb.skills[button.dataset.skillId];
            if (skill) {
                button.classList.toggle('no-resource', c.mp < skill.mp || (c.ag ?? Infinity) < (skill.ag ?? 0));
            }
        }

        $('points-dot').classList.toggle('hidden', !(c.points > 0));
        this.updateHelperButton();
    }

    updateSecondaryMeter(kind, current, max) {
        const meter = $(`${kind}-meter`);
        const available = Number.isFinite(current) && Number.isFinite(max) && max > 0;
        meter.hidden = !available;
        if (!available) return;
        $(`${kind}-fill`).style.width = `${100 * current / max}%`;
        $(`${kind}-text`).textContent = `${kind.toUpperCase()} ${current}/${max}`;
        meter.setAttribute('aria-valuenow', current);
        meter.setAttribute('aria-valuemax', max);
    }

    updateHelperButton() {
        const on = !!this.selfChar?.autoHunt;
        $('btn-autohunt').classList.toggle('active', on);
        $('autohunt-label').textContent = on ? 'ON' : 'OFF';
    }

    renderFullHud() {
        $('item-tooltip').classList.add('hidden');
        this.updateLiveBars();
        this.renderSkillBar();
        this.renderStatsWindow();
        this.renderInventoryWindow();
        if (this.currentShopId && !$('win-shop').classList.contains('hidden')) {
            this.renderShopSellList();
        }
    }

    renderSkillBar() {
        const c = this.selfChar;
        if (!c) return;
        for (const [kind, keys] of Object.entries(POTION_KEYS)) {
            const items = (c.inventory || []).filter(item => keys.includes(item.key));
            const count = items.reduce((sum, item) => sum + (item.qty || 1), 0);
            $(`pot-${kind}-count`).textContent = count;
            const nextKey = keys.find(key => items.some(item => item.key === key));
            const icon = $(`pot-${kind}-icon`);
            const iconUrl = nextKey ? `assets/icons/${nextKey.replace(':', '/')}.gif` : '';
            icon.classList.toggle('hidden', !iconUrl);
            if (iconUrl && icon.getAttribute('src') !== iconUrl) icon.src = iconUrl;
            $(`btn-pot-${kind}`).disabled = !count;
        }

        const bar = $('skill-bar');
        // Preserva o foco e evita reconstruir a barra em snapshots sem mudanças.
        const visibleSkills = (c.skillSlots?.length === HUD_SKILL_SLOTS
            ? c.skillSlots : [...(c.skills || []).slice(0, HUD_SKILL_SLOTS), ...Array(HUD_SKILL_SLOTS).fill(0)]).slice(0, HUD_SKILL_SLOTS);
        const signature = JSON.stringify([visibleSkills, c.activeSkillId]);
        if (bar.dataset.skills === signature) return;
        const focusedSlot = Array.from(bar.children).indexOf(document.activeElement);
        bar.replaceChildren();
        for (let index = 0; index < HUD_SKILL_SLOTS; index++) {
            const sid = visibleSkills[index];
            const skill = sid ? this.gameDb.skills[String(sid)] : null;
            const key = document.createElement('span');
            key.className = 'sk-key';
            key.textContent = index + 1;
            const button = document.createElement('button');
            button.type = 'button';
            button.className = 'skill-btn';
            button.disabled = !skill;
            button.append(key);
            if (skill) {
                const name = document.createElement('span');
                name.className = 'sk-name';
                name.textContent = skill.name;
                button.append(skillIcon(skill) || name);
                const active = c.activeSkillId === sid;
                button.classList.toggle('active', active);
                button.setAttribute('aria-pressed', String(active));
                button.dataset.skillId = sid;
                button.classList.toggle('no-resource', c.mp < skill.mp || (c.ag ?? Infinity) < (skill.ag ?? 0));
                const agCost = skill.ag ? ` · ${skill.ag} AG` : '';
                button.title = `${index + 1} · ${skill.name} · ${skill.mp} MP${agCost}`;
                this.bindSkillTip(button,skill);
                button.addEventListener('click', () => this.selectSkill(sid));
            } else {
                button.title = `${index + 1} · Slot de habilidade vazio`;
                button.setAttribute('aria-label', button.title);
            }
            bar.appendChild(button);
        }
        bar.dataset.skills = signature;
        if (focusedSlot >= 0) bar.children[focusedSlot]?.focus({ preventScroll: true });
    }

    selectSkill(sid) {
        if (!this.selfChar) return;
        this.send({ type: 'set_skill', skillId: sid });
    }

    renderLearnedSkills() {
        if (!this.selfChar || !this.gameDb) return;
        const list = $('skill-learned-list');
        const slots = $('skill-slot-picker');
        if (!list || !slots) return;
        list.replaceChildren();
        slots.replaceChildren();
        for (const sid of this.selfChar.skills || []) {
            const skill = this.gameDb.skills[String(sid)];
            if (!skill) continue;
            const button = document.createElement('button');
            button.type = 'button';
            button.className = 'learned-skill';
            button.draggable = true;
            button.dataset.skillId = sid;
            const text = document.createElement('span');
            text.textContent = `${skill.name} · ${skill.mp} MP`;
            const icon = skillIcon(skill);
            if (icon) button.append(icon);
            button.append(text);
            this.bindSkillTip(button,skill);
            button.addEventListener('dragstart', e => e.dataTransfer.setData('text/mu-skill-id', String(sid)));
            button.addEventListener('click', () => this.assignSkill(sid, 0));
            list.append(button);
        }
        const current = this.selfChar.skillSlots?.length === HUD_SKILL_SLOTS
            ? this.selfChar.skillSlots : [...(this.selfChar.skills || []).slice(0, HUD_SKILL_SLOTS), ...Array(HUD_SKILL_SLOTS).fill(0)];
        const usedSkills = new Set();
        for (let index = 0; index < HUD_SKILL_SLOTS; index++) {
            const button = document.createElement('button');
            button.type = 'button';
            button.className = 'skill-slot-choice';
            const skill = current[index] && !usedSkills.has(current[index]) ? this.gameDb.skills[String(current[index])] : null;
            if (skill) usedSkills.add(current[index]);
            button.textContent = `${index + 1} · ${skill?.name || 'Vazio'}`;
            const slotIcon = skillIcon(skill);
            if (slotIcon) button.prepend(slotIcon);
            button.addEventListener('dragover', e => e.preventDefault());
            button.addEventListener('drop', e => {
                e.preventDefault();
                const sid = Number(e.dataTransfer.getData('text/mu-skill-id'));
                if (sid) this.assignSkill(sid, index);
            });
            button.addEventListener('click', () => this.assignSkill(current[index] || (this.selfChar.skills || [])[0], index));
            slots.append(button);
        }
    }

    assignSkill(skillId, preferredSlot = 0) {
        if (!skillId) return;
        const current = this.selfChar.skillSlots?.length === HUD_SKILL_SLOTS
            ? [...this.selfChar.skillSlots] : [...(this.selfChar.skills || []).slice(0, HUD_SKILL_SLOTS), ...Array(HUD_SKILL_SLOTS).fill(0)];
        const previous = current.indexOf(skillId);
        if (previous >= 0 && previous !== preferredSlot) current[previous] = current[preferredSlot] || 0;
        current[preferredSlot] = skillId;
        this.send({ type: 'skill_slots', slots: current });
        if (!$('win-skills').classList.contains('hidden')) $('win-skills').classList.add('hidden');
    }

    renderVault() {
        const makeGrid = (elementId, items, action) => {
            const grid = $(elementId);
            if (!grid) return;
            grid.replaceChildren();
            for (const item of items || []) {
                const idef = this.gameDb.items[item.key];
                if (!idef) continue;
                const button = document.createElement('button');
                button.type = 'button';
                button.className = 'inv-item';
                button.textContent = `${idef.name}${item.qty > 1 ? ` ×${item.qty}` : ''}`;
                this.bindItemTooltip(button, idef, item);
                button.addEventListener('click', () => this.send({ type: action, uid: item.uid }));
                grid.append(button);
            }
        };
        makeGrid('vault-inventory', this.selfChar?.inventory, 'vault_store');
        makeGrid('vault-items', this.selfChar?.warehouse, 'vault_withdraw');
    }

    drinkPotion(kind) {
        if (!this.selfChar) return;
        const keys = POTION_KEYS[kind];
        for (const k of keys) {
            const found = (this.selfChar.inventory || []).find(it => it.key === k);
            if (found) {
                this.send({ type: 'use_item', uid: found.uid });
                return;
            }
        }
        this.showToast(kind === 'hp' ? 'Sem poções de HP! Compre na Lumen.' : 'Sem poções de MP! Compre na Lumen.');
    }

    renderStatsWindow() {
        const c = this.selfChar;
        if (!c) return;
        const cls = this.gameDb.classes[String(c.classId)] || { name: 'Hero' };
        $('stat-name').textContent = c.name;
        $('stat-class').textContent = cls.name;
        $('stat-level').textContent = c.level;
        $('stat-points').textContent = c.points;
        $('stat-dmg').textContent = `${c.dmgMin || 0} - ${c.dmgMax || 0}`;
        $('stat-def').textContent = c.defense || 0;
        $('stat-phys').textContent = c.physical?.join(' ~ ') ?? '—';
        $('stat-magic').textContent = c.magical?.join(' ~ ') ?? '—';
        $('stat-speed').textContent = c.baseSpeed ?? '—';
        $('stat-cast').textContent = c.baseCastSpeed ?? '—';
        $('stat-hp').textContent = `${c.hp}/${c.maxHp}`;
        $('stat-mp').textContent = `${c.mp}/${c.maxMp}`;

        const rows = $('stat-rows');
        rows.innerHTML = '';
        const defs = [
            ['str', 'Força (STR)'],
            ['agi', 'Agilidade (AGI)'],
            ['vit', 'Vitalidade (VIT)'],
            ['ene', 'Energia (ENE)'],
            ['cmd', 'Comando (CMD)'],
        ];
        for (const [key, label] of defs) {
            const row = document.createElement('div');
            row.className = 'stat-row';
            row.innerHTML = `
                <span>${label}: <strong>${c[key]}</strong></span>
                <div class="stat-add-group">
                    <button class="btn-stat" data-s="${key}" data-a="1" ${c.points < 1 ? 'disabled' : ''}>+1</button>
                    <button class="btn-stat" data-s="${key}" data-a="5" ${c.points < 5 ? 'disabled' : ''}>+5</button>
                    <button class="btn-stat" data-s="${key}" data-a="25" ${c.points < 25 ? 'disabled' : ''}>+25</button>
                </div>
            `;
            row.querySelectorAll('.btn-stat').forEach(b => {
                b.addEventListener('click', () => {
                    this.send({ type: 'add_stat', stat: b.dataset.s, amount: parseInt(b.dataset.a, 10) });
                });
            });
            rows.appendChild(row);
        }
    }

    renderInventoryWindow() {
        if (!$('win-inv').classList.contains('hidden')) $('item-tooltip').classList.add('hidden');
        const c = this.selfChar;
        if (!c) return;
        $('inv-zen').textContent = (c.zen || 0).toLocaleString();

        const slots = [
            ['helper', 'Auxiliar'], ['pendant', 'Pingente'],
            ['ring1', 'Anel esquerdo'], ['ring2', 'Anel direito'],
            ['weapon', 'Arma'], ['shield', 'Escudo'], ['helm', 'Elmo'], ['armor', 'Armadura'],
            ['pants', 'Calça'], ['gloves', 'Luva'], ['boots', 'Bota'], ['wing', 'Asa'],
        ];
        const choice = $('ring-choice');
        choice.classList.add('hidden');
        const eqGrid = $('equip-grid');
        eqGrid.innerHTML = '';
        for (const [slot, label] of slots) {
            const eq = c.equipment?.[slot];
            const idef = eq ? this.gameDb.items[eq.key] : null;
            const div = document.createElement('div');
            div.className = 'eq-slot';
            div.style.gridArea = slot;
            const sprite = slot.startsWith('ring') ? 'ring' : slot;
            div.dataset.sprite = sprite;
            div.style.backgroundImage = 'url(assets/ui/panels/' + sprite + '.png)';
            div.title = label;
            if (eq && idef) {
                const lvl = eq.level ? ` +${eq.level}` : '';
                div.innerHTML = idef.icon ? `<img src="${idef.icon}" alt="${idef.name}">` : idef.name;
                div.title = `${idef.name}${lvl} (Clique para desequipar)`;
                this.bindItemTooltip(div, idef, eq);
                div.addEventListener('click', () => this.send({ type: 'unequip', slot }));
            }
            eqGrid.appendChild(div);
        }

        const invGrid = $('inv-grid');
        invGrid.innerHTML = '';
        for (const it of c.inventory || []) {
            const idef = this.gameDb.items[it.key];
            if (!idef) continue;
            const isJewel = ['14:13', '14:14', '14:16'].includes(it.key);
            const lvl = it.level ? ` +${it.level}` : '';
            const div = document.createElement('div');
            div.style.gridColumn = 'span ' + Math.min(8, Math.max(1, idef.w || 1));
            div.style.gridRow = 'span ' + Math.max(1, idef.h || 1);
            div.className = `inv-item ${isJewel ? 'jewel' : ''}`;
            div.innerHTML = `
                ${(it.qty || 1) > 1 ? `<span class="inv-qty">x${it.qty}</span>` : ''}
                ${idef.icon ? `<img src="${idef.icon}" alt="${idef.name}${lvl}">` : `<span class="inv-nm">${idef.name}</span>`}
            `;
            const learnedSkill = this.gameDb.skills[String(idef.learnSkill)];
            div.title = learnedSkill
                ? `Aprender ${learnedSkill.name} · Nv. ${learnedSkill.reqLvl} · ${learnedSkill.reqEne} de Energia`
                : idef.desc || `${idef.name}${lvl} · Dano ${idef.dmgMin}-${idef.dmgMax} · Def ${idef.defense}`;
            this.bindItemTooltip(div, idef, it);
            div.addEventListener('click', () => {
                choice.classList.add('hidden');
                const use = targetSlot => this.send({ type: 'use_item', uid: it.uid, targetSlot });
                if (idef.slot !== 'ring' || !c.equipment.ring1 || !c.equipment.ring2) {
                    use();
                    return;
                }
                choice.replaceChildren('Substituir por ' + idef.name + '?');
                for (const [target, side] of [['ring1', 'Esquerda'], ['ring2', 'Direita'], [null, 'Cancelar']]) {
                    const button = document.createElement('button');
                    button.className = 'btn-stat';
                    button.textContent = target ? side + ' · ' + this.gameDb.items[c.equipment[target].key].name : side;
                    button.onclick = () => {
                        choice.classList.add('hidden');
                        if (target) use(target);
                    };
                    choice.appendChild(button);
                }
                choice.classList.remove('hidden');
            });
            invGrid.appendChild(div);
        }
    }

    openShop(shopId) {
        const shop = this.gameDb.shops[shopId];
        if (!shop) return;
        this.currentShopId = shopId;
        $('shop-title').textContent = `🛒 ${shop.name}`;
        const list = $('shop-items');
        list.innerHTML = '';
        list.style.gridTemplateColumns = `repeat(8, minmax(0, 1fr))`;
        const inventoryPanel = $('win-inv');
        inventoryPanel.classList.remove('hidden');
        this.renderInventoryWindow();
        const inventoryItems = $('shop-sell-list');
        inventoryItems.replaceChildren();
        for (const [index, offer] of shop.offers.entries()) {
            const key = offer.key;
            const idef = this.gameDb.items[key];
            if (!idef) continue;
            const row = document.createElement('div');
            row.className = 'shop-row';
            const name = idef.name + (offer.level ? ' +' + offer.level : '');
            const detail = [offer.skill ? 'Skill' : '', offer.durability ? 'Dur. ' + offer.durability : ''].filter(Boolean).join(' · ');
            row.title = [name, detail].filter(Boolean).join(' · ');
            const iw = Math.max(1, Math.min(2, idef.w || 1));
            const ih = Math.max(1, Math.min(3, idef.h || 1));
            row.style.gridColumn = `span ${iw}`;
            row.style.gridRow = `span ${ih}`;
            this.bindItemTooltip(row, idef, { ...offer, level: offer.level || 0 }, true);
            row.innerHTML = `
                ${idef.icon ? `<img src="${idef.icon}" alt="">` : ''}
                <div class="shop-info">
                    <div class="sn">${name}</div>
                    ${detail ? `<small>${detail}</small>` : ''}
                    <div class="sp">${idef.price.toLocaleString()} Zen</div>
                </div>
            `;
            row.addEventListener('click', () => {
                this.send({ type: 'shop_buy', shopId, offer: index });
            });
            list.appendChild(row);
        }
        this.renderShopSellList();
        $('win-shop').classList.remove('hidden');
    }

    bindSkillTip(button, skill) {
        this.bindTip(button, group => {
            const row = this.localData?.skills[skill.id];
            group([skill.name], '#ffd600');
            group([row?.description]);
            group([skill.mp + ' MP' + (skill.ag ? ' · ' + skill.ag + ' AG' : ''), skill.baseDmg ? 'Dano base: ' + skill.baseDmg : ''], '#70baff');
            if (row?.learn) group(['S22 · ' + row.learn], '#cbb991');
        });
    }

    bindTip(element, render) {
        const tip = $('item-tooltip');
        if (!tip) return;
        if (element.title) element.setAttribute('aria-label', element.title);
        element.removeAttribute('title');
        const position = e => {
            const z = parseFloat(tip.style.zoom) || 1;
            const w = tip.offsetWidth, h = tip.offsetHeight;
            const x = e.clientX / z, y = e.clientY / z, width = innerWidth / z, height = innerHeight / z;
            tip.style.left = Math.max(4, Math.min(x - w / 2, width - w - 5)) + 'px';
            tip.style.top = Math.max(4, y + 16 + h < height ? y + 16 : Math.min(height-h-4,y - h - 8)) + 'px';
        };
        element.addEventListener('mouseenter', e => {
            if (!element.isConnected) return;
            tip.style.zoom = '';
            tip.replaceChildren();
            const group = (lines, color = '#eee') => {
                const block = document.createElement('div');
                block.textContent = lines.filter(Boolean).join('\n');
                block.style.color = color;
                if (block.textContent) tip.append(block);
            };
            render(group);
            tip.classList.remove('hidden');
            if (tip.offsetHeight > innerHeight - 8) {
                tip.style.zoom = Math.min(1, (innerHeight - 8) / tip.offsetHeight);
            }
            position(e);
        });
        element.addEventListener('mousemove', position);
        element.addEventListener('mouseleave', () => tip.classList.add('hidden'));
    }

    bindItemTooltip(element, idef, item = {}, buying = false) {
        if (!idef) return;
        this.bindTip(element, group => {
            const row = this.localData?.items[idef.key];
            const gold = '#ffd600', blue = '#70baff';
            const price = buying ? idef.price : this.sellPrices?.[item.uid];
            const level = item.level || 0;
            const bonus = level * 3 + Math.max(0, level - 9) * 2;
            const value = n => n > 0 ? n + bonus : 0;
            if (price != null) group(['Preço de ' + (buying ? 'compra' : 'venda') + ': ' + price.toLocaleString('pt-BR') + ' Zen'], gold);
            group([idef.name + (level ? ' +' + level : '') + (item.qty > 1 ? ' ×' + item.qty : '')], gold);
            const stats = [];
            if (idef.dmgMin || idef.dmgMax) {
                stats.push('Ataque (' + (idef.twoHand ? 'duas mãos' : 'uma mão') + '): ' + value(idef.dmgMin) + ' ~ ' + value(idef.dmgMax));
                if (idef.atkSpeed) stats.push('Velocidade de ataque: ' + idef.atkSpeed);
            }
            if (idef.magicPower) stats.push('Poder mágico: ' + (idef.magicPower + level * 2) + '%');
            if (idef.defense) stats.push('Defesa: ' + value(idef.defense));
            if (item.durability > 0) stats.push('Durabilidade: ' + item.durability);
            else if (idef.durability && idef.section < 12) stats.push('Durabilidade base: ' + idef.durability);
            group([...stats, idef.desc]);
            addLocalLines((lines,color) => group(lines.filter(line => !/right.click/i.test(line)),color),row);
            if (idef.sellToNpc === false) group(['Venda a NPC indisponível'], gold);
            const req = [['reqLvl','Nv.'],['reqStr','FOR'],['reqAgi','AGI'],['reqVit','VIT'],['reqEne','ENE'],['reqCmd','CMD']]
                .filter(([k]) => idef[k] > 0).map(([k,label]) => label + ' ' + idef[k]);
            const classes = idef.classes?.map(id => this.gameDb.classes[id]?.name).filter(Boolean);
            const allowed = classes?.length === Object.keys(this.gameDb.classes).length
                ? 'todas as classes' : classes?.join(', ');
            group([req.join(' · '), allowed && idef.section < 12 ? 'Equipável por ' + allowed : '']);
            const skill = this.gameDb.skills[idef.learnSkill || (item.skill && idef.skillIndex)];
            if (skill) group([(idef.learnSkill ? 'Aprende ' : '') + skill.name + ' (Mana: ' + skill.mp + ')'], blue);
        });
    }

    renderShopSellList() {
        const box = $('shop-sell-list');
        box.innerHTML = '';
        for (const it of this.selfChar?.inventory || []) {
            const idef = this.gameDb.items[it.key];
            if (!idef) continue;
            const chip = document.createElement('button');
            chip.className = 'sell-chip';
            chip.textContent = `${idef.name}${it.level ? ` +${it.level}` : ''}${(it.qty || 1) > 1 ? ` x${it.qty}` : ''}`;
            const value = this.sellPrices[it.uid];
            chip.disabled = !value;
            if (value) chip.textContent += ' · ' + value.toLocaleString() + ' Zen';
            chip.addEventListener('click', () => this.send({ type: 'shop_sell', shopId: this.currentShopId, uid: it.uid }));
            this.bindItemTooltip(chip, idef, it);
            box.appendChild(chip);
        }
    }

    // ---------------- Chat & Toast ----------------

    clearChatHideTimer() {
        window.clearTimeout(this.chatHideTimer);
        this.chatHideTimer = null;
    }

    setChatOpen(open) {
        this.clearChatHideTimer();
        $('chat-panel').classList.toggle('hidden', !open);
        $('chat-recent').classList.toggle('hidden', open);
        if (open) {
            $('chat-input').focus();
            $('chat-messages').scrollTop = $('chat-messages').scrollHeight;
        } else if ($('chat-panel').contains(document.activeElement)) {
            document.activeElement.blur();
        }
    }

    appendChat(msg) {
        const box = $('chat-messages');
        const line = document.createElement('div');
        line.className = 'chat-line';
        if (msg.system) {
            line.innerHTML = `<span class="chat-sys">${this.escapeHtml(msg.text)}</span>`;
        } else {
            line.innerHTML = `<span class="chat-name">${this.escapeHtml(msg.name)}:</span> ${this.escapeHtml(msg.text)}`;
        }
        box.appendChild(line);
        const recent = $('chat-recent');
        const preview = line.cloneNode(true);
        recent.appendChild(preview);
        while (recent.children.length > 3) recent.firstChild.remove();
        window.setTimeout(() => preview.remove(), CHAT_RECENT_MS);
        while (box.children.length > 60) box.firstChild.remove();
        box.scrollTop = box.scrollHeight;
    }

    showToast(text) {
        const c = $('toast-container');
        const t = document.createElement('div');
        t.className = 'toast';
        t.textContent = text;
        c.appendChild(t);
        setTimeout(() => t.remove(), 3400);
    }

    escapeHtml(s) {
        return String(s).replace(/[&<>"']/g, ch => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[ch]));
    }

    // ---------------- Minimap ----------------

    toggleMinimap() {
        this.setMinimapVisible($('minimap-panel').classList.contains('hidden'));
    }

    setMinimapVisible(visible) {
        $('minimap-panel').classList.toggle('hidden', !visible);
        $('btn-minimap').setAttribute('aria-expanded', String(visible));
        if (visible && this.terrain && !this.minimapBg) this.buildMinimapBase();
        if (visible) this.drawMinimap();
    }

    buildMinimapBase() {
        const off = document.createElement('canvas');
        off.width = 256;
        off.height = 256;
        const ctx = off.getContext('2d');
        const img = ctx.createImageData(256, 256);
        for (let y = 0; y < 256; y++) {
            for (let x = 0; x < 256; x++) {
                const a = this.terrain.att[y * 256 + x];
                const py = 255 - y;
                const i = (py * 256 + x) * 4;
                if (a & 0x0C) { img.data[i] = 18; img.data[i + 1] = 22; img.data[i + 2] = 30; }
                else if (a & 0x01) { img.data[i] = 74; img.data[i + 1] = 66; img.data[i + 2] = 52; }
                else { img.data[i] = 36; img.data[i + 1] = 56; img.data[i + 2] = 34; }
                img.data[i + 3] = 255;
            }
        }
        ctx.putImageData(img, 0, 0);
        this.minimapBg = off;
    }

    drawMinimap() {
        if (!this.minimapBg || $('minimap-panel').classList.contains('hidden')) return;
        const canvas = $('minimap-canvas');
        const ctx = canvas.getContext('2d');
        const s = canvas.width / 256;
        ctx.drawImage(this.minimapBg, 0, 0, canvas.width, canvas.height);

        // Monsters (red)
        ctx.fillStyle = '#ff5252';
        for (const m of this.lastMonsters) {
            ctx.fillRect(m[2] * s - 1, (255 - m[3]) * s - 1, 2.5, 2.5);
        }
        // NPCs (yellow)
        ctx.fillStyle = '#ffd54f';
        for (const n of this.gameDb.lorenciaNpcs || []) {
            ctx.fillRect(n.x * s - 1.5, (255 - n.y) * s - 1.5, 3.5, 3.5);
        }
        // Friends (cyan) & Self (bright green)
        for (const p of this.lastPlayers) {
            ctx.fillStyle = (this.selfChar && p.id === this.selfChar.id) ? '#69f0ae' : '#40c4ff';
            ctx.beginPath();
            ctx.arc(p.x * s, (255 - p.y) * s, p.id === this.selfChar?.id ? 3.5 : 3, 0, Math.PI * 2);
            ctx.fill();
        }
    }
}

window.muClient = new MuWebClient();
