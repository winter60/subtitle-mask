# 字幕遮罩工具

一个用于遮挡屏幕字幕的透明遮罩工具，支持模糊效果、拖动调整和系统托盘。

## 功能特点

- **模糊磨砂效果**：默认显示模糊效果，鼠标悬停时自动变透明
- **灵活调整**：
  - 鼠标拖动中央区域移动位置
  - 鼠标拖动边缘调整大小
  - 所有位置和大小变化自动保存
- **系统托盘**：
  - 双击托盘图标显示/隐藏遮罩
  - 右键菜单提供配置和退出选项
- **可配置参数**：
  - 窗口尺寸和位置
  - 正常透明度和模糊透明度
  - 模糊层数和效果强度
  - 边缘检测大小

## 使用方法

### 运行源代码
```bash
# 安装依赖
pip install PyQt5

# 运行主程序
python main.py
```

### 构建可执行文件
```bash
# Windows用户直接运行
build.bat

# 或手动使用PyInstaller
pip install pyinstaller
pyinstaller --onefile --windowed --name SubtitleMask main.py
```

构建完成后，可执行文件位于 `dist/SubtitleMask.exe`

## 操作说明

- **ESC键**：退出程序
- **鼠标移入**：取消模糊效果，显示清晰遮罩
- **鼠标移出**：恢复模糊效果
- **左键拖动中央**：移动遮罩位置
- **左键拖动边缘**：调整遮罩大小
- **双击托盘图标**：显示/隐藏遮罩
- **右键托盘图标**：打开菜单（配置、退出等）

## 配置文件

配置文件自动保存在用户目录：
- Windows: `C:\Users\用户名\.subtitle_mask\config.json`
- Linux/Mac: `~/.subtitle_mask/config.json`

可以直接编辑配置文件或使用程序内的配置对话框。

## 配置参数说明

```json
{
    "window": {
        "width": 400,           // 窗口宽度
        "height": 100,          // 窗口高度
        "x": 500,              // 窗口X坐标
        "y": 300,              // 窗口Y坐标
        "opacity": 80,         // 正常透明度 (0-255)
        "blur_opacity": 200,   // 模糊时的透明度
        "blur_layers": 10,     // 模糊层数
        "edge_size": 10        // 边缘检测大小
    },
    "appearance": {
        "border_color": [255, 255, 255, 60],  // 边框颜色 RGBA
        "background_color": [0, 0, 0]         // 背景颜色 RGB
    }
}
```

## 系统要求

- Python 3.6+
- PyQt5
- Windows/Linux/macOS

## 许可证

MIT License