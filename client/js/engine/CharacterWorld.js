import * as THREE from '../../vendor/three.module.js';
import { LorenciaTerrain } from './TerrainBuilder.js?v=15';

// Converte as coordenadas Z-up do arquivo de câmera do cliente S22.
function position(section, extent) {
    const point = new THREE.Vector3(section['Position X'], section['Position Z'],
        extent - section['Position Y']);
    if (!point.toArray().every(Number.isFinite)) throw new Error('Posição inválida em World94');
    return point;
}

export async function loadCharacterWorld() {
    const response = await fetch('assets/maps/charselect/terrain.json');
    if (!response.ok) throw new Error('World94 HTTP ' + response.status);
    const data = await response.json();
    const config = data.cameraConfig;
    const extent = data.size * data.scale;
    const pedestal = position(config['HERO POSITION'], extent);
    const eye = position(config['CAMERA POSITION'], extent);
    const target = pedestal.clone().add(new THREE.Vector3(0, 100, 0));
    const terrain = new LorenciaTerrain(data);
    await terrain.buildMesh();
    await terrain.loadObjects();
    return {
        terrain, pedestal,
        facing: Math.atan2(eye.x - pedestal.x, eye.z - pedestal.z),
        frame(camera, portrait) {
            camera.fov = config['CAMERA FOV'].FOV;
            camera.position.copy(eye);
            if (portrait) camera.position.lerp(target, 0.56);
            camera.lookAt(target);
            camera.updateProjectionMatrix();
        },
    };
}
