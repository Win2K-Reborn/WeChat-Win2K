import struct, shutil

src = r'G:\2000Reborn\extract\QQ9.7.25_files\Files\Bin\avif_convert.dll'
dst = r'G:\2000Reborn\QQ_Bin_CRT_Fix\avif_convert.dll'
shutil.copy2(src, dst)
b = bytearray(open(dst, 'rb').read())
pe = struct.unpack_from('<I', b, 0x3C)[0]
opt = pe + 24
nsec = struct.unpack_from('<H', b, pe+6)[0]
optsz = struct.unpack_from('<H', b, pe+20)[0]

def r2o(r):
    for i in range(nsec):
        s = opt + optsz + i*40
        vsz, va, rsz, raw = struct.unpack_from('<IIII', b, s+8)
        if va <= r < va + max(vsz, rsz):
            return raw + (r - va)
    raise RuntimeError('not found')

# Walk import directory and replace KERNEL32.dll -> w2kk32.dll
imp_rva = struct.unpack_from('<I', b, opt + 96 + 8)[0]
off = r2o(imp_rva)
replaced = False
while True:
    oft, ts, fc, name_rva, ft = struct.unpack_from('<IIIII', b, off)
    if oft == 0 and name_rva == 0 and ft == 0:
        break
    no = r2o(name_rva)
    end = b.find(b'\x00', no)
    name = b[no:end].decode('ascii', errors='replace')
    if name.lower() == 'kernel32.dll':
        new_name = b'w2kk32.dll\x00\x00'
        assert len(new_name) <= (end - no + 1)
        b[no:no+len(new_name)] = new_name
        print(f"Replaced import DLL '{name}' -> 'w2kk32.dll' at off {hex(no)}")
        replaced = True
    off += 20

assert replaced, "KERNEL32.dll import not found"
struct.pack_into('<HH', b, opt + 40, 5, 1)
struct.pack_into('<HH', b, opt + 48, 5, 1)
struct.pack_into('<I', b, opt + 64, 0)
open(dst, 'wb').write(b)
print("SUCCESS: Patched avif_convert.dll!")
