# 推送到GitHub步骤

## 方法1: 使用GitHub网页界面

1. 访问 https://github.com/new
2. 创建新仓库:
   - Repository name: `subtitle-mask`
   - Description: `Python PyQt5实现的屏幕字幕遮罩工具，支持模糊效果、拖动调整和系统托盘`
   - Public repository
   - 不要初始化README、.gitignore或License

3. 创建后，在本地运行以下命令:

```bash
# 添加远程仓库
git remote add origin https://github.com/你的用户名/subtitle-mask.git

# 推送代码
git branch -M main
git push -u origin main
```

## 方法2: 安装GitHub CLI (推荐)

1. 安装GitHub CLI:
   - Windows: 下载 https://cli.github.com/
   - 或使用: `winget install --id GitHub.cli`

2. 登录GitHub:
```bash
gh auth login
```

3. 创建并推送仓库:
```bash
gh repo create subtitle-mask --public --description "Python PyQt5实现的屏幕字幕遮罩工具，支持模糊效果、拖动调整和系统托盘" --source=. --remote=origin --push
```

## 仓库结构

```
subtitle-mask/
├── main.py           # 主程序（带系统托盘）
├── subtitle_mask.py  # 简单版本
├── config.py        # 配置管理
├── build.bat        # Windows打包脚本
├── build.spec       # PyInstaller配置
├── requirements.txt # 依赖包
├── README.md        # 使用说明
└── .gitignore      # Git忽略文件
```

## 特性

- ✅ 模糊磨砂遮罩效果
- ✅ 鼠标悬停取消模糊
- ✅ 拖动调整位置和大小
- ✅ 系统托盘图标
- ✅ 配置文件支持
- ✅ ESC键退出
- ✅ 打包成exe文件