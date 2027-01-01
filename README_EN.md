# WeChat-Win2K (WeChat 3.2.1.156)

[中文](README.md) | **English**

Part of the [**Win2K-Reborn**](https://github.com/Win2K-Reborn) project.  
Run **WeChat 3.2.1.156** natively on **pure vanilla Windows 2000 SP4 (5.00.2195)** — no Extended Kernel, no `system32` modifications.

## ✅ Verified Features
- QR code & account login
- Text, emoji, image & file messaging
- Contact avatars & image decoding (including AVIF/WebP compatibility fixes)
- Native WeChat-green Win32 GUI installer & uninstaller

## 🔧 Files
- `patch_wechatwin.py` — Patches Windows 2000 runtime incompatibilities in `WeChatWin.dll`.
- `patch_avif.py` — Fixes contact avatar rendering & image decoding on Windows 2000.
- `build_wechat_test.py` — Helper script for assembling the patched WeChat directory.

## 🛠️ How to Build
1. Clone and build [**Win2K-Core**](https://github.com/Win2K-Reborn/Win2K-Core) (`shims\build_all_shims.bat`), or download pre-built `w2k_*.dll` from Releases.
2. Obtain an official installation of **WeChat 3.2.1.156** (not included in this repo) and Microsoft's official `GDIPLUS.DLL` redistributable for Windows 2000 (place in the app folder, not `system32`).
3. Apply shims with `Win2K-Core/shims/apply_shims.py`, then run `patch_wechatwin.py` and `patch_avif.py`.
4. Verify zero missing Win2000 SP4 imports using `Win2K-Core/shims/verify_vanilla2k.py`.
5. (Optional) Package into a single-file installer using `Win2K-Core/installer/pack_installers.py`.

## ⚖️ License & Disclaimer
MIT License (source scripts only). No proprietary Tencent or Microsoft binaries are included.
