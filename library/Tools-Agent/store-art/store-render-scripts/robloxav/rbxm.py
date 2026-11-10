"""A small reader for Roblox binary model files (.rbxm): instances, their parents and the property types that a
classic accessory uses (string, bool, float, Vector3, CFrame, Color3, enum). Unknown types are skipped.
Usage: python3 rbxm.py file.rbxm   (prints every instance and property)"""

import struct
import sys

sys.path.insert(0, __file__.rsplit("/", 2)[0] + "/pylibs")
import lz4.block  # noqa: E402


def _deinterleave(data, n, width):
    out = []
    for i in range(n):
        out.append(bytes(data[j * n + i] for j in range(width)))
    return out


def _ints(data, n):
    vals = []
    for b in _deinterleave(data, n, 4):
        u = int.from_bytes(b, "big")
        vals.append((u >> 1) ^ -(u & 1))
    return vals


def _floats(data, n):
    vals = []
    for b in _deinterleave(data, n, 4):
        u = int.from_bytes(b, "big")
        u = ((u >> 1) | (u << 31)) & 0xFFFFFFFF
        vals.append(struct.unpack("<f", struct.pack("<I", u))[0])
    return vals


def _refs(data, n):
    acc, out = 0, []
    for v in _ints(data, n):
        acc += v
        out.append(acc)
    return out


# CFrame rotation ids: the 24 axis-aligned rotations (id -> right, up columns); only the common ones are needed
_AXES = {0x02: ((1, 0, 0), (0, 1, 0), (0, 0, 1))}


def _special_rot(rid):
    # ids per the rbx-dom spec: (rid - 1) / 6 picks the right vector, (rid - 1) % 6 the up vector
    vecs = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (-1, 0, 0), (0, -1, 0), (0, 0, -1)]
    r = vecs[(rid - 1) // 6]
    u = vecs[(rid - 1) % 6]
    b = (r[1] * u[2] - r[2] * u[1], r[2] * u[0] - r[0] * u[2], r[0] * u[1] - r[1] * u[0])
    # rows of the matrix: R00 R01 R02 / R10 ... with columns right, up, back
    return (r[0], u[0], b[0], r[1], u[1], b[1], r[2], u[2], b[2])


def read(path):
    raw = open(path, "rb").read()
    assert raw[:8] == b"<roblox!", "not a binary model"
    pos = 32
    classes, insts, props = {}, {}, {}
    parents = {}
    while pos < len(raw):
        name = raw[pos:pos + 4]
        clen, ulen = struct.unpack_from("<II", raw, pos + 4)
        pos += 16
        if clen == 0:
            data = raw[pos:pos + ulen]
            pos += ulen
        else:
            comp = raw[pos:pos + clen]
            pos += clen
            data = lz4.block.decompress(comp, uncompressed_size=ulen)
        if name == b"END\0":
            break
        p = 0
        if name == b"INST":
            cid, = struct.unpack_from("<I", data, p)
            sl, = struct.unpack_from("<I", data, p + 4)
            cname = data[p + 8:p + 8 + sl].decode()
            p += 8 + sl
            p += 1  # object format
            n, = struct.unpack_from("<I", data, p)
            p += 4
            refs = _refs(data[p:p + 4 * n], n)
            classes[cid] = (cname, refs)
            for r in refs:
                insts[r] = {"ClassName": cname}
        elif name == b"PROP":
            cid, = struct.unpack_from("<I", data, p)
            sl, = struct.unpack_from("<I", data, p + 4)
            pname = data[p + 8:p + 8 + sl].decode()
            p += 8 + sl
            t = data[p]
            p += 1
            cname, refs = classes[cid]
            n = len(refs)
            vals = None
            if t == 0x01:
                vals = []
                for _ in range(n):
                    ln, = struct.unpack_from("<I", data, p)
                    s = data[p + 4:p + 4 + ln]
                    p += 4 + ln
                    try:
                        vals.append(s.decode())
                    except UnicodeDecodeError:
                        vals.append(s)
            elif t == 0x02:
                vals = [bool(b) for b in data[p:p + n]]
            elif t == 0x04:
                vals = _floats(data[p:p + 4 * n], n)
            elif t == 0x0C:   # Color3
                rr = _floats(data[p:p + 4 * n], n)
                gg = _floats(data[p + 4 * n:p + 8 * n], n)
                bb = _floats(data[p + 8 * n:p + 12 * n], n)
                vals = list(zip(rr, gg, bb))
            elif t == 0x0E:   # Vector3
                xs = _floats(data[p:p + 4 * n], n)
                ys = _floats(data[p + 4 * n:p + 8 * n], n)
                zs = _floats(data[p + 8 * n:p + 12 * n], n)
                vals = list(zip(xs, ys, zs))
            elif t == 0x10:   # CFrame
                rots = []
                for _ in range(n):
                    rid = data[p]
                    p += 1
                    if rid == 0:
                        rots.append(struct.unpack_from("<9f", data, p))
                        p += 36
                    else:
                        rots.append(_special_rot(rid))
                xs = _floats(data[p:p + 4 * n], n)
                ys = _floats(data[p + 4 * n:p + 8 * n], n)
                zs = _floats(data[p + 8 * n:p + 12 * n], n)
                vals = [{"pos": (xs[i], ys[i], zs[i]), "rot": rots[i]} for i in range(n)]
            elif t == 0x12:   # enum (u32 interleaved)
                vals = [int.from_bytes(b, "big") for b in _deinterleave(data[p:p + 4 * n], n, 4)]
            elif t == 0x13:   # referent
                vals = _refs(data[p:p + 4 * n], n)
            elif t == 0x1A:   # Color3uint8
                vals = [(data[p + i], data[p + n + i], data[p + 2 * n + i]) for i in range(n)]
            else:
                vals = [f"<type 0x{t:02x}>"] * n
            for r, v in zip(refs, vals):
                insts[r][pname] = v
        elif name == b"PRNT":
            p += 1
            n, = struct.unpack_from("<I", data, p)
            p += 4
            kids = _refs(data[p:p + 4 * n], n)
            pars = _refs(data[p + 4 * n:p + 8 * n], n)
            for k, pr in zip(kids, pars):
                parents[k] = pr
    for r, pr in parents.items():
        insts[r]["Parent"] = pr
    return insts


if __name__ == "__main__":
    for ref, inst in sorted(read(sys.argv[1]).items()):
        print(ref, inst["ClassName"], inst.get("Name"), "parent", inst.get("Parent"))
        for k, v in inst.items():
            if k not in ("ClassName", "Name", "Parent"):
                if isinstance(v, (bytes, str)) and len(v) > 120:
                    v = v[:120]
                print("   ", k, "=", v)
