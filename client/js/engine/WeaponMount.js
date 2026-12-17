// S22 swords extend along -Y. Rotate that axis into the hand's +Z
// before applying the shared weapon mount (-90 degrees around Y).
export function weaponRotation(item) {
    return [0, -Math.PI / 2, (item?.section === 0 || item?.key === '5:0') ? Math.PI / 2 : 0];
}
