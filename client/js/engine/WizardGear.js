import * as THREE from '../../vendor/three.module.js';
import { fetchBMD } from './BMDLoader.js?v=15';

// Pad Helm is an open shell. Fit the native wizard head under the brow.
export async function wizardFace() {
    const head = await fetchBMD('assets/models/player/helmclass01.bmd', { bindPoseOnly: true });
    return { ...head, meshes: head.meshes.map(mesh => ({
        ...mesh,
        // Bip01 Head uses X for height and Y for depth. Fit under the brow.
        vertices: mesh.vertices.map(v => ({ ...v, x: Math.min(16, v.x * 0.8), y: v.y * 0.75, z: v.z * 0.84 })),
    })) };
}

export function skullStaffPose(weapon, leftHand) {
    const base = weapon.quaternion.clone();
    const axis = new THREE.Vector3(0, -1, 0).applyQuaternion(base);
    const target = new THREE.Vector3();
    const correction = new THREE.Quaternion();
    return gripping => {
        weapon.quaternion.copy(base);
        if (!gripping) return;
        leftHand.getWorldPosition(target);
        weapon.parent.worldToLocal(target);
        correction.setFromUnitVectors(axis, target.normalize());
        weapon.quaternion.premultiply(correction);
    };
}
