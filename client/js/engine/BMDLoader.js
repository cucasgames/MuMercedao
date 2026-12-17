import * as THREE from '../../vendor/three.module.js';

const bmdCache = new Map();
const textureCache = new Map();
const texLoader = new THREE.TextureLoader();

function bmdAngleToQuaternion(rx, ry, rz) {
    const hx = rx * 0.5, hy = ry * 0.5, hz = rz * 0.5;
    const sx = Math.sin(hx), cx = Math.cos(hx);
    const sy = Math.sin(hy), cy = Math.cos(hy);
    const sz = Math.sin(hz), cz = Math.cos(hz);
    return new THREE.Quaternion(
        sx * cy * cz - cx * sy * sz,
        cx * sy * cz + sx * cy * sz,
        cx * cy * sz - sx * sy * cz,
        cx * cy * cz + sx * sy * sz,
    ).normalize();
}

function readAscii(view, offset, length) {
    const bytes = new Uint8Array(view.buffer, view.byteOffset + offset, length);
    let end = bytes.indexOf(0);
    if (end === -1) end = length;
    let out = '';
    for (let i = 0; i < end; i++) out += String.fromCharCode(bytes[i]);
    return out;
}

export function parseBMD(buffer, { maxActions = 320, bindPoseOnly = false } = {}) {
    const view = new DataView(buffer);
    if (readAscii(view, 0, 3) !== 'BMD') throw new Error('Invalid BMD header');
    let off = 4;
    const name = readAscii(view, off, 32); off += 32;
    const meshCount = view.getUint16(off, true); off += 2;
    const boneCount = view.getUint16(off, true); off += 2;
    const actionCount = view.getUint16(off, true); off += 2;

    const meshes = [];
    for (let m = 0; m < meshCount; m++) {
        const nv = view.getInt16(off, true); off += 2;
        const nn = view.getInt16(off, true); off += 2;
        const nt = view.getInt16(off, true); off += 2;
        const ntri = view.getInt16(off, true); off += 2;
        const textureIndex = view.getInt16(off, true); off += 2;

        const vertices = new Array(nv);
        for (let i = 0; i < nv; i++) {
            const node = view.getInt16(off, true);
            const x = view.getFloat32(off + 4, true);
            const y = view.getFloat32(off + 8, true);
            const z = view.getFloat32(off + 12, true);
            vertices[i] = { node, x, y, z };
            off += 16;
        }

        const normals = new Array(nn);
        for (let i = 0; i < nn; i++) {
            const nx = view.getFloat32(off + 4, true);
            const ny = view.getFloat32(off + 8, true);
            const nz = view.getFloat32(off + 12, true);
            normals[i] = { nx, ny, nz };
            off += 20;
        }

        const texCoords = new Array(nt);
        for (let i = 0; i < nt; i++) {
            texCoords[i] = { u: view.getFloat32(off, true), v: view.getFloat32(off + 4, true) };
            off += 8;
        }

        const triangles = new Array(ntri);
        for (let i = 0; i < ntri; i++) {
            const polygon = view.getUint8(off);
            triangles[i] = {
                polygon,
                v: [view.getInt16(off + 2, true), view.getInt16(off + 4, true), view.getInt16(off + 6, true), view.getInt16(off + 8, true)],
                n: [view.getInt16(off + 10, true), view.getInt16(off + 12, true), view.getInt16(off + 14, true), view.getInt16(off + 16, true)],
                t: [view.getInt16(off + 18, true), view.getInt16(off + 20, true), view.getInt16(off + 22, true), view.getInt16(off + 24, true)],
            };
            off += 64;
        }

        const texturePath = readAscii(view, off, 32); off += 32;
        meshes.push({ textureIndex, vertices, normals, texCoords, triangles, texturePath });
    }

    const actions = [];
    for (let a = 0; a < actionCount; a++) {
        const numKeys = view.getInt16(off, true); off += 2;
        const lockPositions = view.getUint8(off) > 0; off += 1;
        if (lockPositions) off += numKeys * 12;
        actions.push({ numKeys, lockPositions });
    }

    const keepActions = Math.min(actionCount, maxActions);
    const bones = [];
    for (let b = 0; b < boneCount; b++) {
        const isDummy = view.getUint8(off) > 0; off += 1;
        if (isDummy) {
            bones.push({ name: `dummy_${b}`, parent: -1, isDummy: true, matrixes: [] });
            continue;
        }
        const bname = readAscii(view, off, 32); off += 32;
        const parent = view.getInt16(off, true); off += 2;
        const matrixes = [];
        for (let a = 0; a < actionCount; a++) {
            const keys = actions[a].numKeys;
            if (keys <= 0) {
                if (a < keepActions) matrixes.push({ pos: [[0, 0, 0]], quat: [[0, 0, 0, 1]] });
                continue;
            }
            if ((bindPoseOnly && a > 0) || a >= keepActions) {
                off += keys * 24;
                continue;
            }
            if (bindPoseOnly) {
                const px = view.getFloat32(off, true), py = view.getFloat32(off + 4, true), pz = view.getFloat32(off + 8, true);
                off += keys * 12;
                const rx = view.getFloat32(off, true), ry = view.getFloat32(off + 4, true), rz = view.getFloat32(off + 8, true);
                off += keys * 12;
                const q = bmdAngleToQuaternion(rx, ry, rz);
                matrixes.push({ pos: [[px, py, pz]], quat: [[q.x, q.y, q.z, q.w]] });
            } else {
                const pos = new Array(keys);
                for (let k = 0; k < keys; k++) {
                    pos[k] = [view.getFloat32(off, true), view.getFloat32(off + 4, true), view.getFloat32(off + 8, true)];
                    off += 12;
                }
                const quat = new Array(keys);
                for (let k = 0; k < keys; k++) {
                    const rx = view.getFloat32(off, true), ry = view.getFloat32(off + 4, true), rz = view.getFloat32(off + 8, true);
                    off += 12;
                    const q = bmdAngleToQuaternion(rx, ry, rz);
                    quat[k] = [q.x, q.y, q.z, q.w];
                }
                matrixes.push({ pos, quat });
            }
        }
        bones.push({ name: bname || `bone_${b}`, parent, isDummy: false, matrixes });
    }

    return { name, meshes, bones, actions: actions.slice(0, keepActions) };
}

export async function fetchBMD(url, opts = {}) {
    const key = `${url}|${opts.bindPoseOnly ? 1 : 0}|${opts.maxActions ?? 320}`;
    if (bmdCache.has(key)) return bmdCache.get(key);
    const p = fetch(url)
        .then(r => {
            if (!r.ok) throw new Error(`HTTP ${r.status} for ${url}`);
            return r.arrayBuffer();
        })
        .then(buf => parseBMD(buf, opts));
    bmdCache.set(key, p);
    return p;
}

export function loadMuTexture(texName, baseDir, manifest) {
    const clean = (texName || '').replace(/\\/g, '/').split('/').pop().trim();
    const stem = clean.replace(/\.[^.]+$/, '').toLowerCase();
    const entry = manifest?.[clean.toLowerCase()] ?? manifest?.[stem];
    if (!entry) return { texture: null, alpha: false, additive: false };
    const fullUrl = `${baseDir}/${entry.file}`;
    if (!textureCache.has(fullUrl)) {
        const tex = texLoader.load(fullUrl);
        tex.wrapS = THREE.RepeatWrapping;
        tex.wrapT = THREE.RepeatWrapping;
        tex.flipY = false;
        tex.colorSpace = THREE.SRGBColorSpace;
        textureCache.set(fullUrl, tex);
    }
    return { texture: textureCache.get(fullUrl), alpha: !!entry.alpha, additive: !!entry.additive };
}

function buildMeshGeometry(bmdMesh, boneOffset = 0) {
    const positions = [];
    const normals = [];
    const uvs = [];
    const skinIndices = [];
    const skinWeights = [];

    const push = (vi, ni, ti) => {
        const v = bmdMesh.vertices[vi];
        const n = bmdMesh.normals[ni];
        const t = bmdMesh.texCoords[ti];
        if (!v || !n || !t) return;
        positions.push(v.x, v.y, v.z);
        normals.push(n.nx, n.ny, n.nz);
        uvs.push(t.u, t.v);
        skinIndices.push(Math.max(0, v.node + boneOffset), 0, 0, 0);
        skinWeights.push(1, 0, 0, 0);
    };

    for (const tri of bmdMesh.triangles) {
        push(tri.v[0], tri.n[0], tri.t[0]);
        push(tri.v[2], tri.n[2], tri.t[2]);
        push(tri.v[1], tri.n[1], tri.t[1]);
        if (tri.polygon === 4) {
            push(tri.v[0], tri.n[0], tri.t[0]);
            push(tri.v[2], tri.n[2], tri.t[2]);
            push(tri.v[3], tri.n[3], tri.t[3]);
        }
    }

    const geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.Float32BufferAttribute(positions, 3));
    geo.setAttribute('normal', new THREE.Float32BufferAttribute(normals, 3));
    geo.setAttribute('uv', new THREE.Float32BufferAttribute(uvs, 2));
    geo.setAttribute('skinIndex', new THREE.Uint16BufferAttribute(skinIndices, 4));
    geo.setAttribute('skinWeight', new THREE.Float32BufferAttribute(skinWeights, 4));
    return geo;
}

export function createMaterialForMesh(texPath, texBaseDir, manifest, { tint = 0xffffff, emissive = 0x000000, emissiveIntensity = 0 } = {}) {
    const cleanStem = (texPath || '').replace(/\\/g, '/').split('/').pop().replace(/\.[^.]+$/, '').toLowerCase();
    // Hide MU invisible particle/emitter helper boxes (BosBB.OZJ)
    if (cleanStem === 'bosbb' || cleanStem === 'posebox' || cleanStem === 'light01') {
        return new THREE.MeshBasicMaterial({ visible: false });
    }
    const { texture, alpha, additive } = loadMuTexture(texPath, texBaseDir, manifest);
    if (additive && texture) {
        return new THREE.MeshBasicMaterial({
            map: texture,
            color: tint,
            blending: THREE.AdditiveBlending,
            transparent: true,
            depthWrite: false,
            side: THREE.DoubleSide,
        });
    }
    const mat = new THREE.MeshLambertMaterial({
        map: texture || null,
        color: texture ? tint : 0xb0b4c0,
        emissive: emissive || 0x202024,
        emissiveIntensity: emissive ? emissiveIntensity : 0.28,
        side: THREE.DoubleSide,
    });
    if (alpha) {
        mat.alphaTest = 0.32;
        mat.transparent = false;
    }
    return mat;
}

export function buildSkeletonAndClips(bmd, { actionIds = null, fps = 16 } = {}) {
    const bmdBones = [];
    const usedNames = new Set();
    for (let i = 0; i < bmd.bones.length; i++) {
        const bone = new THREE.Bone();
        let bn = bmd.bones[i].name || `b_${i}`;
        if (usedNames.has(bn)) {
            let s = 1;
            while (usedNames.has(`${bn}_${s}`)) s++;
            bn = `${bn}_${s}`;
        }
        usedNames.add(bn);
        bone.name = bn;
        bmdBones.push(bone);
    }

    const rootBones = [];
    for (let i = 0; i < bmdBones.length; i++) {
        const p = bmd.bones[i].parent;
        if (p >= 0 && p < bmdBones.length) bmdBones[p].add(bmdBones[i]);
        else rootBones.push(bmdBones[i]);
    }

    let skeletonBones = bmdBones;
    let boneOffset = 0;
    let rootNode;
    if (rootBones.length > 1) {
        const arm = new THREE.Bone();
        arm.name = 'Armature';
        rootBones.forEach(rb => arm.add(rb));
        skeletonBones = [arm, ...bmdBones];
        boneOffset = 1;
        rootNode = arm;
    } else {
        rootNode = rootBones[0] || new THREE.Bone();
    }

    // Bind pose (action 0, frame 0)
    for (let i = 0; i < bmd.bones.length; i++) {
        const bb = bmd.bones[i];
        if (bb.isDummy || !bb.matrixes.length) continue;
        const m0 = bb.matrixes[0];
        if (m0.pos[0]) bmdBones[i].position.set(...m0.pos[0]);
        if (m0.quat[0]) bmdBones[i].quaternion.set(...m0.quat[0]);
    }

    const boneInverses = skeletonBones.map(() => new THREE.Matrix4());
    const skeleton = new THREE.Skeleton(skeletonBones, boneInverses);

    // Build AnimationClips
    const clips = new Map();
    const indices = actionIds || bmd.actions.map((_, idx) => idx);
    for (const a of indices) {
        const act = bmd.actions[a];
        if (!act || act.numKeys <= 1) continue;
        const tracks = [];
        for (let b = 0; b < bmd.bones.length; b++) {
            const bb = bmd.bones[b];
            if (bb.isDummy || !bb.matrixes[a]) continue;
            const mat = bb.matrixes[a];
            if (mat.pos.length < act.numKeys) continue;
            // Append wrap-around frame (copy of key 0) so MU loop cycles blend seamlessly without snapping!
            const totalKeys = act.numKeys + 1;
            const times = new Float32Array(totalKeys);
            const posVals = new Float32Array(totalKeys * 3);
            const quatVals = new Float32Array(totalKeys * 4);

            // Prevent root-motion drift ahead of entity shadow/collider on walk/run/attack clips
            let lockXY = false;
            if (b === 0) {
                if (act.lockPositions) {
                    lockXY = true;
                } else {
                    const p0x = mat.pos[0][0], p0y = mat.pos[0][1];
                    for (let k = 1; k < act.numKeys; k++) {
                        if (Math.hypot(mat.pos[k][0] - p0x, mat.pos[k][1] - p0y) > 12) {
                            lockXY = true;
                            break;
                        }
                    }
                }
            }

            for (let k = 0; k < totalKeys; k++) {
                const srcK = k < act.numKeys ? k : 0;
                times[k] = k / fps;
                posVals[k * 3] = lockXY ? mat.pos[0][0] : mat.pos[srcK][0];
                posVals[k * 3 + 1] = lockXY ? mat.pos[0][1] : mat.pos[srcK][1];
                posVals[k * 3 + 2] = mat.pos[srcK][2];
                quatVals[k * 4] = mat.quat[srcK][0];
                quatVals[k * 4 + 1] = mat.quat[srcK][1];
                quatVals[k * 4 + 2] = mat.quat[srcK][2];
                quatVals[k * 4 + 3] = mat.quat[srcK][3];
            }
            tracks.push(new THREE.VectorKeyframeTrack(`${bmdBones[b].name}.position`, times, posVals));
            tracks.push(new THREE.QuaternionKeyframeTrack(`${bmdBones[b].name}.quaternion`, times, quatVals));
        }
        if (tracks.length) {
            clips.set(a, new THREE.AnimationClip(`action_${a}`, act.numKeys / fps, tracks));
        }
    }

    return { rootNode, skeleton, bmdBones, boneOffset, clips };
}

export function buildAnimatedModel(bmd, texBaseDir, manifest, opts = {}) {
    const group = new THREE.Group();
    const { rootNode, skeleton, bmdBones, boneOffset, clips } = buildSkeletonAndClips(bmd, opts);
    group.add(rootNode);

    for (const bmdMesh of bmd.meshes) {
        const geo = buildMeshGeometry(bmdMesh, boneOffset);
        const mat = createMaterialForMesh(bmdMesh.texturePath, texBaseDir, manifest, opts);
        const sm = new THREE.SkinnedMesh(geo, mat);
        sm.bind(skeleton, new THREE.Matrix4());
        sm.frustumCulled = false;
        group.add(sm);
    }

    group.rotation.x = -Math.PI / 2;
    return { group, skeleton, bmdBones, boneOffset, clips };
}

export function createSkinnedMeshesForSkeleton(bmd, skeleton, boneOffset, texBaseDir, manifest, opts = {}) {
    const result = [];
    for (const bmdMesh of bmd.meshes) {
        const geo = buildMeshGeometry(bmdMesh, boneOffset);
        const mat = createMaterialForMesh(bmdMesh.texturePath, texBaseDir, manifest, opts);
        const sm = new THREE.SkinnedMesh(geo, mat);
        sm.bind(skeleton, new THREE.Matrix4());
        sm.frustumCulled = false;
        result.push(sm);
    }
    return result;
}

/**
 * Bake a BMD model's bind pose into plain static BufferGeometries (for fast InstancedMesh scenery).
 */
export function bakeStaticBMD(bmd, texBaseDir, manifest, { yUp = true } = {}) {
    // Compute world matrices for each bone in bind pose (action 0, frame 0)
    const boneCount = bmd.bones.length;
    const localMats = new Array(boneCount);
    const worldMats = new Array(boneCount);
    const pos = new THREE.Vector3();
    const quat = new THREE.Quaternion();
    const scl = new THREE.Vector3(1, 1, 1);

    for (let i = 0; i < boneCount; i++) {
        const m = new THREE.Matrix4();
        const bb = bmd.bones[i];
        if (!bb.isDummy && bb.matrixes.length && bb.matrixes[0].pos[0]) {
            const p = bb.matrixes[0].pos[0];
            const q = bb.matrixes[0].quat[0];
            pos.set(p[0], p[1], p[2]);
            quat.set(q[0], q[1], q[2], q[3]);
            m.compose(pos, quat, scl);
        }
        localMats[i] = m;
    }

    const computeWorld = (idx) => {
        if (worldMats[idx]) return worldMats[idx];
        const p = bmd.bones[idx]?.parent ?? -1;
        if (p >= 0 && p < boneCount && p !== idx) {
            worldMats[idx] = new THREE.Matrix4().multiplyMatrices(computeWorld(p), localMats[idx]);
        } else {
            worldMats[idx] = localMats[idx].clone();
        }
        return worldMats[idx];
    };
    for (let i = 0; i < boneCount; i++) computeWorld(i);

    // yUp=false keeps native MU Z-up space (for items attached directly to skeleton bones)
    const rotFix = yUp ? new THREE.Matrix4().makeRotationX(-Math.PI / 2) : new THREE.Matrix4();
    const parts = [];
    const vTmp = new THREE.Vector3();
    const nTmp = new THREE.Vector3();
    const normalMat = new THREE.Matrix3();

    for (const bmdMesh of bmd.meshes) {
        const positions = [];
        const normals = [];
        const uvs = [];
        const push = (vi, ni, ti) => {
            const v = bmdMesh.vertices[vi];
            const n = bmdMesh.normals[ni];
            const t = bmdMesh.texCoords[ti];
            if (!v || !n || !t) return;
            const bm = (v.node >= 0 && v.node < boneCount) ? worldMats[v.node] : localMats[0];
            vTmp.set(v.x, v.y, v.z);
            if (bm) vTmp.applyMatrix4(bm);
            vTmp.applyMatrix4(rotFix);
            positions.push(vTmp.x, vTmp.y, vTmp.z);

            nTmp.set(n.nx, n.ny, n.nz);
            if (bm) {
                normalMat.getNormalMatrix(bm);
                nTmp.applyMatrix3(normalMat);
            }
            nTmp.applyMatrix4(rotFix).normalize();
            normals.push(nTmp.x, nTmp.y, nTmp.z);
            uvs.push(t.u, t.v);
        };

        for (const tri of bmdMesh.triangles) {
            push(tri.v[0], tri.n[0], tri.t[0]);
            push(tri.v[2], tri.n[2], tri.t[2]);
            push(tri.v[1], tri.n[1], tri.t[1]);
            if (tri.polygon === 4) {
                push(tri.v[0], tri.n[0], tri.t[0]);
                push(tri.v[2], tri.n[2], tri.t[2]);
                push(tri.v[3], tri.n[3], tri.t[3]);
            }
        }
        if (!positions.length) continue;
        const geo = new THREE.BufferGeometry();
        geo.setAttribute('position', new THREE.Float32BufferAttribute(positions, 3));
        geo.setAttribute('normal', new THREE.Float32BufferAttribute(normals, 3));
        geo.setAttribute('uv', new THREE.Float32BufferAttribute(uvs, 2));
        const mat = createMaterialForMesh(bmdMesh.texturePath, texBaseDir, manifest);
        parts.push({ geometry: geo, material: mat });
    }
    return parts;
}
