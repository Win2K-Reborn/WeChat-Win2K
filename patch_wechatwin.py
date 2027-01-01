import struct, shutil

path = r"G:\2000Reborn\WeChat_3.2.1.156_Win2K_Test\WeChatWin.dll"
bak = path + ".orig"
shutil.copy2(path, bak)

with open(path, 'rb') as f:
    b = bytearray(f.read())

pe = struct.unpack_from('<I', b, 0x3C)[0]
opt = pe + 24
num_sec = struct.unpack_from('<H', b, pe + 6)[0]
opt_sz = struct.unpack_from('<H', b, pe + 20)[0]
sec_off = opt + opt_sz

def rva_to_off(rva):
    for i in range(num_sec):
        s = sec_off + i * 40
        vsz = struct.unpack_from('<I', b, s+8)[0]
        va = struct.unpack_from('<I', b, s+12)[0]
        rsz = struct.unpack_from('<I', b, s+16)[0]
        raw = struct.unpack_from('<I', b, s+20)[0]
        if va <= rva < va + max(vsz, rsz):
            return raw + (rva - va)
    raise RuntimeError("RVA not found")

rva = 0xB4BE80
off = rva_to_off(rva)
ctx = bytes(b[off-8:off+6])
print(f"RVA {hex(rva)} -> file offset {hex(off)}, bytes[-8..+6] = {ctx.hex()}")
assert bytes(b[off-2:off+2]) == b'\x85\xc9\x74\x70', f"Unexpected bytes: {bytes(b[off-2:off+2]).hex()}"

# Patch 74 70 (je 10B4BEF2) -> EB 70 (jmp 10B4BEF2)
b[off] = 0xEB

# Zero PE checksum
struct.pack_into('<I', b, opt + 64, 0)

with open(path, 'wb') as f:
    f.write(b)

print("SUCCESS: Patched WeChatWin.dll at RVA 0xB4BE80 (74 70 -> EB 70)!")
