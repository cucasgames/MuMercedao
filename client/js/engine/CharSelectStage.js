import * as THREE from '../../vendor/three.module.js';
import {
    fetchBMD,
    buildSkeletonAndClips,
    createSkinnedMeshesForSkeleton,
    bakeStaticBMD,
} from './BMDLoader.js?v=15';
import { weaponRotation } from './WeaponMount.js?v=2';
import { wizardFace, skullStaffPose } from './WizardGear.js?v=1';

import { loadCharacterWorld } from './CharacterWorld.js?v=3';

const STAGE_ORIGIN = new THREE.Vector3(0, -4000, 0);
const HERO_SLOT = { x: 0, z: -55, rotY: 0 };

const SELECT_ACTIONS = [1, 2, 4, 10, 13, 113, 155];

function findBone(bones, keywords, fallback = 0) {
    for (const kw of keywords) {
        const b = bones.find(x => x.name.toLowerCase().includes(kw));
        if (b) return b;
    }
    return bones[Math.min(fallback, bones.length - 1)] || null;
}

function makeGlow(level) {
    if (level >= 9) return { emissive: 0xffaa22, emissiveIntensity: 0.45 };
    if (level >= 7) return { emissive: 0x44aaff, emissiveIntensity: 0.35 };
    if (level >= 5) return { emissive: 0x225588, emissiveIntensity: 0.2 };
    return { emissive: 0x000000, emissiveIntensity: 0 };
}

export class CharSelectStage {
    constructor(scene, entities, gameDb, labelsContainer, onSelectChar, onConnectChar) {
        this.scene = scene;
        this.entities = entities;
        this.gameDb = gameDb;
        this.labelsContainer = labelsContainer;
        this.onSelectChar = onSelectChar;
        this.onConnectChar = onConnectChar;

        this.active = false;
        this.previewMode = false;
        this.selectedCharId = null;
        this.characters = [];
        this.heroEntries = []; // { char, root, holder, col, mixer, actions, labelEl, baseRotY, flourishUntil }
        this.previewEntry = null;

        this.root = new THREE.Group();
        this.root.position.copy(STAGE_ORIGIN);
        this.root.visible = false;
        this.scene.add(this.root);

        this.heroesGroup = new THREE.Group();
        this.root.add(this.heroesGroup);

        this.previewGroup = new THREE.Group();
        this.previewGroup.visible = false;
        this.root.add(this.previewGroup);

        this.fireLight = null;
        this.spotlightBeam = null;
        this.selectRing = null;
        this.propsLoaded = false;

        this.backdrop = new THREE.Group();
        this.root.add(this.backdrop);
        this._buildSanctuaryBase();
        // Keep lights, characters and selection indicators independent of the old scenery.
        for (const mesh of this.root.children.filter(child => child.isMesh && child !== this.spotlightBeam && child !== this.selectRing)) {
            this.backdrop.add(mesh);
        }
        for (const flame of this.flames) this.backdrop.add(flame.mesh);
        this.stageRevision = 0;
        this.previewRevision = 0;
    }

    _buildSanctuaryBase() {
        // O piso da cena alternativa só recebe textura se World94 falhar.
        this.sanctuaryFloorMaterial = new THREE.MeshLambertMaterial({ color: 0x9c9282 });
        const floor = new THREE.Mesh(
            new THREE.CylinderGeometry(720, 760, 40, 48),
            this.sanctuaryFloorMaterial,
        );
        floor.position.y = -20;
        this.root.add(floor);

        // Outer dark stone rim
        const rim = new THREE.Mesh(
            new THREE.TorusGeometry(715, 22, 12, 48).rotateX(Math.PI / 2),
            new THREE.MeshLambertMaterial({ color: 0x4b4338 }),
        );
        rim.position.y = 4;
        this.root.add(rim);

        // Subtle golden rune circle on floor
        const innerRune = new THREE.Mesh(
            new THREE.RingGeometry(460, 474, 48).rotateX(-Math.PI / 2),
            new THREE.MeshBasicMaterial({ color: 0xd4a44a, transparent: true, opacity: 0.32, side: THREE.DoubleSide, depthWrite: false }),
        );
        innerRune.position.y = 3;
        this.root.add(innerRune);

        // Warm central firelight + animated 3D campfire flames + cool rim moonlight
        this.fireLight = new THREE.PointLight(0xff9944, 3.4, 1500, 1.4);
        this.fireLight.position.set(0, 165, 195);
        this.root.add(this.fireLight);

        this.flames = [];
        const flameSpecs = [
            { r: 22, h: 68, x: 0, z: 200, col: 0xff6a00 },
            { r: 15, h: 52, x: -12, z: 204, col: 0xffaa22 },
            { r: 12, h: 42, x: 10, z: 196, col: 0xffe066 },
        ];
        for (const fs of flameSpecs) {
            const fm = new THREE.Mesh(
                new THREE.ConeGeometry(fs.r, fs.h, 8),
                new THREE.MeshBasicMaterial({ color: fs.col, transparent: true, opacity: 0.78, depthWrite: false }),
            );
            fm.position.set(fs.x, fs.h * 0.5 + 8, fs.z);
            this.root.add(fm);
            this.flames.push({ mesh: fm, baseH: fs.h, phase: Math.random() * 6.28 });
        }

        const frontKey = new THREE.PointLight(0xffe6b8, 2.2, 1800, 1.2);
        frontKey.position.set(0, 380, 520);
        this.root.add(frontKey);

        const backRim = new THREE.PointLight(0x6688dd, 1.8, 1800, 1.2);
        backRim.position.set(0, 320, -480);
        this.root.add(backRim);

        // Golden selection beam + rotating rune ring
        this.spotlightBeam = new THREE.Mesh(
            new THREE.CylinderGeometry(35, 92, 460, 24, 1, true),
            new THREE.MeshBasicMaterial({ color: 0xffd566, transparent: true, opacity: 0.16, side: THREE.DoubleSide, depthWrite: false }),
        );
        this.spotlightBeam.position.y = 230;
        this.spotlightBeam.visible = false;
        this.root.add(this.spotlightBeam);

        this.selectRing = new THREE.Mesh(
            new THREE.RingGeometry(52, 68, 32).rotateX(-Math.PI / 2),
            new THREE.MeshBasicMaterial({ color: 0xffd740, transparent: true, opacity: 0.9, side: THREE.DoubleSide, depthWrite: false }),
        );
        this.selectRing.position.y = 5;
        this.selectRing.visible = false;
        this.root.add(this.selectRing);
    }

    async _loadSanctuaryProps() {
        if (this.propsLoaded) return;
        this.propsLoaded = true;
        const cobble = new THREE.TextureLoader().load('assets/maps/world1/tiles/tile_3.jpg');
        cobble.wrapS = cobble.wrapT = THREE.RepeatWrapping;
        cobble.repeat.set(10, 10);
        cobble.colorSpace = THREE.SRGBColorSpace;
        this.sanctuaryFloorMaterial.map = cobble;
        this.sanctuaryFloorMaterial.needsUpdate = true;
        try {
            const objManifest = this.entities.terrain?.data?.objectTextures || {};
            const placeProp = async (bmdFile, x, y, z, rotY, scale) => {
                try {
                    const bmd = await fetchBMD(`assets/models/object1/${bmdFile}`, { bindPoseOnly: true });
                    const parts = bakeStaticBMD(bmd, 'assets/textures/object1', objManifest);
                    const g = new THREE.Group();
                    parts.forEach(p => g.add(new THREE.Mesh(p.geometry, p.material)));
                    g.position.set(x, y, z);
                    g.rotation.y = rotY;
                    g.scale.setScalar(scale);
                    this.backdrop.add(g);
                } catch {}
            };

            await Promise.all([
                placeProp('bonfire01.bmd', 0, 0, 200, 0, 1.1),
                placeProp('stonestatue01.bmd', 0, 0, -340, 0, 1.4),
                placeProp('streetlight01.bmd', -340, 0, -240, 0.4, 1.15),
                placeProp('streetlight01.bmd', 340, 0, -240, -0.4, 1.15),
                placeProp('streetlight01.bmd', -540, 0, 40, 1.1, 1.1),
                placeProp('streetlight01.bmd', 540, 0, 40, -1.1, 1.1),
            ]);
        } catch {}
    }

    async show(characters) {
        this.active = true;
        this.previewMode = false;
        this.root.visible = false;
        this._clearPreview();
        this.heroesGroup.visible = true;
        this.previewGroup.visible = false;
        this.labelsContainer.classList.remove('hidden');

        const revision = ++this.stageRevision;
        if (!this.worldPromise) {
            this.worldPromise = loadCharacterWorld().then(world => {
                world.terrain.rootGroup.visible = false;
                this.scene.add(world.terrain.rootGroup);
                return world;
            }).catch(error => {
                console.warn('World94 indisponível:', error);
                this.worldPromise = null;
                return null;
            });
        }
        const world = await this.worldPromise;
        if (revision !== this.stageRevision) return;
        this.world = world;
        this.root.visible = true;
        this.backdrop.visible = !world;
        this.fireLight.visible = !world;
        this.root.position.copy(world?.pedestal || STAGE_ORIGIN);
        if (world) world.terrain.rootGroup.visible = true;
        else this._loadSanctuaryProps();
        await this.setCharacters(characters, revision);
    }

    hide() {
        this.stageRevision++;
        this.previewRevision++;
        if (this.world) this.world.terrain.rootGroup.visible = false;
        if (this.camera) {
            this.camera.fov = this.originalFov;
            this.camera.updateProjectionMatrix();
            this.camera = null;
        }
        this.active = false;
        this.previewMode = false;
        this.root.visible = false;
        this.labelsContainer.classList.add('hidden');
        this._clearHeroes();
        this._clearPreview();
    }

    async setCharacters(characters, revision) {
        this.characters = characters || [];
        this._clearHeroes();

        for (const ch of this.characters) {
            const slot = this.world ? { x: 0, z: 0, rotY: this.world.facing } : HERO_SLOT;
            const entry = await this._spawnHeroMesh(ch, slot, new THREE.Group(), false);
            if (revision !== this.stageRevision) return;
            this.heroesGroup.add(entry.root);
            entry.root.visible = false;
            this.heroEntries.push(entry);
        }

        if (this.heroEntries.length > 0) {
            const keep = this.heroEntries.find(e => e.char.id === this.selectedCharId) || this.heroEntries[0];
            this.selectChar(keep.char.id, false);
        } else {
            this.selectedCharId = null;
            this.spotlightBeam.visible = false;
            this.selectRing.visible = false;
            if (this.onSelectChar) this.onSelectChar(null);
        }
    }

    async showCreatePreview(classId, appearance) {
        this.previewMode = true;
        this.heroesGroup.visible = false;
        this.previewGroup.visible = true;
        this.labelsContainer.classList.add('hidden');
        this._clearPreview();

        const cls = this.gameDb.classes[String(classId)] || this.gameDb.classes['1'];
        const sw = cls.starterWeapon || [0, 1];
        const fakeChar = {
            id: -1,
            previewBody: cls.appearanceStages?.includes(appearance) ? appearance : cls.body,
            name: cls.name,
            classId: cls.id,
            level: 1,
            resets: 0,
            equipment: { weapon: { key: `${sw[0]}:${sw[1]}`, level: 3 } },
        };
        const revision = ++this.previewRevision;
        const slot = this.world ? { x: 0, z: 0, rotY: this.world.facing } : { x: -120, z: 35, rotY: 0.2 };
        const entry = await this._spawnHeroMesh(fakeChar, slot, new THREE.Group(), false);
        if (revision !== this.previewRevision || !this.previewMode) {
            this._disposePreview(entry);
            return;
        }
        this.previewEntry = entry;
        this.previewGroup.add(entry.root);
        this.spotlightBeam.position.set(slot.x, 230, slot.z);
        this.spotlightBeam.visible = !this.world;
        this.selectRing.position.set(slot.x, 5, slot.z);
        this.selectRing.visible = !this.world;
    }


    exitCreatePreview() {
        this.previewRevision++;
        this.previewMode = false;
        this._clearPreview();
        this.previewGroup.visible = false;
        this.heroesGroup.visible = true;
        this.labelsContainer.classList.remove('hidden');
        if (this.selectedCharId) this.selectChar(this.selectedCharId, false);
        else {
            this.spotlightBeam.visible = false;
            this.selectRing.visible = false;
        }
    }

    async _spawnHeroMesh(ch, slot, parentGroup, createLabel) {
        const root = new THREE.Group();
        root.position.set(slot.x, 0, slot.z);
        parentGroup.add(root);

        const holder = new THREE.Group();
        holder.rotation.y = slot.rotY;
        root.add(holder);

        const { rootNode, skeleton, bmdBones, boneOffset, clips } = buildSkeletonAndClips(
            this.entities.playerSkeletonBmd,
            { actionIds: SELECT_ACTIONS, fps: 9 },
        );
        const rigGroup = new THREE.Group();
        rigGroup.add(rootNode);
        rigGroup.rotation.x = -Math.PI / 2;
        rigGroup.scale.setScalar(1.12);
        holder.add(rigGroup);

        const mixer = new THREE.AnimationMixer(rigGroup);
        const actions = new Map();
        for (const [aid, clip] of clips) {
            const a = mixer.clipAction(clip);
            a.timeScale = aid <= 10 ? 0.65 : 1.1;
            actions.set(aid, a);
        }

        const cls = this.gameDb.classes[String(ch.classId)] || { body: 1, name: 'Hero' };
        const bodyIdx = String(ch.previewBody || cls.body || 1).padStart(2, '0');
        const eq = ch.equipment || {};

        const staff = bodyIdx === '01' && eq.weapon?.key === '5:0';
        const armorSlots = [
            ...(bodyIdx === '01' && eq.helm?.key === '7:2' ? [['face', null]] : []),
            ['helm', `assets/models/player/helmclass${bodyIdx}.bmd`],
            ['armor', `assets/models/player/armorclass${bodyIdx}.bmd`],
            ['pants', `assets/models/player/pantclass${bodyIdx}.bmd`],
            ['gloves', `assets/models/player/gloveclass${bodyIdx}.bmd`],
            ['boots', `assets/models/player/bootclass${bodyIdx}.bmd`],
        ];
        for (const [sname, fallback] of armorSlots) {
            const equipped = eq[sname];
            const idef = equipped ? this.gameDb.items[equipped.key] : null;
            const url = (idef && idef.model) ? idef.model : fallback;
            const glow = equipped ? makeGlow(equipped.level || 0) : {};
            try {
                const bmd = sname === 'face' ? await wizardFace() : await fetchBMD(url, { bindPoseOnly: true });
                const meshes = createSkinnedMeshesForSkeleton(
                    bmd, skeleton, boneOffset,
                    'assets/textures/player', this.entities.playerManifest, glow,
                );
                meshes.forEach(m => rigGroup.add(m));
            } catch {}
        }

        const rHand = findBone(bmdBones, ['r hand', 'hand_r', 'r_hand'], 28);
        const lHand = findBone(bmdBones, ['l hand', 'hand_l', 'l_hand'], 37);
        const back = findBone(bmdBones, ['spine1', 'spine', 'chest'], 18);

        let grip = null;
        const attach = async (sname, bone, rot, pos) => {
            const equipped = eq[sname];
            if (!equipped || !bone) return;
            const idef = this.gameDb.items[equipped.key];
            if (!idef || !idef.model) return;
            try {
                const bmd = await fetchBMD(idef.model, { bindPoseOnly: true });
                const parts = bakeStaticBMD(bmd, 'assets/textures/item', this.entities.itemManifest, { yUp: false });
                const g = new THREE.Group();
                const glow = makeGlow(equipped.level || 0);
                for (const part of parts) {
                    if (glow.emissive) {
                        part.material = part.material.clone();
                        part.material.emissive.setHex(glow.emissive);
                        part.material.emissiveIntensity = glow.emissiveIntensity;
                    }
                    g.add(new THREE.Mesh(part.geometry, part.material));
                }
                g.rotation.set(...rot);
                g.position.set(...pos);
                bone.add(g);
                if (staff && sname === 'weapon') grip = skullStaffPose(g, lHand);
            } catch {}
        };

        await attach('weapon', rHand, weaponRotation(this.gameDb.items[eq.weapon?.key]), [0, 0, 0]);
        if (staff && !eq.wing) {
            await attach('shield', back, [0, 0, -Math.PI / 2], [0, -9, -11]);
        } else {
            await attach('shield', lHand, [0, Math.PI / 2, 0], [0, 0, 0]);
        }
        await attach('wing', back, [0, 0, 0], [0, 12, -18]);

        // Shadow & click collider
        const shadow = new THREE.Mesh(
            new THREE.CircleGeometry(52, 20).rotateX(-Math.PI / 2),
            new THREE.MeshBasicMaterial({ color: 0x000000, transparent: true, opacity: 0.48, depthWrite: false }),
        );
        shadow.position.y = 4;
        root.add(shadow);

        const col = new THREE.Mesh(
            new THREE.CylinderGeometry(64, 64, 215, 10),
            new THREE.MeshBasicMaterial({ visible: false }),
        );
        col.position.y = 108;
        col.userData = { kind: 'char_slot', charId: ch.id };
        root.add(col);

        const isFem = ch.classId === 2 || ch.classId === 5;
        const idleId = staff ? 13 : (ch.classId === 0 || ch.classId === 5) ? 10 : (eq.weapon ? 4 : (isFem ? 2 : 1));
        const idleAct = actions.get(idleId) || actions.get(1);
        if (idleAct) idleAct.play();

        let labelEl = null;
        if (createLabel) {
            labelEl = document.createElement('div');
            labelEl.className = 'cs-hero-badge';
            const resetsTxt = ch.resets > 0 ? ` · ${ch.resets}R` : '';
            labelEl.innerHTML = `
                <div class="cs-badge-name">${ch.name}</div>
                <div class="cs-badge-meta">${cls.name} · Lv.${ch.level}${resetsTxt}</div>
            `;
            labelEl.addEventListener('click', () => this.selectChar(ch.id, true));
            labelEl.addEventListener('dblclick', () => {
                this.selectChar(ch.id, false);
                if (this.onConnectChar) this.onConnectChar(ch.id);
            });
            this.labelsContainer.appendChild(labelEl);
        }

        return {
            char: ch, root, holder, col, mixer, actions, idleId, grip, currentAct: idleId,
            labelEl, baseRotY: slot.rotY, flourishUntil: 0,
        };
    }

    selectChar(charId, playFlourish = true) {
        this.selectedCharId = charId;
        let selectedEntry = null;
        for (const e of this.heroEntries) {
            const isSel = e.char.id === charId;
            e.root.visible = isSel;
            if (isSel) selectedEntry = e;
        }
        if (selectedEntry) {
            this.spotlightBeam.position.set(selectedEntry.root.position.x, 230, selectedEntry.root.position.z);
            this.spotlightBeam.visible = !this.world;
            this.selectRing.position.set(selectedEntry.root.position.x, 5, selectedEntry.root.position.z);
            this.selectRing.visible = !this.world;

            if (playFlourish) {
                const isCaster = selectedEntry.char.classId === 0 || selectedEntry.char.classId === 2 || selectedEntry.char.classId === 5;
                const flId = isCaster ? 155 : 113;
                this._switchAction(selectedEntry, flId);
                selectedEntry.flourishUntil = performance.now() + 900;
            }
            if (this.onSelectChar) this.onSelectChar(selectedEntry.char);
        }
    }

    _switchAction(entry, actionId) {
        if (entry.currentAct === actionId) return;
        const next = entry.actions.get(actionId) || entry.actions.get(entry.idleId);
        if (!next) return;
        const prev = entry.actions.get(entry.currentAct);
        if (prev && prev !== next) prev.fadeOut(0.14);
        next.reset().fadeIn(0.14).play();
        entry.currentAct = actionId;
    }

    handleCanvasClick(raycaster, isDoubleClick = false) {
        if (!this.active || this.previewMode) return false;
        const cols = this.heroEntries.filter(e => e.root.visible).map(e => e.col);
        const hits = raycaster.intersectObjects(cols, false);
        if (hits.length > 0) {
            const cid = hits[0].object.userData.charId;
            if (isDoubleClick || cid === this.selectedCharId) {
                if (isDoubleClick && this.onConnectChar) this.onConnectChar(cid);
                else this.selectChar(cid, true);
            } else {
                this.selectChar(cid, true);
            }
            return true;
        }
        return false;
    }

    update(dt, t, camera) {
        if (!this.active) return;
        const now = performance.now();

        // Warm campfire flicker + live 3D flames
        if (this.fireLight) {
            this.fireLight.intensity = 3.2 + Math.sin(t * 7.5) * 0.45 + Math.cos(t * 13.0) * 0.2;
        }
        if (this.flames) {
            for (const f of this.flames) {
                const sy = 0.85 + Math.sin(t * 11 + f.phase) * 0.22;
                const sxz = 0.9 + Math.cos(t * 9 + f.phase) * 0.12;
                f.mesh.scale.set(sxz, sy, sxz);
                f.mesh.rotation.y += dt * 1.4;
            }
        }
        if (this.selectRing.visible) {
            this.selectRing.rotation.y += dt * 1.1;
        }

        if (!this.camera) {
            this.camera = camera;
            this.originalFov = camera.fov;
        }
        if (this.world) {
            this.world.frame(camera, this.previewMode);
            this.world.terrain.update(t);
        } else {
            const camX = STAGE_ORIGIN.x + Math.sin(t * 0.16) * 28;
            const camY = STAGE_ORIGIN.y + (this.previewMode ? 175 : 235);
            const camZ = STAGE_ORIGIN.z + (this.previewMode ? 430 : 660);
            camera.position.lerp(new THREE.Vector3(camX, camY, camZ), 0.12);
            camera.lookAt(
                STAGE_ORIGIN.x + (this.previewMode ? -40 : 0),
                STAGE_ORIGIN.y + 92,
                STAGE_ORIGIN.z + 10,
            );

        }

        // Atualiza a animação do personagem em exibição.
        const w = window.innerWidth;
        const h = window.innerHeight;
        const tmp = new THREE.Vector3();

        for (const e of this.heroEntries) {
            if (e.flourishUntil > 0 && now >= e.flourishUntil) {
                e.flourishUntil = 0;
                this._switchAction(e, e.idleId);
            }
            if (e.root.visible) {
                e.mixer.update(dt);
                e.grip?.(e.currentAct === 13);
            }
            if (e.labelEl && !this.previewMode) {
                tmp.copy(STAGE_ORIGIN).add(e.root.position);
                tmp.y += 235;
                tmp.project(camera);
                if (tmp.z > 1) {
                    e.labelEl.style.display = 'none';
                } else {
                    e.labelEl.style.display = 'block';
                    const sx = (tmp.x * 0.5 + 0.5) * w;
                    const sy = (-tmp.y * 0.5 + 0.5) * h;
                    e.labelEl.style.transform = `translate3d(${sx}px, ${sy}px, 0) translate(-50%, -100%)`;
                }
            }
        }

        if (this.previewEntry && this.previewMode) {
            this.previewEntry.holder.rotation.y += dt * 0.55;
            this.previewEntry.mixer.update(dt);
            this.previewEntry.grip?.(this.previewEntry.currentAct === 13);
        }
    }

    _clearHeroes() {
        for (const e of this.heroEntries) {
            this.heroesGroup.remove(e.root);
            e.labelEl?.remove();
        }
        this.heroEntries = [];
    }

    _disposePreview(entry) {
        entry.mixer.stopAllAction();
        entry.mixer.uncacheRoot(entry.mixer.getRoot());
        const rigs = new Set();
        entry.root.traverse(obj => {
            if (obj.skeleton) rigs.add(obj.skeleton);
            obj.geometry?.dispose();
            obj.material?.dispose?.();
        });
        for (const rig of rigs) rig.dispose();
    }

    _clearPreview() {
        if (this.previewEntry) {
            this.previewGroup.remove(this.previewEntry.root);
            this._disposePreview(this.previewEntry);
            this.previewEntry = null;
        }
    }
}
