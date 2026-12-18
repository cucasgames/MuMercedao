import { effectPreset, modelRows, previewModel, closeModel, skillIcon } from './engine/SkillAssets.js?v=3';
const $ = id => document.getElementById(id);
const cache = new Map();
const labels = {
    DamageMin:'Ataque mín.', DamageMax:'Ataque máx.', Defense:'Defesa', AttackSpeed:'Velocidade',
    Durability:'Durabilidade base', MagicPower:'Poder mágico', ReqStrength:'FOR', ReqDexterity:'AGI',
    ReqEnergy:'ENE', ReqVitality:'VIT', ReqCommand:'CMD', ReqLevel:'Nível', SkillIndex:'Skill',
    TwoHand:'Duas mãos', Damage:'Dano base', Mana:'MP', AG:'AG', Distance:'Alcance',
};

export function reference(client, name) {
    if (!cache.has(name)) {
        const request = client.getAssetJson('assets/data/s22-' + name + (name==='local' ? '.json?v=2' : '.json?v=1'))
            .catch(error => { cache.delete(name); throw error; });
        cache.set(name, request);
    }
    return cache.get(name);
}

export function addLocalLines(group, row) {
    if (!row) return;
    const colors = ['#eee','#70baff','#ff7970','#ffd600'];
    for (const [line,code] of row.lines || []) group([line],colors[code] || '#eee');
    if (row.seconds) group(['Duração: ' + row.seconds + ' s'],'#70baff');
    if (row.sets?.length) group(['Conjuntos possíveis: ' + row.sets.join(', ')],'#84e4b1');
}

export function bindGuide(client) {
    const panel = $('win-guide'), select = $('guide-category'), query = $('guide-search');
    const list = $('guide-results'), count = $('guide-count'), more = $('guide-more');
    let current = [], found = [], loaded = 0, revision = 0;
    const normalize = s => s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
    function append() {
        for (const row of found.slice(loaded,loaded+30)) {
            const article = document.createElement('article');
            const group = (lines, color) => {
                const el = document.createElement('div');
                el.textContent = lines.filter(Boolean).join('\n');
                if (color) el.style.color = color;
                if (el.textContent) article.append(el);
            };
            group([row.name + (row.id ? '  ·  ' + row.id : '')],'#ffd777');
            group([row.description,row.learn]);
            const active = select.value === 'skills' && client.gameDb?.skills[row.id];
            if (row.file && row.meshes) {
                const btn = document.createElement('button');
                btn.className = 'model-link';
                btn.textContent = 'Ver modelo';
                btn.onclick = () => previewModel(btn,row.file,row.folder);
                article.append(btn);
            }
            if (row.texture) {
                const details = document.createElement('details');
                const summary = document.createElement('summary');
                summary.textContent = row.preset ? 'Ver texturas do efeito' : 'Ver textura';
                details.append(summary);
                details.ontoggle = async () => {
                    if (!details.open || details.dataset.loaded) return;
                    details.dataset.loaded = '1';
                    try {
                        const files = new Set([row.texture]);
                        function collect(node) {
                            files.add(node.webTexture);
                            node.Children?.forEach(collect);
                        }
                        if (row.preset) collect(await effectPreset(row.preset));
                        for (const file of files) {
                            const img = document.createElement('img');
                            img.alt = img.title = file;
                            img.style.cssText = 'max-width:100%;max-height:180px;background:#111';
                            img.src = 'assets/textures/effect/'+file;
                            details.append(img);
                        }
                    } catch {
                        summary.textContent = 'Falha ao carregar. Tentar novamente';
                        delete details.dataset.loaded;
                    }
                };
                article.append(details);
            }
            const icon = skillIcon(active);
            if (icon) article.firstElementChild.prepend(icon);
            if (active) group(['Servidor · ' + active.mp + ' MP · ' + active.ag + ' AG · dano base ' + active.baseDmg], '#84e4b1');
            if (row.stats) group([(active ? 'Cliente S22 · ' : '') + Object.entries(row.stats).filter(([key,v]) => v || (active && ['Mana','Damage','AG'].includes(key)))
                .map(([key,value]) => key==='TwoHand' ? labels[key] : labels[key] + ' ' + value).join(' · ')]);
            addLocalLines(group,row);
            list.append(article);
            loaded++;
        }
        more.hidden = loaded >= found.length;
    }
    function search() {
        const q = normalize(query.value.trim());
        found = q ? current.filter(row => row.search.includes(q)) : current;
        count.textContent = found.length + ' de ' + current.length;
        closeModel();
        list.replaceChildren();
        list.scrollTop = loaded = 0;
        append();
    }
    async function load() {
        const id = ++revision, category = select.value;
        closeModel();
        list.replaceChildren();
        current = [];
        count.textContent = 'Carregando…';
        more.hidden = true;
        try {
            const guide = await reference(client,'guide');
            if (!select.dataset.ready) {
                for (const key of Object.keys(guide)) select.add(new Option(key,key));
                select.dataset.ready = '1';
            }
            const rows = category === 'models' ? await modelRows()
                : ['effects','textures','presets'].includes(category) ? await modelRows('effect',category)
                : guide[category] || await reference(client,category);
            if (id !== revision) return;
            current = rows.map(value => {
                const row = typeof value === 'string' ? {name:value} : value;
                return {...row,search:normalize([row.id,row.name,row.description,row.learn,row.sets,
                    ...(row.lines || []).map(line => line[0])].join(' '))};
            });
            search();
        } catch {
            if (id === revision) count.textContent = 'Falha ao carregar. Reabra o guia.';
        }
    }
    const toggle = () => {
        if (!panel.classList.toggle('hidden')) {
            load();
            query.focus();
        }
    };
    $('btn-guide').onclick = toggle;
    select.onchange = () => { query.value=''; load(); };
    query.oninput = search;
    more.onclick = append;
    panel.addEventListener('keydown', e => {
        if (e.key === 'Escape') { panel.classList.add('hidden'); e.target.blur(); }
        e.stopPropagation();
    });
    window.addEventListener('keydown', e => {
        if (e.key === 'F1' && client.selfChar && !$('hud').classList.contains('hidden')) {
            e.preventDefault();
            if (!e.repeat) toggle();
        }
    },true);
}
