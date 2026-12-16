"""MU Online binary decryption utilities (MapFileDecrypt, BuxConvert, LEA-256, ModulusCryptor, BMD)."""

from __future__ import annotations
import struct
from typing import Tuple, List
from mu_sboxes import (
    CAST5_S1, CAST5_S2, CAST5_S3, CAST5_S4,
    CAST5_S5, CAST5_S6, CAST5_S7, CAST5_S8,
    MARS_SBOX,
)

MASK32 = 0xFFFFFFFF

XOR_KEY = bytes([
    0xD1, 0x73, 0x52, 0xF6, 0xD2, 0x9A, 0xCB, 0x27,
    0x3E, 0xAF, 0x59, 0x31, 0x37, 0xB3, 0xE7, 0xA2,
])
BUX_CODE = (0xFC, 0xCF, 0xAB)
MODULUS_KEY_1 = b"webzen#@!01webzen#@!01webzen#@!0"
LEA_KEY = bytes([
    0xCC, 0x50, 0x45, 0x13, 0xC2, 0xA6, 0x57, 0x4E,
    0xD6, 0x9A, 0x45, 0x89, 0xBF, 0x2F, 0xBC, 0xD9,
    0x39, 0xB3, 0xB3, 0xBD, 0x50, 0xBD, 0xCC, 0xB6,
    0x85, 0x46, 0xD1, 0xD6, 0x16, 0x54, 0xE0, 0x87,
])
LEA_DELTA = (
    0xC3EFE9DB, 0x44626B02, 0x79E27C8A, 0x78DF30EC,
    0x715EA49E, 0xC785DA0A, 0xE04EF22A, 0xE5C40957,
)


def rotl(x: int, n: int) -> int:
    n &= 31
    if n == 0:
        return x & MASK32
    return ((x << n) | (x >> (32 - n))) & MASK32


def rotr(x: int, n: int) -> int:
    n &= 31
    if n == 0:
        return x & MASK32
    return ((x >> n) | (x << (32 - n))) & MASK32


def map_file_decrypt(data: bytes) -> bytes:
    out = bytearray(len(data))
    w = 0x5E
    for i, b in enumerate(data):
        out[i] = ((b ^ XOR_KEY[i & 15]) - w) & 0xFF
        w = (b + 0x3D) & 0xFF
    return bytes(out)


def bux_convert(data: bytes) -> bytes:
    return bytes(b ^ BUX_CODE[i % 3] for i, b in enumerate(data))


# ---------------- LEA-256 ECB (BMD 0x0F) ----------------

def _lea_key_schedule(key: bytes) -> List[int]:
    t = list(struct.unpack("<8I", key[:32]))
    rk: List[int] = []
    for i in range(32):
        d = LEA_DELTA[i & 7]
        s = (i * 6) & 7
        t[(s + 0) & 7] = rotl((t[(s + 0) & 7] + rotl(d, i)) & MASK32, 1)
        t[(s + 1) & 7] = rotl((t[(s + 1) & 7] + rotl(d, i + 1)) & MASK32, 3)
        t[(s + 2) & 7] = rotl((t[(s + 2) & 7] + rotl(d, i + 2)) & MASK32, 6)
        t[(s + 3) & 7] = rotl((t[(s + 3) & 7] + rotl(d, i + 3)) & MASK32, 11)
        t[(s + 4) & 7] = rotl((t[(s + 4) & 7] + rotl(d, i + 4)) & MASK32, 13)
        t[(s + 5) & 7] = rotl((t[(s + 5) & 7] + rotl(d, i + 5)) & MASK32, 17)
        rk.extend([
            t[(s + 0) & 7], t[(s + 1) & 7], t[(s + 2) & 7],
            t[(s + 3) & 7], t[(s + 4) & 7], t[(s + 5) & 7],
        ])
    return rk


_LEA_RK = _lea_key_schedule(LEA_KEY)


def decrypt_lea256(data: bytes) -> bytes:
    n = len(data) - (len(data) % 16)
    if n <= 0:
        return data
    out = bytearray(data)
    rk = _LEA_RK
    # Pre-slice 32 round subkey tuples in reverse order for fast pure-Python loop
    rev_rk = [
        (rk[r * 6], rk[r * 6 + 1], rk[r * 6 + 2], rk[r * 6 + 3], rk[r * 6 + 4], rk[r * 6 + 5])
        for r in range(31, -1, -1)
    ]
    unpack_from = struct.unpack_from
    pack_into = struct.pack_into
    for off in range(0, n, 16):
        s0, s1, s2, s3 = unpack_from("<4I", out, off)
        for k0, k1, k2, k3, k4, k5 in rev_rk:
            t0 = s3
            t1 = (((((s0 >> 9) | (s0 << 23)) & 0xFFFFFFFF) - (t0 ^ k0)) ^ k1) & 0xFFFFFFFF
            t2 = (((((s1 << 5) | (s1 >> 27)) & 0xFFFFFFFF) - (t1 ^ k2)) ^ k3) & 0xFFFFFFFF
            t3 = (((((s2 << 3) | (s2 >> 29)) & 0xFFFFFFFF) - (t2 ^ k4)) ^ k5) & 0xFFFFFFFF
            s0, s1, s2, s3 = t0, t1, t2, t3
        pack_into("<4I", out, off, s0, s1, s2, s3)
    return bytes(out)


# ---------------- 8 ModulusCryptor Ciphers (BMD 0x0E) ----------------

class TEACipher:
    block_size = 8

    def __init__(self, key: bytes):
        self.k = struct.unpack(">4I", key[:16])

    def block_decrypt(self, buf: bytes) -> bytes:
        out = bytearray(buf)
        k0, k1, k2, k3 = self.k
        for i in range(0, len(out), 8):
            v0, v1 = struct.unpack_from(">2I", out, i)
            s = (0x9E3779B9 * 32) & MASK32
            for _ in range(32):
                v1 = (v1 - ((((v0 << 4) + k2) ^ (v0 + s) ^ ((v0 >> 5) + k3)) & MASK32)) & MASK32
                v0 = (v0 - ((((v1 << 4) + k0) ^ (v1 + s) ^ ((v1 >> 5) + k1)) & MASK32)) & MASK32
                s = (s - 0x9E3779B9) & MASK32
            struct.pack_into(">2I", out, i, v0, v1)
        return bytes(out)


def _rev_bytes32(x: int) -> int:
    return (((x & 0xFF) << 24) | ((x & 0xFF00) << 8) | ((x & 0xFF0000) >> 8) | ((x >> 24) & 0xFF)) & MASK32


def _rev_bits32(a: int) -> int:
    a = (((a & 0xAAAAAAAA) >> 1) | ((a & 0x55555555) << 1)) & MASK32
    a = (((a & 0xCCCCCCCC) >> 2) | ((a & 0x33333333) << 2)) & MASK32
    return (((a & 0xF0F0F0F0) >> 4) | ((a & 0x0F0F0F0F) << 4)) & MASK32


def _tw_theta(a0: int, a1: int, a2: int) -> Tuple[int, int, int]:
    c0 = (a0 ^ a1 ^ a2) & MASK32
    c = (rotl(c0, 16) ^ rotl(c0, 8)) & MASK32
    b0 = (((a0 << 24) ^ (a2 >> 8) ^ (a1 << 8) ^ (a0 >> 24)) & MASK32)
    b1 = (((a1 << 24) ^ (a0 >> 8) ^ (a2 << 8) ^ (a1 >> 24)) & MASK32)
    return (
        (a0 ^ c ^ b0) & MASK32,
        (a1 ^ c ^ b1) & MASK32,
        (a2 ^ c ^ (((b0 >> 16) ^ (b1 << 16)) & MASK32)) & MASK32,
    )


def _tw_mu(a0: int, a1: int, a2: int) -> Tuple[int, int, int]:
    return _rev_bits32(a2), _rev_bits32(a1), _rev_bits32(a0)


def _tw_pigammapi(a0: int, a1: int, a2: int) -> Tuple[int, int, int]:
    b2 = rotl(a2, 1)
    b0 = rotl(a0, 22)
    na0 = rotl((b0 ^ (a1 | (~b2 & MASK32))) & MASK32, 1)
    na2 = rotl((b2 ^ (b0 | (~a1 & MASK32))) & MASK32, 22)
    na1 = (a1 ^ (b2 | (~b0 & MASK32))) & MASK32
    return na0, na1, na2


class ThreeWayCipher:
    block_size = 12

    def __init__(self, key: bytes):
        k0, k1, k2 = struct.unpack(">3I", key[:12])
        k0, k1, k2 = _tw_theta(k0, k1, k2)
        k0, k1, k2 = _tw_mu(k0, k1, k2)
        self.k = (_rev_bytes32(k0), _rev_bytes32(k1), _rev_bytes32(k2))

    def block_decrypt(self, buf: bytes) -> bytes:
        out = bytearray(buf)
        k0, k1, k2 = self.k
        for i in range(0, len(out), 12):
            a0, a1, a2 = struct.unpack_from("<3I", out, i)
            rc = 0xB1B1
            a0, a1, a2 = _tw_mu(a0, a1, a2)
            for _ in range(11):
                a0 = (a0 ^ k0 ^ (rc << 16)) & MASK32
                a1 = (a1 ^ k1) & MASK32
                a2 = (a2 ^ k2 ^ rc) & MASK32
                a0, a1, a2 = _tw_theta(a0, a1, a2)
                a0, a1, a2 = _tw_pigammapi(a0, a1, a2)
                rc <<= 1
                if rc & 0x10000:
                    rc ^= 0x11011
                rc &= 0xFFFF
            a0 = (a0 ^ k0 ^ (rc << 16)) & MASK32
            a1 = (a1 ^ k1) & MASK32
            a2 = (a2 ^ k2 ^ rc) & MASK32
            a0, a1, a2 = _tw_theta(a0, a1, a2)
            a0, a1, a2 = _tw_mu(a0, a1, a2)
            struct.pack_into("<3I", out, i, a0, a1, a2)
        return bytes(out)


class CAST5Cipher:
    block_size = 8

    def __init__(self, key: bytes):
        kb = key[:16]
        self.rounds = 12 if len(kb) < 11 else 16
        self.km = [0] * 17
        self.kr = [0] * 17
        x = [0] * 16
        z = [0] * 16
        for i, b in enumerate(kb):
            x[i] = b
        S5, S6, S7, S8 = CAST5_S5, CAST5_S6, CAST5_S7, CAST5_S8

        def get32(a, idx):
            return ((a[idx] << 24) | (a[idx + 1] << 16) | (a[idx + 2] << 8) | a[idx + 3]) & MASK32

        def set32(val, a, idx):
            a[idx] = (val >> 24) & 0xFF
            a[idx + 1] = (val >> 16) & 0xFF
            a[idx + 2] = (val >> 8) & 0xFF
            a[idx + 3] = val & 0xFF

        def step_x_to_z():
            set32((get32(x, 0) ^ S5[x[0xD]] ^ S6[x[0xF]] ^ S7[x[0xC]] ^ S8[x[0xE]] ^ S7[x[0x8]]) & MASK32, z, 0)
            set32((get32(x, 8) ^ S5[z[0x0]] ^ S6[z[0x2]] ^ S7[z[0x1]] ^ S8[z[0x3]] ^ S8[x[0xA]]) & MASK32, z, 4)
            set32((get32(x, 12) ^ S5[z[0x7]] ^ S6[z[0x6]] ^ S7[z[0x5]] ^ S8[z[0x4]] ^ S5[x[0x9]]) & MASK32, z, 8)
            set32((get32(x, 4) ^ S5[z[0xA]] ^ S6[z[0x9]] ^ S7[z[0xB]] ^ S8[z[0x8]] ^ S6[x[0xB]]) & MASK32, z, 12)

        def step_z_to_x():
            set32((get32(z, 8) ^ S5[z[0x5]] ^ S6[z[0x7]] ^ S7[z[0x4]] ^ S8[z[0x6]] ^ S7[z[0x0]]) & MASK32, x, 0)
            set32((get32(z, 0) ^ S5[x[0x0]] ^ S6[x[0x2]] ^ S7[x[0x1]] ^ S8[x[0x3]] ^ S8[z[0x2]]) & MASK32, x, 4)
            set32((get32(z, 4) ^ S5[x[0x7]] ^ S6[x[0x6]] ^ S7[x[0x5]] ^ S8[x[0x4]] ^ S5[z[0x1]]) & MASK32, x, 8)
            set32((get32(z, 12) ^ S5[x[0xA]] ^ S6[x[0x9]] ^ S7[x[0xB]] ^ S8[x[0x8]] ^ S6[z[0x3]]) & MASK32, x, 12)

        def k_quad(arr, p0, p1, p2, p3, idx_mode):
            if idx_mode == 0:
                return [
                    (S5[arr[0x8]] ^ S6[arr[0x9]] ^ S7[arr[0x7]] ^ S8[arr[0x6]] ^ S5[arr[p0]]) & MASK32,
                    (S5[arr[0xA]] ^ S6[arr[0xB]] ^ S7[arr[0x5]] ^ S8[arr[0x4]] ^ S6[arr[p1]]) & MASK32,
                    (S5[arr[0xC]] ^ S6[arr[0xD]] ^ S7[arr[0x3]] ^ S8[arr[0x2]] ^ S7[arr[p2]]) & MASK32,
                    (S5[arr[0xE]] ^ S6[arr[0xF]] ^ S7[arr[0x1]] ^ S8[arr[0x0]] ^ S8[arr[p3]]) & MASK32,
                ]
            return [
                (S5[arr[0x3]] ^ S6[arr[0x2]] ^ S7[arr[0xC]] ^ S8[arr[0xD]] ^ S5[arr[p0]]) & MASK32,
                (S5[arr[0x1]] ^ S6[arr[0x0]] ^ S7[arr[0xE]] ^ S8[arr[0xF]] ^ S6[arr[p1]]) & MASK32,
                (S5[arr[0x7]] ^ S6[arr[0x6]] ^ S7[arr[0x8]] ^ S8[arr[0x9]] ^ S7[arr[p2]]) & MASK32,
                (S5[arr[0x5]] ^ S6[arr[0x4]] ^ S7[arr[0xA]] ^ S8[arr[0xB]] ^ S8[arr[p3]]) & MASK32,
            ]

        step_x_to_z(); self.km[1:5] = k_quad(z, 2, 6, 9, 0xC, 0)
        step_z_to_x(); self.km[5:9] = k_quad(x, 8, 0xD, 3, 7, 1)
        step_x_to_z(); self.km[9:13] = k_quad(z, 9, 0xC, 2, 6, 1)
        step_z_to_x(); self.km[13:17] = k_quad(x, 3, 7, 8, 0xD, 0)

        step_x_to_z(); self.kr[1:5] = [v & 31 for v in k_quad(z, 2, 6, 9, 0xC, 0)]
        step_z_to_x(); self.kr[5:9] = [v & 31 for v in k_quad(x, 8, 0xD, 3, 7, 1)]
        step_x_to_z(); self.kr[9:13] = [v & 31 for v in k_quad(z, 9, 0xC, 2, 6, 1)]
        step_z_to_x(); self.kr[13:17] = [v & 31 for v in k_quad(x, 3, 7, 8, 0xD, 0)]

    def block_decrypt(self, buf: bytes) -> bytes:
        out = bytearray(buf)
        km, kr = self.km, self.kr
        S1, S2, S3, S4 = CAST5_S1, CAST5_S2, CAST5_S3, CAST5_S4
        for off in range(0, len(out), 8):
            li, ri = struct.unpack_from(">2I", out, off)
            for i in range(self.rounds, 0, -1):
                lp, rp = li, ri
                li = rp
                m = i % 3
                if m == 1:
                    I = rotl((km[i] + rp) & MASK32, kr[i])
                    f = ((((S1[(I >> 24) & 0xFF] ^ S2[(I >> 16) & 0xFF]) - S3[(I >> 8) & 0xFF]) + S4[I & 0xFF]) & MASK32)
                elif m == 2:
                    I = rotl((km[i] ^ rp) & MASK32, kr[i])
                    f = ((((S1[(I >> 24) & 0xFF] - S2[(I >> 16) & 0xFF]) + S3[(I >> 8) & 0xFF]) ^ S4[I & 0xFF]) & MASK32)
                else:
                    I = rotl((km[i] - rp) & MASK32, kr[i])
                    f = ((((S1[(I >> 24) & 0xFF] + S2[(I >> 16) & 0xFF]) ^ S3[(I >> 8) & 0xFF]) - S4[I & 0xFF]) & MASK32)
                ri = (lp ^ f) & MASK32
            struct.pack_into(">2I", out, off, ri, li)
        return bytes(out)


class RC5Cipher:
    block_size = 8

    def __init__(self, key: bytes):
        L = list(struct.unpack("<4I", key[:16]))
        sLen = 34
        S = [0] * sLen
        S[0] = 0xB7E15163
        for i in range(1, sLen):
            S[i] = (S[i - 1] + 0x9E3779B9) & MASK32
        A = B = ii = jj = 0
        for _ in range(3 * sLen):
            A = S[ii] = rotl((S[ii] + A + B) & MASK32, 3)
            B = L[jj] = rotl((L[jj] + A + B) & MASK32, (A + B) & 31)
            ii = (ii + 1) % sLen
            jj = (jj + 1) & 3
        self.S = S

    def block_decrypt(self, buf: bytes) -> bytes:
        out = bytearray(buf)
        S = self.S
        for off in range(0, len(out), 8):
            A, B = struct.unpack_from("<2I", out, off)
            for i in range(16, 0, -1):
                B = (rotr((B - S[2 * i + 1]) & MASK32, A & 31) ^ A) & MASK32
                A = (rotr((A - S[2 * i]) & MASK32, B & 31) ^ B) & MASK32
            B = (B - S[1]) & MASK32
            A = (A - S[0]) & MASK32
            struct.pack_into("<2I", out, off, A, B)
        return bytes(out)


class RC6Cipher:
    block_size = 16

    def __init__(self, key: bytes):
        L = list(struct.unpack("<4I", key[:16]))
        sLen = 44
        S = [0] * sLen
        S[0] = 0xB7E15163
        for i in range(1, sLen):
            S[i] = (S[i - 1] + 0x9E3779B9) & MASK32
        A = B = ii = jj = 0
        for _ in range(3 * sLen):
            A = S[ii] = rotl((S[ii] + A + B) & MASK32, 3)
            B = L[jj] = rotl((L[jj] + A + B) & MASK32, (A + B) & 31)
            ii = (ii + 1) % sLen
            jj = (jj + 1) & 3
        self.S = S

    def block_decrypt(self, buf: bytes) -> bytes:
        out = bytearray(buf)
        S = self.S
        for off in range(0, len(out), 16):
            A, B, C, D = struct.unpack_from("<4I", out, off)
            C = (C - S[43]) & MASK32
            A = (A - S[42]) & MASK32
            for i in range(20, 0, -1):
                A, B, C, D = D, A, B, C
                u = rotl((D * ((2 * D + 1) & MASK32)) & MASK32, 5)
                t = rotl((B * ((2 * B + 1) & MASK32)) & MASK32, 5)
                C = (rotr((C - S[2 * i + 1]) & MASK32, t & 31) ^ u) & MASK32
                A = (rotr((A - S[2 * i]) & MASK32, u & 31) ^ t) & MASK32
            D = (D - S[1]) & MASK32
            B = (B - S[0]) & MASK32
            struct.pack_into("<4I", out, off, A, B, C, D)
        return bytes(out)


def _mars_gen_mask(x: int) -> int:
    m = ((~x ^ (x >> 1)) & 0x7FFFFFFF)
    m = m & (m >> 1) & (m >> 2)
    m = m & (m >> 3) & (m >> 6)
    if m == 0:
        return 0
    m = (m << 1) & MASK32
    m |= (m << 1) & MASK32
    m |= (m << 2) & MASK32
    m |= (m << 4) & MASK32
    m |= ((m << 1) & (~x & MASK32) & 0x80000000)
    return m & 0xFFFFFFFC


class MARSCipher:
    block_size = 16

    def __init__(self, key: bytes):
        T = [0] * 15
        for i in range(4):
            T[i] = struct.unpack_from("<I", key, i * 4)[0]
        T[4] = 4
        lKey = [0] * 40
        SB = MARS_SBOX
        for j in range(4):
            for i in range(15):
                T[i] = (T[i] ^ rotl(T[(i + 8) % 15] ^ T[(i + 13) % 15], 3) ^ (4 * i + j)) & MASK32
            for _ in range(4):
                for i in range(15):
                    T[i] = rotl((T[i] + SB[T[(i + 14) % 15] % 512]) & MASK32, 9)
            for i in range(10):
                lKey[10 * j + i] = T[(4 * i) % 15]
        for i in range(5, 37, 2):
            w = (lKey[i] | 3) & MASK32
            m = _mars_gen_mask(w)
            if m:
                w = (w ^ (rotl(SB[265 + (lKey[i] & 3)], lKey[i - 1] & 31) & m)) & MASK32
            lKey[i] = w
        self.K = lKey

    def block_decrypt(self, buf: bytes) -> bytes:
        out = bytearray(buf)
        K = self.K
        SB = MARS_SBOX

        def fMix(a, b, c, d):
            r = rotr(a, 8)
            b = (b ^ SB[a & 255]) & MASK32
            b = (b + SB[(r & 255) + 256]) & MASK32
            r = rotr(a, 16)
            a = rotr(a, 24)
            c = (c + SB[r & 255]) & MASK32
            d = (d ^ SB[(a & 255) + 256]) & MASK32
            return a, b, c, d

        def bMix(a, b, c, d):
            r = rotl(a, 8)
            b = (b ^ SB[(a & 255) + 256]) & MASK32
            c = (c - SB[r & 255]) & MASK32
            r = rotl(a, 16)
            a = rotl(a, 24)
            d = (d - SB[(r & 255) + 256]) & MASK32
            d = (d ^ SB[a & 255]) & MASK32
            return a, b, c, d

        def rKtr(a, b, c, d, idx):
            r = (a * K[idx + 1]) & MASK32
            a = rotr(a, 13)
            m = (a + K[idx]) & MASK32
            l0 = SB[m & 511]
            r = rotl(r, 5)
            l = (l0 ^ r) & MASK32
            c = (c - rotl(m, r & 31)) & MASK32
            r = rotl(r, 5)
            l = (l ^ r) & MASK32
            d = (d ^ r) & MASK32
            b = (b - rotl(l, r & 31)) & MASK32
            return a, b, c, d

        for off in range(0, len(out), 16):
            d, c, b, a = struct.unpack_from("<4I", out, off)
            d = (d + K[36]) & MASK32
            c = (c + K[37]) & MASK32
            b = (b + K[38]) & MASK32
            a = (a + K[39]) & MASK32

            a, b, c, d = fMix(a, b, c, d); a = (a + d) & MASK32
            b, c, d, a = fMix(b, c, d, a); b = (b + c) & MASK32
            c, d, a, b = fMix(c, d, a, b)
            d, a, b, c = fMix(d, a, b, c)
            a, b, c, d = fMix(a, b, c, d); a = (a + d) & MASK32
            b, c, d, a = fMix(b, c, d, a); b = (b + c) & MASK32
            c, d, a, b = fMix(c, d, a, b)
            d, a, b, c = fMix(d, a, b, c)

            a, b, c, d = rKtr(a, b, c, d, 34)
            b, c, d, a = rKtr(b, c, d, a, 32)
            c, d, a, b = rKtr(c, d, a, b, 30)
            d, a, b, c = rKtr(d, a, b, c, 28)
            a, b, c, d = rKtr(a, b, c, d, 26)
            b, c, d, a = rKtr(b, c, d, a, 24)
            c, d, a, b = rKtr(c, d, a, b, 22)
            d, a, b, c = rKtr(d, a, b, c, 20)
            a, d, c, b = rKtr(a, d, c, b, 18)
            b, a, d, c = rKtr(b, a, d, c, 16)
            c, b, a, d = rKtr(c, b, a, d, 14)
            d, c, b, a = rKtr(d, c, b, a, 12)
            a, d, c, b = rKtr(a, d, c, b, 10)
            b, a, d, c = rKtr(b, a, d, c, 8)
            c, b, a, d = rKtr(c, b, a, d, 6)
            d, c, b, a = rKtr(d, c, b, a, 4)

            a, b, c, d = bMix(a, b, c, d)
            b, c, d, a = bMix(b, c, d, a); c = (c - b) & MASK32
            c, d, a, b = bMix(c, d, a, b); d = (d - a) & MASK32
            d, a, b, c = bMix(d, a, b, c)
            a, b, c, d = bMix(a, b, c, d)
            b, c, d, a = bMix(b, c, d, a); c = (c - b) & MASK32
            c, d, a, b = bMix(c, d, a, b); d = (d - a) & MASK32
            d, a, b, c = bMix(d, a, b, c)

            struct.pack_into(
                "<4I", out, off,
                (d - K[0]) & MASK32, (c - K[1]) & MASK32,
                (b - K[2]) & MASK32, (a - K[3]) & MASK32,
            )
        return bytes(out)


def _idea_mul(a: int, b: int) -> int:
    a &= 0xFFFF
    b &= 0xFFFF
    if a == 0:
        a = 0x10000
    if b == 0:
        b = 0x10000
    r = (a * b) % 0x10001
    return 0 if r == 0x10000 else (r & 0xFFFF)


def _idea_mul_inv(x: int) -> int:
    x &= 0xFFFF
    if x <= 1:
        return x
    t1 = 0x10001 // x
    y = 0x10001 % x
    if y == 1:
        return (0x10001 - t1) & 0xFFFF
    t0 = 1
    while y != 1:
        q = x // y
        x = x % y
        t0 = (t0 + q * t1) % 0x10001
        if x == 1:
            return t0 & 0xFFFF
        q2 = y // x
        y = y % x
        t1 = (t1 + q2 * t0) % 0x10001
    return (0x10001 - t1) & 0xFFFF


class IDEACipher:
    block_size = 8

    def __init__(self, key: bytes):
        Z = [0] * 52
        for i in range(8):
            Z[i] = struct.unpack_from(">H", key, i * 2)[0]
        for i in range(8, 52):
            if (i & 7) == 6:
                Z[i] = ((Z[i - 7] << 9) | (Z[i - 14] >> 7)) & 0xFFFF
            elif (i & 7) == 7:
                Z[i] = ((Z[i - 15] << 9) | (Z[i - 14] >> 7)) & 0xFFFF
            else:
                Z[i] = ((Z[i - 7] << 9) | (Z[i - 6] >> 7)) & 0xFFFF
        dec = [0] * 52
        p, q = 0, 52
        t1, t2, t3, t4 = _idea_mul_inv(Z[p]), (-Z[p + 1]) & 0xFFFF, (-Z[p + 2]) & 0xFFFF, _idea_mul_inv(Z[p + 3])
        p += 4
        q -= 4
        dec[q:q + 4] = [t1, t2, t3, t4]
        for _ in range(1, 8):
            t1, t2 = Z[p], Z[p + 1]; p += 2
            q -= 2; dec[q:q + 2] = [t1, t2]
            t1, t2, t3, t4 = _idea_mul_inv(Z[p]), (-Z[p + 1]) & 0xFFFF, (-Z[p + 2]) & 0xFFFF, _idea_mul_inv(Z[p + 3])
            p += 4
            q -= 4; dec[q:q + 4] = [t1, t3, t2, t4]
        t1, t2 = Z[p], Z[p + 1]; p += 2
        q -= 2; dec[q:q + 2] = [t1, t2]
        t1, t2, t3, t4 = _idea_mul_inv(Z[p]), (-Z[p + 1]) & 0xFFFF, (-Z[p + 2]) & 0xFFFF, _idea_mul_inv(Z[p + 3])
        q -= 4; dec[q:q + 4] = [t1, t2, t3, t4]
        self.K = dec

    def block_decrypt(self, buf: bytes) -> bytes:
        out = bytearray(buf)
        K = self.K
        for off in range(0, len(out), 8):
            x0, x1, x2, x3 = struct.unpack_from(">4H", out, off)
            p = 0
            for _ in range(8):
                x0 = _idea_mul(x0, K[p]); x1 = (x1 + K[p + 1]) & 0xFFFF
                x2 = (x2 + K[p + 2]) & 0xFFFF; x3 = _idea_mul(x3, K[p + 3])
                p += 4
                t0, t1 = x1, x2
                x2 ^= x0; x1 ^= x3
                x2 = _idea_mul(x2, K[p]); x1 = (x1 + x2) & 0xFFFF
                x1 = _idea_mul(x1, K[p + 1]); x2 = (x2 + x1) & 0xFFFF
                p += 2
                x0 ^= x1; x3 ^= x2; x1 ^= t1; x2 ^= t0
            struct.pack_into(
                ">4H", out, off,
                _idea_mul(x0, K[p]), (x2 + K[p + 1]) & 0xFFFF,
                (x1 + K[p + 2]) & 0xFFFF, _idea_mul(x3, K[p + 3]),
            )
        return bytes(out)


_GOST_SBOX = (
    (4, 10, 9, 2, 13, 8, 0, 14, 6, 11, 1, 12, 7, 15, 5, 3),
    (14, 11, 4, 12, 6, 13, 15, 10, 2, 3, 8, 1, 0, 7, 5, 9),
    (5, 8, 1, 13, 10, 3, 4, 2, 14, 15, 12, 7, 6, 0, 9, 11),
    (7, 13, 10, 1, 0, 8, 9, 15, 14, 4, 6, 12, 11, 2, 5, 3),
    (6, 12, 7, 1, 5, 15, 13, 8, 4, 10, 9, 14, 0, 3, 11, 2),
    (4, 11, 10, 0, 7, 2, 1, 13, 3, 6, 8, 5, 9, 12, 15, 14),
    (13, 11, 4, 1, 3, 15, 5, 9, 0, 10, 14, 7, 6, 8, 2, 12),
    (1, 15, 13, 0, 5, 7, 10, 4, 9, 2, 3, 14, 6, 11, 8, 12),
)
_GOST_LUT = [
    [(_GOST_SBOX[2 * k][i & 0xF] | (_GOST_SBOX[2 * k + 1][(i >> 4) & 0xF] << 4)) << (8 * k) for i in range(256)]
    for k in range(4)
]


class GOSTCipher:
    block_size = 8

    def __init__(self, key: bytes):
        K = struct.unpack("<8I", key[:32])
        self.ks = list(K) + list(reversed(K)) * 3

    def block_decrypt(self, buf: bytes) -> bytes:
        out = bytearray(buf)
        ks = self.ks
        L0, L1, L2, L3 = _GOST_LUT
        for off in range(0, len(out), 8):
            n1, n2 = struct.unpack_from("<2I", out, off)
            for i in range(31):
                t = (n1 + ks[i]) & MASK32
                s = L0[t & 0xFF] | L1[(t >> 8) & 0xFF] | L2[(t >> 16) & 0xFF] | L3[(t >> 24) & 0xFF]
                n1, n2 = (n2 ^ rotl(s, 11)) & MASK32, n1
            t = (n1 + ks[31]) & MASK32
            s = L0[t & 0xFF] | L1[(t >> 8) & 0xFF] | L2[(t >> 16) & 0xFF] | L3[(t >> 24) & 0xFF]
            n2 = (n2 ^ rotl(s, 11)) & MASK32
            struct.pack_into("<2I", out, off, n1, n2)
        return bytes(out)


_CIPHER_CLASSES = [
    TEACipher, ThreeWayCipher, CAST5Cipher, RC5Cipher,
    RC6Cipher, MARSCipher, IDEACipher, GOSTCipher,
]


def decrypt_modulus_cryptor(source: bytes) -> bytes:
    if len(source) < 34:
        raise ValueError("ModulusCryptor buffer too short")
    buf = bytearray(source)
    algo1 = buf[1] & 7
    algo2 = buf[0] & 7
    size = len(buf)
    data_size = size - 34

    c1 = _CIPHER_CLASSES[algo1](MODULUS_KEY_1)
    bs = 1024 - (1024 % c1.block_size)

    if data_size > 4 * bs:
        idx = 2 + (data_size >> 1)
        buf[idx:idx + bs] = c1.block_decrypt(bytes(buf[idx:idx + bs]))
    if data_size > bs:
        idx = size - bs
        buf[idx:idx + bs] = c1.block_decrypt(bytes(buf[idx:idx + bs]))
        buf[2:2 + bs] = c1.block_decrypt(bytes(buf[2:2 + bs]))

    key2 = bytes(buf[2:34])
    c2 = _CIPHER_CLASSES[algo2](key2)
    dec_size = data_size - (data_size % c2.block_size)
    if dec_size > 0:
        buf[34:34 + dec_size] = c2.block_decrypt(bytes(buf[34:34 + dec_size]))
    return bytes(buf[34:])


def decrypt_bmd_to_plain(raw: bytes) -> bytes:
    """Convert any MU BMD (0x0A, 0x0C, 0x0E, 0x0F) into plain unencrypted BMD\\x0A."""
    if len(raw) < 4 or raw[:3] != b"BMD":
        raise ValueError("Not a valid BMD file")
    ver = raw[3]
    if ver == 0x0A:
        return raw
    if len(raw) < 8:
        raise ValueError("Truncated encrypted BMD")
    enc_size = struct.unpack_from("<I", raw, 4)[0]
    payload = raw[8:8 + enc_size]
    if ver == 0x0C:
        plain = map_file_decrypt(payload)
    elif ver == 0x0E:
        plain = decrypt_modulus_cryptor(payload)
    elif ver == 0x0F:
        plain = decrypt_lea256(payload)
    else:
        raise ValueError(f"Unsupported BMD version 0x{ver:02X}")
    return b"BMD\x0a" + plain


def parse_bmd_metadata(plain_bmd: bytes) -> Tuple[str, int, int, int, List[str]]:
    """Read (model_name, mesh_count, bone_count, action_count, texture_names) from plain BMD\\x0A."""
    assert plain_bmd[:4] == b"BMD\x0a"
    off = 4
    name = plain_bmd[off:off + 32].split(b"\x00", 1)[0].decode("latin-1", errors="ignore")
    off += 32
    mesh_count, bone_count, action_count = struct.unpack_from("<HHH", plain_bmd, off)
    off += 6
    textures: List[str] = []
    for _ in range(mesh_count):
        nv, nn, nt, ntri, _tex_idx = struct.unpack_from("<hhhhh", plain_bmd, off)
        off += 10
        off += nv * 16 + nn * 20 + nt * 8 + ntri * 64
        tex_name = plain_bmd[off:off + 32].split(b"\x00", 1)[0].decode("latin-1", errors="ignore")
        off += 32
        textures.append(tex_name)
    return name, mesh_count, bone_count, action_count, textures
