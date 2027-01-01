# WeChat-Win2K（微信 3.2.1.156 原版 Win2000 适配）

**中文** | [English](README_EN.md)

属于 [**Win2K-Reborn**](https://github.com/Win2K-Reborn) 项目子项。  
让 **微信 3.2.1.156** 在**纯净原版 Windows 2000 SP4（5.00.2195）**上原生运行——无需扩展内核，不修改 `system32`。

## ✅ 已验证功能
- 二维码与账号正常登录
- 文字、表情、图片与文件正常收发
- 好友头像与图片正常解码显示（含 AVIF/WebP 兼容修复）
- 支持打包为原版微信绿风格的 Win2000 原生安装/卸载程序

## 🔧 文件说明
- `patch_wechatwin.py` — 修复 `WeChatWin.dll` 在 Windows 2000 上的运行时兼容性问题。
- `patch_avif.py` — 修复好友头像渲染与图片解码兼容性。
- `build_wechat_test.py` — 组装已打补丁的微信目录辅助脚本。

## 🛠️ 构建步骤
1. 克隆并编译 [**Win2K-Core**](https://github.com/Win2K-Reborn/Win2K-Core)（运行 `shims\build_all_shims.bat`），或直接从 Release 下载预编译好的 `w2k_*.dll`。
2. 准备一份官方原版 **微信 3.2.1.156**（本仓库不包含闭源程序）以及微软官方 Win2000 版 `GDIPLUS.DLL`（放在微信程序目录内，无需放 `system32`）。
3. 使用 `Win2K-Core/shims/apply_shims.py` 应用兼容层，再运行 `patch_wechatwin.py` 和 `patch_avif.py`。
4. 使用 `Win2K-Core/shims/verify_vanilla2k.py` 校验所有导入函数在原版 Win2000 SP4 上零缺失。
5. （可选）使用 `Win2K-Core/installer/pack_installers.py` 打包为单文件安装程序。

## ⚖️ 协议与免责声明
本仓库源码与脚本基于 [MIT License](LICENSE) 开源，不包含任何腾讯或微软闭源二进制文件。
