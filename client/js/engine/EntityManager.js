import { prepareSkillAssets, tripleShot } from './SkillAssets.js?v=3';
import * as THREE from '../../vendor/three.module.js';
import {
    fetchBMD,
    buildSkeletonAndClips,
    buildAnimatedModel,
    createSkinnedMeshesForSkeleton,
    bakeStaticBMD,
} from './BMDLoader.js?v=15';
import { weaponRotation } from './WeaponMount.js?v=2';
import { wizardFace, skullStaffPose } from './WizardGear.js?v=1';

// Visually + pelvisZ verified Season 22 player.bmd action indices:
// 1=StopMale, 2=StopFemale, 4=StopSword, 10=StopWand,
// 50=Walk/RunMale (ground pelvisZ 97-105), 51=Walk/RunFemale, 52=RunSword (ground),
// 79=FlyWithWings (pelvisZ 111-118, used ONLY when Wings are equipped!),
// 113=SwordSlash1, 117=SwordSlash2, 155=WizardSpellCast, 163=StaffCast
const PLAYER_ACTION_IDS = [1, 2, 4, 10, 13, 50, 51, 52, 79, 113, 117, 155, 163];

function findBoneByKeyword(bones, keywords, fallbackIdx = 0) {
    for (const kw of keywords) {
        const found = bones.find(b => b.name.toLowerCase().includes(kw));
        if (found) return found;
    }
    return bones[Math.min(fallbackIdx, bones.length - 1)] || null;
}

function makeGlowEmissive(level) {
    if (level >= 9) return { emissive: 0xffaa22, emissiveIntensity: 0.45 };
    if (level >= 7) return { emissive: 0x44aaff, emissiveIntensity: 0.35 };
    if (level >= 5) return { emissive: 0x225588, emissiveIntensity: 0.2 };
    return { emissive: 0x000000, emissiveIntensity: 0 };
}

export class EntityManager {
    constructor(scene, terrain, gameDb, labelsRoot) {
        this.scene = scene;
        this.terrain = terrain;
        this.gameDb = gameDb;
        this.labelsRoot = labelsRoot;

        this.playerManifest = {};
        this.itemManifest = {};
        this.monsterManifest = {};
        this.npcManifest = {};
        this.playerSkeletonBmd = null;

        this.players = new Map();   // charId -> entity
        this.monsters = new Map();  // instanceId -> entity
        this.npcs = new Map();      // spawnIndex -> entity
        this.drops = new Map();     // dropId -> entity
        this.vfx = [];
        this.floatingTexts = [];
        this.speechBubbles = new Map(); // charId -> { text, until }

        this.pickables = [];        // meshes for raycasting
        this.pickablesDirty = true;

        this.selectionRing = this._createRing(58, 0xffcc33);
        this.selectionRing.visible = false;
        this.scene.add(this.selectionRing);
        this.moveMarker = this._createRing(42, 0x44ff88);
        this.moveMarker.visible = false;
        this.moveMarkerUntil = 0;
        this.scene.add(this.moveMarker);
    }

    _createRing(radius, color) {
        const geo = new THREE.RingGeometry(radius * 0.72, radius, 28);
        geo.rotateX(-Math.PI / 2);
        const mat = new THREE.MeshBasicMaterial({ color, side: THREE.DoubleSide, transparent: true, opacity: 0.85, depthWrite: false });
        return new THREE.Mesh(geo, mat);
    }

    async loadCharacterAssets() {
        [this.playerManifest, this.itemManifest, this.playerSkeletonBmd] = await Promise.all([
            fetch('assets/textures/player_manifest.json?v=3').then(r => r.json()),
            fetch('assets/textures/item_manifest.json').then(r => r.json()),
            fetchBMD('assets/models/player/player.bmd', { maxActions: 334 }),
        ]);
    }

    async loadWorldAssets(terrain) {
        [this.monsterManifest, this.npcManifest] = await Promise.all([
            fetch('assets/textures/monster_manifest.json').then(r => r.json()),
            fetch('assets/textures/npc_manifest.json').then(r => r.json()),
        ]);
        this.terrain = terrain;
        await Promise.all([
            this.spawnNpcs(),
            prepareSkillAssets(this).catch(error => console.warn('Skill S22',error))
        ]);
    }

    showMoveMarker(tx, ty) {
        const pos = this.terrain.tileToWorld(tx, ty, 6);
        this.moveMarker.position.copy(pos);
        this.moveMarker.visible = true;
        this.moveMarkerUntil = performance.now() + 900;
    }

    // ---------------- NPCs ----------------

    async spawnNpcs() {
        const npcList = this.gameDb.lorenciaNpcs || [];
        for (const [spawnIndex, npc] of npcList.entries()) {
            const root = new THREE.Group();
            const pos = this.terrain.tileToWorld(npc.x, npc.y, 0);
            root.position.copy(pos);
            root.rotation.y = ((npc.dir || 2) * Math.PI) / 4;
            this.scene.add(root);

            // Click collider
            const col = new THREE.Mesh(
                new THREE.CylinderGeometry(55, 55, 190, 10),
                new THREE.MeshBasicMaterial({ visible: false }),
            );
            col.position.y = 95;
            col.userData = { kind: 'npc', id: npc.id, npc };
            root.add(col);

            // Subtle golden pedestal ring
            const ring = this._createRing(56, npc.role === 'buffer' ? 0x55ffaa : 0xffcc44);
            ring.position.y = 5;
            root.add(ring);

            const labelEl = this._createLabel('npc', npc.name, npc.role === 'shop' ? 'Loja' : (npc.role === 'buffer' ? 'Buff Grátis' : 'Baú'));
            const ent = { id: npc.id, data: npc, root, col, mixer: null, labelEl };
            labelEl.style.display = 'none';
            this.npcs.set(spawnIndex, ent);
            this.pickablesDirty = true;

            this._loadNpcMesh(ent);
        }
    }

    async _loadNpcMesh(ent) {
        const parts = ent.data.parts || [];
        if (!parts.length) return;
        try {
            const baseBmd = await fetchBMD(`assets/models/npc/${parts[0]}`, { maxActions: 4 });
            const built = buildAnimatedModel(baseBmd, 'assets/textures/npc', this.npcManifest, { fps: 12 });
            built.group.scale.setScalar(0.95);
            ent.root.add(built.group);

            // Composite NPC parts (Head, Upper, Lower, Boots)
            for (let i = 1; i < parts.length; i++) {
                try {
                    const partBmd = await fetchBMD(`assets/models/npc/${parts[i]}`, { bindPoseOnly: true });
                    const meshes = createSkinnedMeshesForSkeleton(
                        partBmd, built.skeleton, built.boneOffset,
                        'assets/textures/npc', this.npcManifest,
                    );
                    meshes.forEach(m => built.group.add(m));
                } catch {}
            }

            if (built.clips.size > 0) {
                ent.mixer = new THREE.AnimationMixer(built.group);
                const firstClip = built.clips.values().next().value;
                ent.mixer.clipAction(firstClip).play();
            }
        } catch {}
    }

    // ---------------- Players ----------------

    syncPlayers(playersList, selfCharId) {
        this.selfCharId = selfCharId;
        const activeIds = new Set();
        for (const p of playersList) {
            activeIds.add(p.id);
            let ent = this.players.get(p.id);
            if (!ent) {
                ent = this._createPlayerEntity(p, p.id === selfCharId);
                this.players.set(p.id, ent);
            }
            ent.targetX = p.x;
            ent.targetY = p.y;
            ent.targetDir = p.dir;
            ent.state = p.state;
            ent.data = p;

            // Check equipment visual changes
            const eqSig = JSON.stringify(p.equipment || {});
            if (ent.eqSig !== eqSig) {
                ent.eqSig = eqSig;
                this._rebuildPlayerEquipment(ent, p);
            }
            this._updatePlayerLabel(ent, p, p.id === selfCharId);
        }

        for (const [id, ent] of this.players) {
            if (!activeIds.has(id)) {
                this.scene.remove(ent.root);
                ent.labelEl.remove();
                this.players.delete(id);
            }
        }
    }

    _createPlayerEntity(p, isSelf) {
        const root = new THREE.Group();
        const pos = this.terrain.tileToWorld(p.x, p.y, 0);
        root.position.copy(pos);
        this.scene.add(root);

        const modelHolder = new THREE.Group();
        root.add(modelHolder);

        const { rootNode, skeleton, bmdBones, boneOffset, clips } = buildSkeletonAndClips(
            this.playerSkeletonBmd,
            { actionIds: PLAYER_ACTION_IDS, fps: 9 },
        );
        const rigGroup = new THREE.Group();
        rigGroup.add(rootNode);
        rigGroup.rotation.x = -Math.PI / 2;
        rigGroup.scale.setScalar(1.0);
        modelHolder.add(rigGroup);

        const mixer = new THREE.AnimationMixer(rigGroup);
        const actions = new Map();
        for (const [aid, clip] of clips) {
            const act = mixer.clipAction(clip);
            // Authentic MU Online cadence: calm idle, natural walk/run, snappy attack
            if (aid <= 10) act.timeScale = 0.65;
            else if (aid === 50 || aid === 51) act.timeScale = 0.85;
            else if (aid === 52 || aid === 79) act.timeScale = 1.0;
            else act.timeScale = 1.2;
            actions.set(aid, act);
        }

        const rHandBone = findBoneByKeyword(bmdBones, ['r hand', 'hand_r', 'r_hand', 'right'], 33);
        const lHandBone = findBoneByKeyword(bmdBones, ['l hand', 'hand_l', 'l_hand', 'left'], 42);
        const backBone = findBoneByKeyword(bmdBones, ['spine2', 'spine1', 'chest', 'spine'], 47);

        // Ground shadow blob
        const shadow = new THREE.Mesh(
            new THREE.CircleGeometry(46, 18).rotateX(-Math.PI / 2),
            new THREE.MeshBasicMaterial({ color: 0x000000, transparent: true, opacity: 0.38, depthWrite: false }),
        );
        shadow.position.y = 4;
        root.add(shadow);

        // Buff aura ring
        const buffAura = this._createRing(62, 0x44ffaa);
        buffAura.position.y = 6;
        buffAura.visible = false;
        root.add(buffAura);

        const labelEl = this._createLabel(isSelf ? 'self' : 'player', p.name, `Lv.${p.level}`);

        const ent = {
            id: p.id,
            isSelf,
            data: p,
            root,
            modelHolder,
            rigGroup,
            skeleton,
            bmdBones,
            boneOffset,
            mixer,
            actions,
            currentActionId: -1,
            armorMeshes: [],
            attachedObjs: [],
            rHandBone,
            lHandBone,
            backBone,
            buffAura,
            labelEl,
            curX: p.x,
            curY: p.y,
            targetX: p.x,
            targetY: p.y,
            curDir: p.dir || 0,
            targetDir: p.dir || 0,
            state: p.state || 'idle',
            eqSig: '',
        };
        this._playPlayerAction(ent, p.classId === 2 || p.classId === 5 ? 2 : 1);
        return ent;
    }

    async _rebuildPlayerEquipment(ent, p) {
        const revision = ent.eqSig;
        // Clear previous armor meshes & weapon attachments
        for (const m of ent.armorMeshes) {
            ent.rigGroup.remove(m);
            m.geometry?.dispose();
        }
        ent.armorMeshes = [];
        for (const o of ent.attachedObjs) {
            o.parent?.remove(o);
        }
        ent.attachedObjs = [];
        ent.grip = null;
        ent.weaponMount = null;

        const cls = this.gameDb.classes[String(p.classId)] || { body: 1 };
        const bodyIdx = String(cls.body || 1).padStart(2, '0');
        const eq = p.equipment || {};
        const staff = bodyIdx === '01' && eq.weapon?.key === '5:0';
        const armorSlots = [
            ...(bodyIdx === '01' && eq.helm?.key === '7:2' ? [['face', null]] : []),
            ['helm', `assets/models/player/helmclass${bodyIdx}.bmd`],
            ['armor', `assets/models/player/armorclass${bodyIdx}.bmd`],
            ['pants', `assets/models/player/pantclass${bodyIdx}.bmd`],
            ['gloves', `assets/models/player/gloveclass${bodyIdx}.bmd`],
            ['boots', `assets/models/player/bootclass${bodyIdx}.bmd`],
        ];

        for (const [slot, fallbackUrl] of armorSlots) {
            const equipped = eq[slot];
            const idef = equipped ? this.gameDb.items[equipped.key] : null;
            const url = (idef && idef.model) ? idef.model : fallbackUrl;
            const glow = equipped ? makeGlowEmissive(equipped.level || 0) : {};
            try {
                const bmd = slot === 'face' ? await wizardFace() : await fetchBMD(url, { bindPoseOnly: true });
                if (revision !== ent.eqSig) return;
                const meshes = createSkinnedMeshesForSkeleton(
                    bmd, ent.skeleton, ent.boneOffset,
                    'assets/textures/player', this.playerManifest, glow,
                );
                for (const m of meshes) {
                    ent.rigGroup.add(m);
                    ent.armorMeshes.push(m);
                }
            } catch {}
        }

        // Weapon, Shield, Wings attached to skeleton bones
        const attachItem = async (slot, bone, scale = 1.0, rot = [0, 0, 0], pos = [0, 0, 0]) => {
            const equipped = eq[slot];
            if (!equipped || !bone) return;
            const idef = this.gameDb.items[equipped.key];
            if (!idef || !idef.model) return;
            try {
                const bmd = await fetchBMD(idef.model, { bindPoseOnly: true });
                const parts = bakeStaticBMD(bmd, 'assets/textures/item', this.itemManifest, { yUp: false });
                const holder = new THREE.Group();
                const glow = makeGlowEmissive(equipped.level || 0);
                for (const part of parts) {
                    if (glow.emissive) {
                        part.material = part.material.clone();
                        part.material.emissive.setHex(glow.emissive);
                        part.material.emissiveIntensity = glow.emissiveIntensity;
                    }
                    const m = new THREE.Mesh(part.geometry, part.material);
                    holder.add(m);
                }
                holder.rotation.set(rot[0], rot[1], rot[2]);
                holder.position.set(pos[0], pos[1], pos[2]);
                holder.scale.setScalar(scale);
                bone.add(holder);
                if (revision !== ent.eqSig) {
                    bone.remove(holder);
                    return;
                }
                if (slot === 'weapon') {
                    ent.weaponMount = { holder, handRotation: rot, stowed: null, section: idef.section };
                    if (staff) ent.grip = skullStaffPose(holder, ent.lHandBone);
                }
                ent.attachedObjs.push(holder);
            } catch {}
        };

        await attachItem('weapon', ent.rHandBone, 1.0, weaponRotation(this.gameDb.items[eq.weapon?.key]), [0, 0, 0]);
        if (staff && !eq.wing) {
            await attachItem('shield', ent.backBone, 1.0, [0, 0, -Math.PI / 2], [0, -9, -11]);
        } else {
            await attachItem('shield', ent.lHandBone, 1.0, [0, Math.PI / 2, 0], [0, 0, 0]);
        }
        await attachItem('wing', ent.backBone, 1.05, [0, 0, 0], [0, 12, -18]);
    }

    _positionWeapon(ent, safe) {
        const mount = ent.weaponMount;
        if (!mount || mount.stowed === safe) return;
        mount.stowed = safe;
        const { holder, section, handRotation } = mount;
        if (safe) {
            // Spine1 local X points up, Y forward. Carry blades point down.
            ent.backBone.add(holder);
            const shaft = section === 5 || section === 3 || section === 4;
            holder.rotation.set(0, 0.65, shaft ? Math.PI / 2 : -Math.PI / 2);
            const shieldOnBack = ent.grip && ent.data.equipment.shield && !ent.data.equipment.wing;
            holder.position.set(shaft ? -8 : 28, shieldOnBack ? -32 : -23, shaft ? 5 : -21);
        } else {
            ent.rHandBone.add(holder);
            holder.position.set(0, 0, 0);
            holder.rotation.set(...handRotation);
        }
    }

    _playPlayerAction(ent, actionId) {
        if (ent.currentActionId === actionId) return;
        const next = ent.actions.get(actionId) || ent.actions.get(1);
        if (!next) return;
        const prev = ent.actions.get(ent.currentActionId);
        if (prev && prev !== next) prev.fadeOut(0.12);
        next.reset().fadeIn(0.12).play();
        ent.currentActionId = actionId;
    }

    // ---------------- Monsters ----------------

    syncMonsters(monstersList, playerTileX, playerTileY) {
        const activeIds = new Set();
        for (const rec of monstersList) {
            // [id, monsterId, x, y, dir, hp, maxHp, state]
            const [id, mid, x, y, dir, hp, maxHp, state] = rec;
            // Distance cull beyond 44 tiles for crisp performance
            if (Math.hypot(x - playerTileX, y - playerTileY) > 44) continue;
            activeIds.add(id);

            let ent = this.monsters.get(id);
            if (!ent) {
                ent = this._createMonsterEntity(id, mid, x, y, dir, hp, maxHp);
                this.monsters.set(id, ent);
            }
            ent.targetX = x;
            ent.targetY = y;
            ent.targetDir = dir;
            ent.hp = hp;
            ent.maxHp = maxHp;
            ent.state = state;
            this._updateMonsterLabel(ent);
        }

        for (const [id, ent] of this.monsters) {
            if (!activeIds.has(id)) {
                this.scene.remove(ent.root);
                ent.labelEl.remove();
                this.monsters.delete(id);
                this.pickablesDirty = true;
            }
        }
    }

    _createMonsterEntity(id, monsterId, x, y, dir, hp, maxHp) {
        const mdef = this.gameDb.monsters[String(monsterId)] || { name: 'Monster', level: 1, model: 'monster01.bmd', scale: 1.0, tint: 0xffffff };
        const root = new THREE.Group();
        root.position.copy(this.terrain.tileToWorld(x, y, 0));
        this.scene.add(root);

        const col = new THREE.Mesh(
            new THREE.CylinderGeometry(62, 62, 185, 8),
            new THREE.MeshBasicMaterial({ visible: false }),
        );
        col.position.y = 92;
        col.userData = { kind: 'monster', id, name: mdef.name };
        root.add(col);

        const shadow = new THREE.Mesh(
            new THREE.CircleGeometry(52 * (mdef.scale || 1), 16).rotateX(-Math.PI / 2),
            new THREE.MeshBasicMaterial({ color: 0x000000, transparent: true, opacity: 0.36, depthWrite: false }),
        );
        shadow.position.y = 4;
        root.add(shadow);

        const isBoss = monsterId === 42 || monsterId === 43;
        const labelEl = this._createLabel(isBoss ? 'boss' : 'monster', `${mdef.name}`, `Lv.${mdef.level}`);

        const ent = {
            id, monsterId, mdef, root, col, labelEl,
            curX: x, curY: y, targetX: x, targetY: y,
            curDir: dir, targetDir: dir,
            hp, maxHp, state: 'idle',
            mixer: null, actions: new Map(), currentActionId: -1,
        };
        this.pickablesDirty = true;
        this._loadMonsterMesh(ent, mdef);
        return ent;
    }

    async _loadMonsterMesh(ent, mdef) {
        try {
            const bmd = await fetchBMD(`assets/models/monster/${mdef.model}`, { maxActions: 8 });
            const built = buildAnimatedModel(bmd, 'assets/textures/monster', this.monsterManifest, {
                fps: 9,
                tint: mdef.tint || 0xffffff,
            });
            built.group.scale.setScalar(mdef.scale || 1.0);
            ent.root.add(built.group);
            ent.mixer = new THREE.AnimationMixer(built.group);
            for (const [aid, clip] of built.clips) {
                ent.actions.set(aid, ent.mixer.clipAction(clip));
            }
            this._playMonsterAction(ent, 0);
        } catch {}
    }

    _playMonsterAction(ent, actionId) {
        if (!ent.mixer || ent.currentActionId === actionId) return;
        const next = ent.actions.get(actionId) || ent.actions.get(0);
        if (!next) return;
        const prev = ent.actions.get(ent.currentActionId);
        if (prev && prev !== next) prev.fadeOut(0.12);
        next.reset().fadeIn(0.12).play();
        ent.currentActionId = actionId;
    }

    // ---------------- Ground Drops ----------------

    syncDrops(dropsList, playerTileX, playerTileY) {
        const activeIds = new Set();
        for (const d of dropsList) {
            if (Math.hypot(d.x - playerTileX, d.y - playerTileY) > 36) continue;
            activeIds.add(d.id);
            if (!this.drops.has(d.id)) {
                const root = new THREE.Group();
                root.position.copy(this.terrain.tileToWorld(d.x, d.y, 18));
                this.scene.add(root);

                const color = d.kind === 'zen' ? 0xffd740 : (d.isJewel ? 0xff55ff : 0x55ccff);
                const geo = d.kind === 'zen'
                    ? new THREE.CylinderGeometry(20, 24, 14, 12)
                    : (d.isJewel ? new THREE.OctahedronGeometry(26) : new THREE.BoxGeometry(30, 30, 30));
                const mesh = new THREE.Mesh(geo, new THREE.MeshLambertMaterial({ color, emissive: color, emissiveIntensity: 0.55 }));
                root.add(mesh);

                if (d.isJewel) {
                    const beam = new THREE.Mesh(
                        new THREE.CylinderGeometry(8, 22, 260, 10, 1, true),
                        new THREE.MeshBasicMaterial({ color: 0xff66ff, transparent: true, opacity: 0.28, side: THREE.DoubleSide, depthWrite: false }),
                    );
                    beam.position.y = 125;
                    root.add(beam);
                }

                const col = new THREE.Mesh(
                    new THREE.BoxGeometry(72, 72, 72),
                    new THREE.MeshBasicMaterial({ visible: false }),
                );
                col.userData = { kind: 'drop', id: d.id, drop: d };
                root.add(col);

                const labelEl = this._createLabel(d.isJewel ? 'jewel' : (d.kind === 'zen' ? 'zen' : 'drop'), d.name, '');
                this.drops.set(d.id, { id: d.id, data: d, root, mesh, col, labelEl });
                this.pickablesDirty = true;
            }
        }

        for (const [id, ent] of this.drops) {
            if (!activeIds.has(id)) {
                this.scene.remove(ent.root);
                ent.labelEl.remove();
                this.drops.delete(id);
                this.pickablesDirty = true;
            }
        }
    }

    // ---------------- Combat VFX & Speech Bubbles ----------------

    // A hit is a single event. Snapshots can return to idle immediately
    // (player) or stay in attack range for many ticks (monster).
    _strike(ent, actionId, cooldown) {
        const action = ent?.actions.get(actionId);
        if (!action) return;
        const previous = ent.actions.get(ent.currentActionId);
        if (previous && previous !== action) previous.fadeOut(0.07);
        action.reset().setLoop(THREE.LoopOnce, 1);
        action.clampWhenFinished = true;
        const duration = action.getClip().duration;
        action.timeScale = Math.max(ent.modelHolder ? 1.2 : 1, duration / (cooldown || duration));
        if (previous !== action) action.fadeIn(0.07);
        action.play();
        ent.strike = action;
        ent.currentActionId = actionId;
    }

    // Shared immutable clip per action. Each entity owns its mixer and playback state.
    _combatAction(player, id) {
        if (!Number.isInteger(id) || id < 0 || !this.playerSkeletonBmd.actions[id]) return false;
        if (player.actions.has(id)) return true;
        this.combatClips ??= new Map();
        if (!this.combatClips.has(id)) {
            const rig = buildSkeletonAndClips(this.playerSkeletonBmd, { actionIds:[id], fps:9 });
            const clip = rig.clips.get(id);
            rig.skeleton.dispose();
            if (!clip) return false;
            this.combatClips.set(id, clip);
        }
        player.actions.set(id, player.mixer.clipAction(this.combatClips.get(id)));
        return true;
    }

    handleCombatFx(ev, audio) {
        if (ev.kind === 'player_hit') {
            this._strike(this.monsters.get(ev.monsterId), 3, ev.cooldown);
        } else if (ev.kind === 'swing' || ev.kind === 'skill' || ev.kind === 'cast') {
            const player = this.players.get(ev.charId);
            if (player && this._combatAction(player, ev.actionId)) {
                this._strike(player, ev.actionId, ev.cooldown);
            } else if (player) {
                const caster = [0, 2, 5].includes(player.data.classId);
                const id = ev.kind === 'skill' ? (caster ? 155 : 117) : (caster ? 163 : 113);
                const chain = ev.kind === 'skill' && ev.skillId === 215 && this.chainClip;
                if (chain && !player.actions.has('chain')) player.actions.set('chain',player.mixer.clipAction(chain));
                this._strike(player, chain ? 'chain' : id, ev.cooldown);
            }
        }
        const now = performance.now();
        if (ev.kind === 'hit' || ev.kind === 'player_hit') {
            const worldPos = this.terrain.tileToWorld(ev.x, ev.y, 155);
            this.spawnFloatingText(worldPos, `${ev.dmg}${ev.crit ? '!' : ''}`, ev.color || '#ffdd55', ev.crit ? 1.35 : 1.0);
        } else if (ev.kind === 'levelup' || ev.kind === 'buff' || ev.kind === 'heal') {
            const worldPos = this.terrain.tileToWorld(ev.x, ev.y, 170);
            this.spawnFloatingText(worldPos, ev.text || 'LEVEL UP!', ev.color || '#ffd740', 1.45);
            this._spawnPillarVfx(ev.x, ev.y, ev.color || '#ffd740');
            if (ev.kind === 'levelup') audio.play('levelup', 0.55);
        } else if (ev.kind === 'jewel_drop') {
            audio.play('jewel', 0.65);
            const worldPos = this.terrain.tileToWorld(ev.x, ev.y, 160);
            this.spawnFloatingText(worldPos, ev.text || '💎 JEWEL!', '#ff77ff', 1.3);
        } else if (ev.kind === 'skill' || ev.kind === 'swing') {
            if (ev.kind === 'swing') {
                audio.play('swing', 0.25);
            } else {
                audio.play('swing', 0.35);
                this._spawnSkillVfx(ev);
                let previous = { x: ev.tx, y: ev.ty };
                for (const target of ev.chainTargets || []) {
                    this._spawnSkillVfx({ ...ev, sx: previous.x, sy: previous.y, tx: target.x, ty: target.y });
                    previous = target;
                }
            }
        }
    }

    _spawnPillarVfx(tx, ty, colorHex) {
        const col = new THREE.Color(colorHex);
        const mesh = new THREE.Mesh(
            new THREE.CylinderGeometry(55, 85, 420, 16, 1, true),
            new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: 0.72, side: THREE.DoubleSide, depthWrite: false }),
        );
        mesh.position.copy(this.terrain.tileToWorld(tx, ty, 200));
        this.scene.add(mesh);
        this.vfx.push({ mesh, life: 0, maxLife: 1.1, kind: 'pillar' });
    }

    _spawnSkillVfx(ev) {
        if (ev.skillId === 24 && this.arrowTemplate) {
            tripleShot(this,ev);
            return;
        }
        const col = new THREE.Color(ev.color || '#ffaa22');
        const start = this.terrain.tileToWorld(ev.sx, ev.sy, 110);
        const end = this.terrain.tileToWorld(ev.tx, ev.ty, 90);

        if (ev.aoe && ev.aoe > 0) {
            const ring = new THREE.Mesh(
                new THREE.RingGeometry(40, ev.aoe * 75, 28).rotateX(-Math.PI / 2),
                new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: 0.75, side: THREE.DoubleSide, depthWrite: false }),
            );
            ring.position.copy(this.terrain.tileToWorld(ev.tx, ev.ty, 24));
            this.scene.add(ring);
            this.vfx.push({ mesh: ring, life: 0, maxLife: 0.55, kind: 'ring' });
        } else {
            const orb = new THREE.Mesh(
                new THREE.SphereGeometry(28, 12, 12),
                new THREE.MeshBasicMaterial({ color: col }),
            );
            orb.position.copy(start);
            this.scene.add(orb);
            this.vfx.push({ mesh: orb, life: 0, maxLife: 0.28, kind: 'projectile', start, end });
        }
    }

    spawnFloatingText(worldPos, text, color, scale = 1.0) {
        const el = document.createElement('div');
        el.className = 'floating-dmg';
        el.textContent = text;
        el.style.color = color;
        el.style.fontSize = `${Math.round(16 * scale)}px`;
        this.labelsRoot.appendChild(el);
        this.floatingTexts.push({ el, pos: worldPos.clone(), life: 0, maxLife: 1.05 });
    }

    addSpeechBubble(charId, text) {
        this.speechBubbles.set(charId, { text, until: performance.now() + 4800 });
    }

    // ---------------- Labels ----------------

    _createLabel(type, title, sub) {
        const el = document.createElement('div');
        el.className = `entity-label label-${type}`;
        el.innerHTML = `<div class="lbl-bubble"></div><div class="lbl-name">${title}</div><div class="lbl-sub">${sub}</div><div class="lbl-hp"><div class="lbl-hp-fill"></div></div>`;
        this.labelsRoot.appendChild(el);
        return el;
    }

    _updatePlayerLabel(ent, p, isSelf) {
        const resetBadge = p.resets > 0 ? `[${p.resets}R] ` : '';
        ent.labelEl.querySelector('.lbl-name').textContent = `${resetBadge}${p.name}`;
        ent.labelEl.querySelector('.lbl-sub').textContent = `Lv.${p.level}${p.autoHunt ? ' · AUTO' : ''}`;
        const fill = ent.labelEl.querySelector('.lbl-hp-fill');
        fill.style.width = `${Math.max(0, Math.min(100, (p.hp / Math.max(1, p.maxHp)) * 100))}%`;
        if (ent.buffAura) ent.buffAura.visible = (p.buffSec || 0) > 0;
    }

    _updateMonsterLabel(ent) {
        const fill = ent.labelEl.querySelector('.lbl-hp-fill');
        const pct = Math.max(0, Math.min(100, (ent.hp / Math.max(1, ent.maxHp)) * 100));
        fill.style.width = `${pct}%`;
        ent.labelEl.querySelector('.lbl-hp').style.display = pct < 100 ? 'block' : 'none';
    }

    getPickables() {
        if (this.pickablesDirty) {
            this.pickables = [];
            for (const ent of this.monsters.values()) this.pickables.push(ent.col);
            for (const ent of this.npcs.values()) this.pickables.push(ent.col);
            for (const ent of this.drops.values()) this.pickables.push(ent.col);
            this.pickablesDirty = false;
        }
        return this.pickables;
    }

    // ---------------- Frame Update (60 FPS) ----------------

    update(dt, selectedMonsterId = null) {
        const now = performance.now();
        // Keep the same 60 Hz response on high refresh displays.
        const response = rate => 1 - Math.pow(1 - rate / 60, dt * 60);
        const lerpRate = response(11), playerTurn = response(14), monsterTurn = response(10);

        // Players interpolation + animation
        for (const ent of this.players.values()) {
            ent.curX += (ent.targetX - ent.curX) * lerpRate;
            ent.curY += (ent.targetY - ent.curY) * lerpRate;
            ent.root.position.copy(this.terrain.tileToWorld(ent.curX, ent.curY, 0));

            // Smooth yaw rotation (MU tile +X = +worldX, +Y = -worldZ)
            const targetYaw = ent.targetDir + Math.PI / 2;
            let diff = targetYaw - ent.modelHolder.rotation.y;
            while (diff > Math.PI) diff -= Math.PI * 2;
            while (diff < -Math.PI) diff += Math.PI * 2;
            ent.modelHolder.rotation.y += diff * playerTurn;

            const isFem = ent.data.classId === 2 || ent.data.classId === 5;
            const inSafe = this.terrain.isSafeZone(ent.curX, ent.curY);
            this._positionWeapon(ent, inSafe);
            const hasWeapon = !!(ent.data.equipment && ent.data.equipment.weapon);
            const hasWings = !!(ent.data.equipment && ent.data.equipment.wing);
            if (ent.strike?.isRunning() && ent.state !== 'walk') {
                ent.mixer.update(dt);
                if (!inSafe) ent.grip?.(false);
                continue;
            }
            ent.strike = null;
            if (ent.state === 'walk') {
                if (!inSafe && hasWings) {
                    this._playPlayerAction(ent, 79);
                } else {
                    const walkId = isFem ? 51 : 50;
                    const act = ent.actions.get(walkId);
                    if (act) act.timeScale = inSafe ? 0.78 : 1.08;
                    this._playPlayerAction(ent, walkId);
                }
            } else {
                if (inSafe) this._playPlayerAction(ent, isFem ? 2 : 1);
                else if (ent.grip) this._playPlayerAction(ent, 13);
                else if (ent.data.classId === 0 || ent.data.classId === 5) this._playPlayerAction(ent, 10);
                else this._playPlayerAction(ent, hasWeapon ? 4 : (isFem ? 2 : 1));
            }

            ent.mixer.update(dt);
            if (!inSafe) ent.grip?.(ent.currentActionId === 13);
        }

        // Monsters interpolation + animation
        let selPos = null;
        for (const ent of this.monsters.values()) {
            ent.curX += (ent.targetX - ent.curX) * lerpRate;
            ent.curY += (ent.targetY - ent.curY) * lerpRate;
            const wp = this.terrain.tileToWorld(ent.curX, ent.curY, 0);
            ent.root.position.copy(wp);
            if (ent.id === selectedMonsterId) selPos = wp;

            const targetYaw = ent.targetDir + Math.PI / 2;
            let diff = targetYaw - ent.root.rotation.y;
            while (diff > Math.PI) diff -= Math.PI * 2;
            while (diff < -Math.PI) diff += Math.PI * 2;
            ent.root.rotation.y += diff * monsterTurn;

            // S22 monster actions 0/1 idle, 2 walk, 3/4 attack.
            if (!ent.strike?.isRunning() || ent.state === 'move') {
                ent.strike = null;
                this._playMonsterAction(ent, ent.state === 'move' ? 2 : 0);
            }

            if (ent.mixer) ent.mixer.update(dt);
        }

        // NPCs idle animation
        for (const ent of this.npcs.values()) {
            if (ent.mixer) ent.mixer.update(dt);
        }

        // Spin drops
        for (const ent of this.drops.values()) {
            ent.mesh.rotation.y += dt * 2.2;
            ent.mesh.position.y = Math.sin(now * 0.004) * 6;
        }

        // Target & move rings
        if (selPos) {
            this.selectionRing.position.set(selPos.x, selPos.y + 6, selPos.z);
            this.selectionRing.visible = true;
            this.selectionRing.rotation.z += dt * 1.5;
        } else {
            this.selectionRing.visible = false;
        }
        if (this.moveMarker.visible && now > this.moveMarkerUntil) {
            this.moveMarker.visible = false;
        }

        // VFX update
        for (let i = this.vfx.length - 1; i >= 0; i--) {
            const v = this.vfx[i];
            v.life += dt;
            const t = v.life / v.maxLife;
            if (t >= 1) {
                this.scene.remove(v.mesh);
                v.mesh.geometry?.dispose();
                v.mesh.material?.dispose();
                this.vfx.splice(i, 1);
                continue;
            }
            if (v.kind === 'projectile') {
                v.mesh.position.lerpVectors(v.start, v.end, t);
            } else if (v.kind === 'ring') {
                v.mesh.scale.setScalar(0.35 + t * 1.15);
                v.mesh.material.opacity = (1 - t) * 0.8;
            } else if (v.kind === 'pillar') {
                v.mesh.rotation.y += dt * 4;
                v.mesh.material.opacity = (1 - t) * 0.75;
            }
        }


    }

    projectLabels(camera, zoom) {
        const now = performance.now();
        const scale = Math.max(.8, Math.min(1.25, .25 + .75 * 39 / zoom));
        const w = window.innerWidth;
        const h = window.innerHeight;
        const tmp = new THREE.Vector3();

        const place = (el, worldPos, yOff) => {
            tmp.copy(worldPos);
            tmp.y += yOff;
            tmp.project(camera);
            if (tmp.z < -1 || tmp.z > 1 || tmp.x < -1.1 || tmp.x > 1.1 || tmp.y < -1.1 || tmp.y > 1.1) {
                el.style.display = 'none';
                return;
            }
            el.style.display = 'block';
            const sx = (tmp.x * 0.5 + 0.5) * w;
            const sy = (-tmp.y * 0.5 + 0.5) * h;
            el.style.transform = `translate3d(${sx}px, ${sy}px, 0) translate(-50%, -100%) scale(${scale})`;
        };

        for (const ent of this.players.values()) {
            const bub = this.speechBubbles.get(ent.id);
            const bubEl = ent.labelEl.querySelector('.lbl-bubble');
            if (bub && now < bub.until) {
                bubEl.textContent = bub.text;
                bubEl.style.display = 'block';
            } else {
                bubEl.style.display = 'none';
            }
            place(ent.labelEl, ent.root.position, 215);
        }
        for (const ent of this.monsters.values()) {
            place(ent.labelEl, ent.root.position, 185 * (ent.mdef.scale || 1));
        }
        const playerPosition = this.players.get(this.selfCharId)?.root.position;
        const visibleNpcLabels = [];
        for (const npc of this.npcs.values()) {
            const position = npc.root.position;
            const distanceSq = playerPosition?.distanceToSquared(position) ?? Infinity;
            if (distanceSq > 1600 ** 2 || this.terrain.hasOpaqueRoofAt(position)) {
                npc.labelEl.style.display = 'none';
                continue;
            }
            tmp.copy(position);
            tmp.y += 210;
            tmp.project(camera);
            const x = (tmp.x * 0.5 + 0.5) * w;
            const y = (0.5 - tmp.y * 0.5) * h;
            if (tmp.z < -1 || tmp.z > 1 || x < 60 || x > w - 60 || y < 106 || y > h - 115) {
                npc.labelEl.style.display = 'none';
                continue;
            }
            visibleNpcLabels.push({ npc, x, y, distanceSq });
        }

        visibleNpcLabels.sort((a, b) => a.distanceSq - b.distanceSq);
        const shownNpcLabels = [];
        for (const { npc, x, y } of visibleNpcLabels) {
            const overlap = shownNpcLabels.some(label =>
                Math.abs(label.x - x) < 135 * scale && Math.abs(label.y - y) < 32 * scale
            );
            npc.labelEl.style.display = overlap ? 'none' : 'block';
            if (!overlap) {
                npc.labelEl.style.transform = `translate3d(${x}px, ${y}px, 0) translate(-50%, -100%) scale(${scale})`;
                shownNpcLabels.push({ x, y });
            }
        }
        for (const ent of this.drops.values()) {
            place(ent.labelEl, ent.root.position, 42);
        }

        for (let i = this.floatingTexts.length - 1; i >= 0; i--) {
            const ft = this.floatingTexts[i];
            ft.life += 0.016;
            const t = ft.life / ft.maxLife;
            if (t >= 1) {
                ft.el.remove();
                this.floatingTexts.splice(i, 1);
                continue;
            }
            ft.pos.y += 2.2;
            ft.el.style.opacity = String(1 - t);
            place(ft.el, ft.pos, 0);
        }
    }
}
