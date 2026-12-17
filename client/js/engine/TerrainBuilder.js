import * as THREE from '../../vendor/three.module.js';
import { fetchBMD, bakeStaticBMD } from './BMDLoader.js?v=15';

export const TERRAIN_SIZE = 256;
export const TERRAIN_SCALE = 100;
export const TERRAIN_WORLD_SIZE = TERRAIN_SIZE * TERRAIN_SCALE;

function b64ToBytes(b64) {
    const bin = atob(b64);
    const out = new Uint8Array(bin.length);
    for (let i = 0; i < bin.length; i++) out[i] = bin.charCodeAt(i);
    return out;
}

const MU_TO_THREE_BASIS = new THREE.Matrix4().set(
    1, 0, 0, 0,
    0, 0, 1, 0,
    0, -1, 0, 0,
    0, 0, 0, 1,
);
const MU_TO_THREE_BASIS_INV = MU_TO_THREE_BASIS.clone().transpose();

function mapObjectAngleToQuaternion(axDeg, ayDeg, azDeg) {
    const x = THREE.MathUtils.degToRad(axDeg) * 0.5;
    const y = THREE.MathUtils.degToRad(ayDeg) * 0.5;
    const z = THREE.MathUtils.degToRad(azDeg) * 0.5;
    const sx = Math.sin(x), cx = Math.cos(x);
    const sy = Math.sin(y), cy = Math.cos(y);
    const sz = Math.sin(z), cz = Math.cos(z);
    const qMu = new THREE.Quaternion(
        sx * cy * cz - cx * sy * sz,
        cx * sy * cz + sx * cy * sz,
        cx * cy * sz - sx * sy * cz,
        cx * cy * cz + sx * sy * sz,
    ).normalize();

    const muMat = new THREE.Matrix4().makeRotationFromQuaternion(qMu);
    const threeMat = new THREE.Matrix4().copy(MU_TO_THREE_BASIS).multiply(muMat).multiply(MU_TO_THREE_BASIS_INV);
    return new THREE.Quaternion().setFromRotationMatrix(threeMat).normalize();
}

function loadImage(url) {
    return new Promise((resolve, reject) => {
        const img = new Image();
        img.onload = () => resolve(img);
        img.onerror = reject;
        img.src = url;
    });
}

async function buildTerrainAtlas(tileUrls) {
    const entries = Object.entries(tileUrls).map(([k, v]) => [parseInt(k, 10), v]);
    const loaded = new Map();
    await Promise.all(entries.map(async ([idx, url]) => {
        try {
            loaded.set(idx, await loadImage(url));
        } catch {}
    }));

    const maxIdx = Math.max(0, ...loaded.keys());
    const count = maxIdx + 1;
    const cols = Math.ceil(Math.sqrt(count));
    const rows = Math.ceil(count / cols);
    let cellSize = 64;
    for (const img of loaded.values()) {
        cellSize = Math.max(cellSize, img.width || 64, img.height || 64);
    }

    const canvas = document.createElement('canvas');
    canvas.width = cols * cellSize;
    canvas.height = rows * cellSize;
    const ctx = canvas.getContext('2d');
    ctx.imageSmoothingEnabled = false;

    for (const [idx, img] of loaded) {
        const col = idx % cols;
        const row = Math.floor(idx / cols);
        const cx = col * cellSize;
        const cy = row * cellSize;
        const w = img.width || 64;
        const h = img.height || 64;
        ctx.save();
        ctx.beginPath();
        ctx.rect(cx, cy, cellSize, cellSize);
        ctx.clip();
        for (let dy = 0; dy < cellSize; dy += h) {
            for (let dx = 0; dx < cellSize; dx += w) {
                ctx.drawImage(img, cx + dx, cy + dy);
            }
        }
        ctx.restore();
    }

    const texture = new THREE.CanvasTexture(canvas);
    texture.wrapS = THREE.ClampToEdgeWrapping;
    texture.wrapT = THREE.ClampToEdgeWrapping;
    texture.magFilter = THREE.LinearFilter;
    texture.minFilter = THREE.LinearFilter;
    texture.generateMipmaps = false;
    texture.flipY = false;
    texture.colorSpace = THREE.NoColorSpace;

    return { texture, cols, rows, count, cellSize, tileUvScale: 64 / cellSize };
}

const TERRAIN_VS = /* glsl */ `
varying vec3 vColor;
varying vec2 vWorldXZ;
void main() {
    vColor = color;
    vWorldXZ = position.xz;
    gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
}
`;

const TERRAIN_FS = /* glsl */ `
uniform sampler2D uAtlas;
uniform sampler2D uLayer1;
uniform sampler2D uLayer2;
uniform sampler2D uAlpha;
uniform float uAtlasCols;
uniform float uAtlasRows;
uniform float uAtlasCount;
uniform float uAtlasInset;
uniform float uTerrainSize;
uniform float uTerrainScale;
uniform float uTileUvScale;
uniform float uTime;
uniform vec3 uAmbientTint;

varying vec3 vColor;
varying vec2 vWorldXZ;

float sampleMap(sampler2D tex, vec2 tc) {
    return floor(texture2D(tex, (tc + 0.5) / uTerrainSize).r * 255.0 + 0.5);
}

vec4 sampleTile(float tileIndex, vec2 tileUv) {
    if (tileIndex < 0.0 || tileIndex >= uAtlasCount) return vec4(0.18, 0.24, 0.14, 1.0);
    float col = mod(tileIndex, uAtlasCols);
    float row = floor(tileIndex / uAtlasCols);
    vec2 uv = tileUv;
    if (abs(tileIndex - 5.0) < 0.5) {
        uv += vec2(uTime * 0.18, sin(uTime * 0.9 + tileUv.x * 0.7) * 0.08);
    }
    vec2 localUv = clamp(fract(uv * uTileUvScale), vec2(uAtlasInset), vec2(1.0 - uAtlasInset));
    return texture2D(uAtlas, (vec2(col, row) + localUv) / vec2(uAtlasCols, uAtlasRows));
}

void main() {
    vec2 raw = vWorldXZ / uTerrainScale;
    vec2 worldTile = vec2(raw.x, uTerrainSize - raw.y);
    vec2 tc = clamp(floor(worldTile + 0.0002), vec2(0.0), vec2(uTerrainSize - 1.0));
    vec2 f = worldTile - tc;

    vec2 tcX  = min(tc + vec2(1.0, 0.0), vec2(uTerrainSize - 1.0));
    vec2 tcY  = min(tc + vec2(0.0, 1.0), vec2(uTerrainSize - 1.0));
    vec2 tcXY = min(tc + vec2(1.0, 1.0), vec2(uTerrainSize - 1.0));

    float idx1 = sampleMap(uLayer1, tc);
    float idx2 = sampleMap(uLayer2, tc);
    float a1 = sampleMap(uAlpha, tc) / 255.0;
    float a2 = sampleMap(uAlpha, tcX) / 255.0;
    float a3 = sampleMap(uAlpha, tcXY) / 255.0;
    float a4 = sampleMap(uAlpha, tcY) / 255.0;
    float alpha = mix(mix(a1, a2, f.x), mix(a4, a3, f.x), f.y);

    bool l2Valid = (idx2 < 255.0) && (idx2 < uAtlasCount);
    vec3 col = sampleTile(idx1, worldTile).rgb;
    if (alpha > 0.001 && l2Valid) {
        col = mix(col, sampleTile(idx2, worldTile).rgb, alpha);
    }

    // Apply MU Lorencia baked vertex lightmap (with classic warm daylight brightness)
    vec3 lit = col * (vColor * 1.18 + vec3(0.26)) * uAmbientTint;
    gl_FragColor = vec4(lit, 1.0);
}
`;

const ROOF_OBJECT_TYPES = new Set([125, 126]); // HouseWall05, HouseWall06 (enterable building roofs)

export class LorenciaTerrain {
    constructor(data) {
        this.data = data;
        this.att = b64ToBytes(data.att);
        this.layer1 = b64ToBytes(data.layer1);
        this.layer2 = b64ToBytes(data.layer2);
        this.alpha = b64ToBytes(data.alpha);
        this.height = b64ToBytes(data.height);
        this.light = b64ToBytes(data.light);
        this.mesh = null;
        this.material = null;
        this.rootGroup = new THREE.Group();
        this.rootGroup.name = `terrain_${data.name || 'world'}`;
        this.objectsGroup = new THREE.Group();
        this.objectsGroup.name = `${data.name || 'lorencia'}_objects`;
        this.rootGroup.add(this.objectsGroup);
        this.roofBuildings = [];
        this.bridgeFlames = [];
        this.bridgeLights = [];
        this.nextLightUpdate = 0;
    }

    getHeightAt(tx, ty) {
        const x0 = Math.max(0, Math.min(255, Math.floor(tx)));
        const y0 = Math.max(0, Math.min(255, Math.floor(ty)));
        const x1 = Math.min(255, x0 + 1);
        const y1 = Math.min(255, y0 + 1);
        const fx = Math.max(0, Math.min(1, tx - x0));
        const fy = Math.max(0, Math.min(1, ty - y0));

        const h00 = this.height[y0 * 256 + x0] * 1.5;
        const h10 = this.height[y0 * 256 + x1] * 1.5;
        const h01 = this.height[y1 * 256 + x0] * 1.5;
        const h11 = this.height[y1 * 256 + x1] * 1.5;
        return (h00 * (1 - fx) + h10 * fx) * (1 - fy) + (h01 * (1 - fx) + h11 * fx) * fy;
    }

    isSafeZone(tx, ty) {
        const x = Math.max(0, Math.min(255, Math.floor(tx)));
        const y = Math.max(0, Math.min(255, Math.floor(ty)));
        return (this.att[y * 256 + x] & 0x01) !== 0;
    }

    tileToWorld(tx, ty, yOffset = 0) {
        return new THREE.Vector3(
            (tx + 0.5) * TERRAIN_SCALE,
            this.getHeightAt(tx, ty) + yOffset,
            TERRAIN_WORLD_SIZE - (ty + 0.5) * TERRAIN_SCALE,
        );
    }

    worldToTile(wx, wz) {
        return {
            x: wx / TERRAIN_SCALE - 0.5,
            y: (TERRAIN_WORLD_SIZE - wz) / TERRAIN_SCALE - 0.5,
        };
    }

    async buildMesh() {
        const S = TERRAIN_SIZE;
        const V = S + 1;
        const positions = new Float32Array(V * V * 3);
        const colors = new Float32Array(V * V * 3);

        for (let vy = 0; vy < V; vy++) {
            for (let vx = 0; vx < V; vx++) {
                const vi = vy * V + vx;
                const tx = Math.min(vx, S - 1);
                const ty = Math.min(vy, S - 1);
                const idx = ty * S + tx;
                positions[vi * 3] = vx * TERRAIN_SCALE;
                positions[vi * 3 + 1] = this.height[idx] * 1.5;
                positions[vi * 3 + 2] = TERRAIN_WORLD_SIZE - vy * TERRAIN_SCALE;
                colors[vi * 3] = this.light[idx * 3] / 255;
                colors[vi * 3 + 1] = this.light[idx * 3 + 1] / 255;
                colors[vi * 3 + 2] = this.light[idx * 3 + 2] / 255;
            }
        }

        const indices = new Uint32Array(S * S * 6);
        let ptr = 0;
        for (let ty = 0; ty < S; ty++) {
            for (let tx = 0; tx < S; tx++) {
                const v0 = ty * V + tx;
                const v1 = v0 + 1;
                const v2 = v0 + V + 1;
                const v3 = v0 + V;
                indices[ptr++] = v0; indices[ptr++] = v1; indices[ptr++] = v3;
                indices[ptr++] = v1; indices[ptr++] = v2; indices[ptr++] = v3;
            }
        }

        const geo = new THREE.BufferGeometry();
        geo.setAttribute('position', new THREE.BufferAttribute(positions, 3));
        geo.setAttribute('color', new THREE.BufferAttribute(colors, 3));
        geo.setIndex(new THREE.BufferAttribute(indices, 1));
        geo.computeVertexNormals();

        const atlas = await buildTerrainAtlas(this.data.tiles);
        const makeTex = (arr) => {
            const t = new THREE.DataTexture(arr, S, S, THREE.RedFormat, THREE.UnsignedByteType);
            t.minFilter = THREE.NearestFilter;
            t.magFilter = THREE.NearestFilter;
            t.needsUpdate = true;
            return t;
        };

        this.material = new THREE.ShaderMaterial({
            vertexShader: TERRAIN_VS,
            fragmentShader: TERRAIN_FS,
            vertexColors: true,
            uniforms: {
                uAtlas: { value: atlas.texture },
                uLayer1: { value: makeTex(this.layer1) },
                uLayer2: { value: makeTex(this.layer2) },
                uAlpha: { value: makeTex(this.alpha) },
                uAtlasCols: { value: atlas.cols },
                uAtlasRows: { value: atlas.rows },
                uAtlasCount: { value: atlas.count },
                uAtlasInset: { value: 0.5 / atlas.cellSize },
                uTerrainSize: { value: S },
                uTerrainScale: { value: TERRAIN_SCALE },
                uTileUvScale: { value: atlas.tileUvScale },
                uTime: { value: 0 },
                uAmbientTint: { value: this.data.mapId === 0
                    ? new THREE.Vector3(0.93, 0.85, 0.77)
                    : new THREE.Vector3(1, 1, 1) },
            },
        });

        this.mesh = new THREE.Mesh(geo, this.material);
        this.mesh.name = `${this.data.name || 'lorencia'}_terrain`;
        this.rootGroup.add(this.mesh);
        return this.mesh;
    }

    async loadObjects(onProgress = null) {
        const isLorencia = (this.data.mapId === 0);
        const texDir = this.data.objectTextureDir || 'assets/textures/object1';

        // Group placed objects by type for ultra-fast InstancedMesh rendering!
        const byType = new Map();
        for (const rec of this.data.objects) {
            const otype = rec[0];
            // Skip invisible helper boxes in Lorencia (PoseBox01 = 133, Light markers = 130..132)
            if (isLorencia && (otype === 133 || (otype >= 130 && otype <= 132))) continue;
            if (!this.data.objectModels[String(otype)]) continue;
            if (!byType.has(otype)) byType.set(otype, []);
            byType.get(otype).push(rec);
        }

        const types = Array.from(byType.keys());
        let done = 0;
        const mat4 = new THREE.Matrix4();
        const pos = new THREE.Vector3();
        const scl = new THREE.Vector3();
        const roofEntries = [];

        // Load in small concurrent batches so UI stays responsive
        const batchSize = 10;
        for (let i = 0; i < types.length; i += batchSize) {
            const batch = types.slice(i, i + batchSize);
            await Promise.all(batch.map(async (otype) => {
                const url = this.data.objectModels[String(otype)];
                const list = byType.get(otype);
                try {
                    const bmd = await fetchBMD(url, { bindPoseOnly: true });
                    const parts = bakeStaticBMD(bmd, texDir, this.data.objectTextures);
                    if (isLorencia && ROOF_OBJECT_TYPES.has(otype)) {
                        // Individual meshes for building roofs so they fade smoothly when player enters!
                        for (let k = 0; k < list.length; k++) {
                            const [, px, py, pz, ax, ay, az, sc] = list[k];
                            const grp = new THREE.Group();
                            grp.position.set(px, pz, TERRAIN_WORLD_SIZE - py);
                            grp.quaternion.copy(mapObjectAngleToQuaternion(ax, ay, az));
                            const s = Math.max(0.05, sc || 1.0);
                            grp.scale.set(s, s, s);
                            const mats = [];
                            for (const part of parts) {
                                const mat = part.material.clone();
                                const mesh = new THREE.Mesh(part.geometry, mat);
                                grp.add(mesh);
                                mats.push(mat);
                            }
                            this.objectsGroup.add(grp);
                            grp.updateMatrixWorld(true);
                            const box = new THREE.Box3().setFromObject(grp);
                            roofEntries.push({
                                grp,
                                mats,
                                cx: grp.position.x,
                                cz: grp.position.z,
                                box,
                            });
                        }
                    } else {
                        for (const part of parts) {
                            const im = new THREE.InstancedMesh(part.geometry, part.material, list.length);
                            for (let k = 0; k < list.length; k++) {
                                const [, px, py, pz, ax, ay, az, sc] = list[k];
                                pos.set(px, pz, TERRAIN_WORLD_SIZE - py);
                                const q = mapObjectAngleToQuaternion(ax, ay, az);
                                const s = Math.max(0.05, sc || 1.0);
                                scl.set(s, s, s);
                                mat4.compose(pos, q, scl);
                                im.setMatrixAt(k, mat4);
                            }
                            im.instanceMatrix.needsUpdate = true;
                            im.computeBoundingSphere();
                            this.objectsGroup.add(im);
                        }
                    }
                } catch {}
                done++;
                if (onProgress) onProgress(done, types.length);
            }));
        }

        // Cluster nearby roof pieces into enterable buildings (e.g., Lumen's Bar, West Tavern)
        this._buildRoofClusters(roofEntries);
        if (isLorencia && byType.has(80)) this._createBridgeLighting(byType.get(80), texDir);
        return this.objectsGroup;
    }

    _createBridgeLighting(bridges, textureDir) {
        const texture = new THREE.TextureLoader().load(`${textureDir}/bridge-flame.jpg`);
        texture.colorSpace = THREE.SRGBColorSpace;
        const material = new THREE.SpriteMaterial({
            map: texture, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
        });

        for (const [, x, y, z, ax, ay, az, scale] of bridges) {
            const rotation = mapObjectAngleToQuaternion(ax, ay, az);
            for (const offset of [-230, 215]) {
                // O guarda-corpo do Bridge01 se estende no eixo Z local do Three.js.
                const position = new THREE.Vector3(53, 109, offset)
                    .multiplyScalar(scale).applyQuaternion(rotation);
                position.add(new THREE.Vector3(x, z, TERRAIN_WORLD_SIZE - y));
                const sprite = new THREE.Sprite(material);
                sprite.position.copy(position);
                sprite.scale.set(100, 130, 1);
                this.objectsGroup.add(sprite);
                this.bridgeFlames.push({ sprite, phase: this.bridgeFlames.length * 1.9 });
            }
        }

        // Só as três luzes mais próximas afetam as malhas a cada quadro.
        for (let i = 0; i < 3; i++) {
            const light = new THREE.PointLight(0xff731d, 0, 350, 1.25);
            this.objectsGroup.add(light);
            this.bridgeLights.push(light);
        }
    }

    _updateBridgeLighting(elapsed, playerPosition) {
        for (const { sprite, phase } of this.bridgeFlames) {
            const flicker = Math.sin(elapsed * 9 + phase) * 0.09;
            sprite.scale.set(100 * (1 + flicker), 130 * (1 - flicker), 1);
        }
        if (!playerPosition || elapsed < this.nextLightUpdate || !this.bridgeLights.length) return;
        this.nextLightUpdate = elapsed + 0.15;
        const nearby = this.bridgeFlames
            .map(({ sprite }) => ({ position: sprite.position, distance: sprite.position.distanceToSquared(playerPosition) }))
            .filter(({ distance }) => distance < 1150 ** 2)
            .sort((a, b) => a.distance - b.distance)
            .slice(0, this.bridgeLights.length);
        this.bridgeLights.forEach((light, index) => {
            const flame = nearby[index];
            light.intensity = flame ? 450 : 0;
            if (flame) light.position.copy(flame.position);
        });
    }

    _buildRoofClusters(entries) {
        this.roofBuildings = [];
        const visited = new Array(entries.length).fill(false);
        const CLUSTER_DIST_SQ = 650 * 650; // ~6.5 tiles connects all tiles of the same building roof
        const DOOR_PAD = 65; // Start fading smoothly right at the doorway threshold

        for (let i = 0; i < entries.length; i++) {
            if (visited[i]) continue;
            visited[i] = true;
            const queue = [entries[i]];
            const cluster = [];
            while (queue.length > 0) {
                const cur = queue.shift();
                cluster.push(cur);
                for (let j = 0; j < entries.length; j++) {
                    if (visited[j]) continue;
                    const dx = entries[j].cx - cur.cx;
                    const dz = entries[j].cz - cur.cz;
                    if (dx * dx + dz * dz <= CLUSTER_DIST_SQ) {
                        visited[j] = true;
                        queue.push(entries[j]);
                    }
                }
            }

            let minX = Infinity, maxX = -Infinity, minZ = Infinity, maxZ = -Infinity;
            const groups = [];
            const materials = [];
            for (const item of cluster) {
                minX = Math.min(minX, item.box.min.x);
                maxX = Math.max(maxX, item.box.max.x);
                minZ = Math.min(minZ, item.box.min.z);
                maxZ = Math.max(maxZ, item.box.max.z);
                groups.push(item.grp);
                materials.push(...item.mats);
            }
            this.roofBuildings.push({
                minX: minX - DOOR_PAD,
                maxX: maxX + DOOR_PAD,
                minZ: minZ - DOOR_PAD,
                maxZ: maxZ + DOOR_PAD,
                groups,
                materials,
                opacity: 1.0,
            });
        }
    }

    hasOpaqueRoofAt(position) {
        return this.roofBuildings.some(roof =>
            roof.opacity > 0.5 &&
            position.x >= roof.minX && position.x <= roof.maxX &&
            position.z >= roof.minZ && position.z <= roof.maxZ
        );
    }

    update(elapsed, playerWorldPos = null, dt = 0.016) {
        if (this.bridgeFlames.length) this._updateBridgeLighting(elapsed, playerWorldPos);
        if (this.material) {
            this.material.uniforms.uTime.value = elapsed;
        }
        if (this.roofBuildings.length > 0) {
            const step = Math.min(1, Math.max(0.01, dt));
            for (const b of this.roofBuildings) {
                const inside = Boolean(
                    playerWorldPos &&
                    playerWorldPos.x >= b.minX && playerWorldPos.x <= b.maxX &&
                    playerWorldPos.z >= b.minZ && playerWorldPos.z <= b.maxZ
                );
                const target = inside ? 0.0 : 1.0;
                if (Math.abs(b.opacity - target) < 0.001) continue;

                const speed = inside ? 8.0 : 5.5;
                b.opacity += (target - b.opacity) * Math.min(1, step * speed);
                if (b.opacity < 0.02) b.opacity = 0.0;
                else if (b.opacity > 0.98) b.opacity = 1.0;

                const visible = b.opacity > 0.01;
                const fading = visible && b.opacity < 0.99;
                for (const g of b.groups) g.visible = visible;
                for (const m of b.materials) {
                    m.opacity = b.opacity;
                    if (m.transparent !== fading) {
                        m.transparent = fading;
                        m.depthWrite = !fading;
                        m.needsUpdate = true;
                    }
                }
            }
        }
    }
}
