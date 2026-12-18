import * as THREE from '../../vendor/three.module.js';
import { fetchBMD, buildSkeletonAndClips, bakeStaticBMD, buildAnimatedModel } from './BMDLoader.js?v=15';

const textureDir = 'assets/textures/skill';
const modelDir = 'assets/models/skill/';
const manifests = {}, libraries = {};
function json(url) {
    return fetch(url).then(r => {
        if (!r.ok) throw Error('HTTP ' + r.status + ' · ' + url);
        return r.json();
    });
}
function textures(folder="skill") {
    return manifests[folder] ??= json('assets/textures/'+folder+'_manifest.json?v=1').catch(e => {
        manifests[folder] = null;
        throw e;
    });
}

export function skillIcon(skill) {
    const id = skill?.iconNumber;
    // newui_skill00.OZJ has 25 columns of 20 × 28 pixels.
    if (!Number.isInteger(id) || id < 1 || id >= 450) return null;
    const icon = document.createElement('span');
    icon.className = 's22-skill-icon';
    icon.setAttribute('aria-hidden','true');
    icon.style.backgroundPosition = '-' + (id % 25 * 20) + 'px -' + (Math.floor(id / 25) * 28) + 'px';
    return icon;
}

export async function prepareSkillAssets(manager) {
    const [table, arrow, chain] = await Promise.all([
        textures(), fetchBMD(modelDir+'arrow01.bmd',{bindPoseOnly:true}),
        fetchBMD(modelDir+'chain_lightning_ani.bmd')
    ]);
    const group = new THREE.Group();
    for (const part of bakeStaticBMD(arrow,textureDir,table)) {
        group.add(new THREE.Mesh(part.geometry,part.material));
    }
    manager.arrowTemplate = group;
    const rig = buildSkeletonAndClips(chain,{fps:16});
    manager.chainClip = rig.clips.get(0);
    rig.skeleton.dispose();
}

export function tripleShot(manager, ev) {
    const start = manager.terrain.tileToWorld(ev.sx,ev.sy,110);
    const target = manager.terrain.tileToWorld(ev.tx,ev.ty,90);
    const offset = target.clone().sub(start);
    const side = new THREE.Vector3(-offset.z,0,offset.x).normalize();
    for (const direction of [-1,0,1]) {
        const end = target.clone().addScaledVector(side,direction*Math.min(75,offset.length()*.14));
        const mesh = manager.arrowTemplate.clone();
        mesh.position.copy(start);
        mesh.lookAt(end);
        manager.scene.add(mesh);
        manager.vfx.push({mesh,life:0,maxLife:.28,kind:'projectile',start,end});
    }
}

export async function modelRows(folder='skill', category='models') {
    if (category === 'textures') {
        return Object.entries(await textures(folder)).map(([name,t])=>({
            name, texture:t.file, description:t.alpha ? 'OZT · PNG' : 'OZJ · JPG'
        }));
    }
    const data = await (libraries[folder] ??= json('assets/data/'+folder+'_library.json?v=1').catch(e => {
        libraries[folder] = null;
        throw e;
    }));
    if (category === 'presets') {
        return Object.entries(data.presets).map(([name,p])=>({
            name, preset:name, texture:p.webTexture,
            description:[p.Name,p.Type === 0 ? 'Partículas' : 'Billboard',p.Duration+' s',
                         p.Looping ? 'Em ciclo' : 'Uma vez',p.webTexture].join(' · ')
        }));
    }
    const label = (n,one,many) => n + ' ' + (n===1 ? one : many);
    return Object.entries(data.models).map(([file,model])=>({
        name:file, file, folder, meshes:model.meshes,
        description:[model.meshes ? label(model.meshes,'malha','malhas') : 'Animação sem malha',label(model.bones,'osso','ossos'),
                     label(model.actions,'ação','ações'),label(model.frames,'quadro','quadros')].join(' · ')
    }));
}

export function effectPreset(file) {
    if (!/^[a-z0-9_ .-]+[.]ein$/i.test(file)) throw Error('Arquivo EIN inválido');
    return json('assets/data/effect/'+encodeURIComponent(file.slice(0,-4))+'.json?v=1');
}

// One on-demand viewer for the whole panel. Textures remain in BMDLoader's shared cache.
let renderer, current, revision = 0;
export function closeModel() {
    revision++;
    if (!current) return;
    cancelAnimationFrame(current.frame);
    current.mixer.stopAllAction();
    current.mesh.group.traverse(o=>{
        o.geometry?.dispose();
        o.material?.dispose?.();
    });
    current.mesh.skeleton.dispose();
    current.picker?.remove();
    renderer.domElement.remove();
    current.button.textContent = 'Ver modelo';
    current = null;
}

export async function previewModel(button, file, folder='skill') {
    const same = current?.button === button;
    closeModel();
    if (same) return;
    const id = revision;
    button.textContent = 'Carregando…';
    try {
        const [bmd,table] = await Promise.all([fetchBMD('assets/models/'+folder+'/'+file),textures(folder)]);
        if (id !== revision || !button.isConnected) {
            button.textContent = 'Ver modelo';
            return;
        }
        if (!renderer) {
            renderer = new THREE.WebGLRenderer({alpha:true,antialias:true});
            renderer.setSize(360,200,false);
            renderer.domElement.className = 'skill-viewer';
        }
        const scene = new THREE.Scene();
        const camera = new THREE.PerspectiveCamera(36,1.8,.01,100000);
        const mesh = buildAnimatedModel(bmd,'assets/textures/'+folder,table);
        const mixer = new THREE.AnimationMixer(mesh.group);
        current = {mesh,mixer,button};
        const clip = mesh.clips.values().next().value;
        if (clip) mixer.clipAction(clip).play();
        if (mesh.clips.size > 1) {
            const picker = document.createElement('select');
            picker.setAttribute('aria-label','Ação do modelo');
            picker.className = 'model-action';
            for (const [key,action] of mesh.clips) {
                picker.add(new Option('Ação ' + key + ' · ' + action.duration.toFixed(2) + ' s',String(key)));
            }
            picker.onchange = () => {
                mixer.stopAllAction();
                mixer.clipAction(mesh.clips.get(Number(picker.value))).reset().play();
            };
            current.picker = picker;
        }
        const pivot = new THREE.Group();
        pivot.add(mesh.group);
        scene.add(pivot,new THREE.HemisphereLight(0xffffff,0xbda688,2));
        const light = new THREE.DirectionalLight(0xffefd3,2);
        light.position.set(2,3,4);
        scene.add(light);
        mesh.group.updateMatrixWorld(true);
        const bounds = new THREE.Box3().setFromObject(mesh.group,true);
        const sphere = bounds.getBoundingSphere(new THREE.Sphere());
        if (!(sphere.radius>0 && Number.isFinite(sphere.radius))) throw Error('Sem geometria visível');
        mesh.group.position.sub(sphere.center);
        camera.position.set(0,.65,3.45).multiplyScalar(sphere.radius);
        camera.lookAt(0,0,0);
        button.after(renderer.domElement);
        if (current.picker) button.after(current.picker);
        button.textContent = 'Fechar modelo';
        let last = performance.now();
        const render = now => {
            if (revision!==id) return;
            if (!button.isConnected || !button.getClientRects().length) return closeModel();
            const dt = Math.min(.1,(now-last)/1000);
            last = now;
            mixer.update(dt);
            pivot.rotation.y += dt*.52;
            renderer.render(scene,camera);
            current.frame = requestAnimationFrame(render);
        };
        render(last);
    } catch (error) {
        if (revision===id) closeModel();
        button.textContent = 'Tentar novamente';
        console.warn(file,error);
    }
}
