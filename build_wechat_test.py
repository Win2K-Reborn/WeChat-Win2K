import os, shutil, struct

src156 = r"G:\2000Reborn\extract\3.2.1.156"
src121 = r"G:\2000Reborn\extract\3.2.1.121"
dst = r"G:\2000Reborn\WeChat_3.2.1.156_Win2K_Test"

print("Top-level directories in 3.2.1.156:")
for item in sorted(os.listdir(src156)):
    p = os.path.join(src156, item)
    if os.path.isdir(p):
        print("  [DIR]", item)

if os.path.exists(dst):
    shutil.rmtree(dst)
os.makedirs(dst, exist_ok=True)

skip_dirs = {'$PLUGINSDIR', '$_15_'}
for item in os.listdir(src156):
    if item in skip_dirs:
        continue
    s = os.path.join(src156, item)
    d = os.path.join(dst, item)
    if os.path.isdir(s):
        shutil.copytree(s, d)
    else:
        shutil.copy2(s, d)

# Backup original WeChat.exe and replace with 3.2.1.121 non-sandbox WeChat.exe
shutil.move(os.path.join(dst, "WeChat.exe"), os.path.join(dst, "WeChat_156_orig.exe"))
shutil.copy2(os.path.join(src121, "WeChat.exe"), os.path.join(dst, "WeChat.exe"))

# Patch QbBridge.dll OS/Subsystem version from 6.0 -> 5.1 (matching 3.2.1.121) and recalculate checksum? (optional, zero checksum is fine for non-driver DLL)
qb_path = os.path.join(dst, "QbBridge.dll")
with open(qb_path, 'rb') as f:
    b = bytearray(f.read())
pe = struct.unpack_from('<I', b, 0x3C)[0]
opt = pe + 24
struct.pack_into('<HH', b, opt + 40, 5, 1)  # Major/Minor OS Version
struct.pack_into('<HH', b, opt + 48, 5, 1)  # Major/Minor Subsystem Version
struct.pack_into('<I', b, opt + 64, 0)      # Zero CheckSum so loader doesn't complain
with open(qb_path, 'wb') as f:
    f.write(b)

print(f"\nCreated test build at: {dst}")
print("  - Replaced WeChat.exe with 3.2.1.121 non-sandbox launcher (orig backed up as WeChat_156_orig.exe)")
print("  - Patched QbBridge.dll PE OS/Sub version: 6.0 -> 5.1")
