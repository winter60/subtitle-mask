# 发布指南

## 自动发布（推荐）

使用GitHub Actions自动构建和发布：

### 1. 推送代码到GitHub
```bash
git add .
git commit -m "准备发布"
git push origin main
```

### 2. 创建标签并触发自动发布
```bash
# 创建版本标签（会自动触发GitHub Actions）
git tag v1.0.0
git push origin v1.0.0
```

GitHub Actions会自动：
- 构建Windows可执行文件
- 创建ZIP压缩包
- 创建GitHub Release
- 上传发布文件

## 手动发布

### 1. 本地构建
```bash
# 使用发布脚本
release.bat v1.0.0

# 或手动构建
pyinstaller --onefile --windowed --name SubtitleMask main.py
```

### 2. 创建发布包
发布包应包含：
- `SubtitleMask.exe` - 主程序
- `README.md` - 使用说明
- `LICENSE` - 许可证

### 3. 使用GitHub CLI发布
```bash
# 安装GitHub CLI (如果未安装)
winget install --id GitHub.cli

# 登录
gh auth login

# 创建release
gh release create v1.0.0 \
  --title "字幕遮罩工具 v1.0.0" \
  --notes "首次发布，支持模糊遮罩、系统托盘等功能" \
  subtitle-mask-v1.0.0-windows.zip
```

### 4. 使用GitHub网页发布

1. 访问: https://github.com/你的用户名/subtitle-mask/releases/new
2. 填写信息：
   - **Tag version**: v1.0.0
   - **Release title**: 字幕遮罩工具 v1.0.0
   - **Description**: 发布说明
3. 上传文件：
   - 拖拽 `subtitle-mask-v1.0.0-windows.zip` 到附件区
4. 点击 "Publish release"

## 版本命名规范

使用语义化版本：
- `v1.0.0` - 主版本.次版本.修订版本
- 主版本：不兼容的API修改
- 次版本：向下兼容的功能性新增
- 修订版本：向下兼容的问题修正

## 发布清单

发布前检查：
- [ ] 代码测试通过
- [ ] README.md 更新
- [ ] 版本号更新
- [ ] LICENSE 文件存在
- [ ] 构建脚本正常工作
- [ ] 程序图标（如果有）

## 发布说明模板

```markdown
# 字幕遮罩工具 v1.0.0

## 🎉 新功能
- 模糊磨砂遮罩效果
- 系统托盘支持
- 配置文件系统
- 快捷键支持

## 🐛 修复
- 无

## 📦 下载
- Windows: [SubtitleMask-v1.0.0-Windows.zip](链接)

## 📝 安装说明
1. 下载压缩包
2. 解压到任意目录
3. 运行 SubtitleMask.exe

## 系统要求
- Windows 7/8/10/11
- 无需Python环境
```

## 更新日志

### v1.0.0 (2024-01-XX)
- 首次发布
- 基础功能实现
- Windows平台支持