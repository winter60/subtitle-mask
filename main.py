import sys
import os
from PyQt5.QtWidgets import (QApplication, QWidget, QSystemTrayIcon,
                            QMenu, QAction, QMessageBox, QVBoxLayout,
                            QHBoxLayout, QLabel, QSpinBox, QPushButton,
                            QDialog, QSlider)
from PyQt5.QtCore import Qt, QPoint, QRect, pyqtSignal
from PyQt5.QtGui import QPainter, QColor, QPen, QIcon, QPixmap
from config import Config

class ConfigDialog(QDialog):
    """配置对话框"""
    def __init__(self, config, parent=None):
        super().__init__(parent)
        self.config = config
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("遮罩配置")
        self.setFixedSize(350, 400)

        layout = QVBoxLayout()

        # 窗口尺寸设置
        layout.addWidget(QLabel("窗口尺寸:"))

        size_layout = QHBoxLayout()
        size_layout.addWidget(QLabel("宽度:"))
        self.width_spin = QSpinBox()
        self.width_spin.setRange(50, 2000)
        self.width_spin.setValue(self.config.get('window.width'))
        size_layout.addWidget(self.width_spin)

        size_layout.addWidget(QLabel("高度:"))
        self.height_spin = QSpinBox()
        self.height_spin.setRange(30, 1000)
        self.height_spin.setValue(self.config.get('window.height'))
        size_layout.addWidget(self.height_spin)
        layout.addLayout(size_layout)

        # 透明度设置
        layout.addWidget(QLabel("\n正常透明度 (0-255):"))
        self.opacity_slider = QSlider(Qt.Horizontal)
        self.opacity_slider.setRange(0, 255)
        self.opacity_slider.setValue(self.config.get('window.opacity'))
        self.opacity_label = QLabel(str(self.config.get('window.opacity')))
        self.opacity_slider.valueChanged.connect(lambda v: self.opacity_label.setText(str(v)))

        opacity_layout = QHBoxLayout()
        opacity_layout.addWidget(self.opacity_slider)
        opacity_layout.addWidget(self.opacity_label)
        layout.addLayout(opacity_layout)

        # 模糊透明度设置
        layout.addWidget(QLabel("\n模糊透明度 (0-255):"))
        self.blur_opacity_slider = QSlider(Qt.Horizontal)
        self.blur_opacity_slider.setRange(0, 255)
        self.blur_opacity_slider.setValue(self.config.get('window.blur_opacity'))
        self.blur_opacity_label = QLabel(str(self.config.get('window.blur_opacity')))
        self.blur_opacity_slider.valueChanged.connect(lambda v: self.blur_opacity_label.setText(str(v)))

        blur_opacity_layout = QHBoxLayout()
        blur_opacity_layout.addWidget(self.blur_opacity_slider)
        blur_opacity_layout.addWidget(self.blur_opacity_label)
        layout.addLayout(blur_opacity_layout)

        # 模糊层数设置
        layout.addWidget(QLabel("\n模糊层数 (1-20):"))
        self.blur_layers_slider = QSlider(Qt.Horizontal)
        self.blur_layers_slider.setRange(1, 20)
        self.blur_layers_slider.setValue(self.config.get('window.blur_layers'))
        self.blur_layers_label = QLabel(str(self.config.get('window.blur_layers')))
        self.blur_layers_slider.valueChanged.connect(lambda v: self.blur_layers_label.setText(str(v)))

        blur_layers_layout = QHBoxLayout()
        blur_layers_layout.addWidget(self.blur_layers_slider)
        blur_layers_layout.addWidget(self.blur_layers_label)
        layout.addLayout(blur_layers_layout)

        # 边缘检测大小
        layout.addWidget(QLabel("\n边缘检测大小 (5-20):"))
        self.edge_size_slider = QSlider(Qt.Horizontal)
        self.edge_size_slider.setRange(5, 20)
        self.edge_size_slider.setValue(self.config.get('window.edge_size'))
        self.edge_size_label = QLabel(str(self.config.get('window.edge_size')))
        self.edge_size_slider.valueChanged.connect(lambda v: self.edge_size_label.setText(str(v)))

        edge_layout = QHBoxLayout()
        edge_layout.addWidget(self.edge_size_slider)
        edge_layout.addWidget(self.edge_size_label)
        layout.addLayout(edge_layout)

        # 按钮
        button_layout = QHBoxLayout()
        save_btn = QPushButton("保存")
        save_btn.clicked.connect(self.save_config)
        cancel_btn = QPushButton("取消")
        cancel_btn.clicked.connect(self.reject)

        button_layout.addWidget(save_btn)
        button_layout.addWidget(cancel_btn)
        layout.addLayout(button_layout)

        self.setLayout(layout)

    def save_config(self):
        """保存配置"""
        self.config.set('window.width', self.width_spin.value())
        self.config.set('window.height', self.height_spin.value())
        self.config.set('window.opacity', self.opacity_slider.value())
        self.config.set('window.blur_opacity', self.blur_opacity_slider.value())
        self.config.set('window.blur_layers', self.blur_layers_slider.value())
        self.config.set('window.edge_size', self.edge_size_slider.value())
        self.accept()

class SubtitleMask(QWidget):
    config_changed = pyqtSignal()

    def __init__(self, config):
        super().__init__()
        self.config = config
        self.dragging = False
        self.resizing = False
        self.drag_position = QPoint()
        self.resize_edge = None
        self.is_blurred = True
        self.init_ui()

    def init_ui(self):
        # 设置窗口属性
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool)
        self.setAttribute(Qt.WA_TranslucentBackground)

        # 从配置加载位置和大小
        self.setGeometry(
            self.config.get('window.x'),
            self.config.get('window.y'),
            self.config.get('window.width'),
            self.config.get('window.height')
        )

        # 设置鼠标追踪
        self.setMouseTracking(True)

        self.show()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        bg_color = self.config.get('appearance.background_color')

        # 根据是否模糊设置不同的透明度
        if self.is_blurred:
            # 模糊效果：绘制多层半透明矩形来模拟更强的模糊
            blur_layers = self.config.get('window.blur_layers')
            blur_opacity = self.config.get('window.blur_opacity')

            for i in range(blur_layers):
                offset = int(i * 1.5)
                opacity = max(0, blur_opacity - i * 15)
                color = QColor(bg_color[0], bg_color[1], bg_color[2], opacity)
                painter.fillRect(self.rect().adjusted(-offset, -offset, offset, offset), color)
        else:
            # 非模糊效果：绘制更透明的矩形
            opacity = self.config.get('window.opacity')
            painter.fillRect(self.rect(), QColor(bg_color[0], bg_color[1], bg_color[2], opacity))

            # 绘制边框
            border_color = self.config.get('appearance.border_color')
            pen = QPen(QColor(*border_color))
            pen.setWidth(1)
            painter.setPen(pen)
            painter.drawRect(self.rect().adjusted(1, 1, -1, -1))

    def get_resize_edge(self, pos):
        """判断鼠标在哪个边缘"""
        edge_size = self.config.get('window.edge_size')
        rect = self.rect()

        edges = []
        if pos.x() <= edge_size:
            edges.append('left')
        elif pos.x() >= rect.width() - edge_size:
            edges.append('right')

        if pos.y() <= edge_size:
            edges.append('top')
        elif pos.y() >= rect.height() - edge_size:
            edges.append('bottom')

        return edges if edges else None

    def update_cursor(self, pos):
        """根据鼠标位置更新光标"""
        edges = self.get_resize_edge(pos)

        if not edges:
            self.setCursor(Qt.ArrowCursor)
            return

        if 'left' in edges and 'top' in edges:
            self.setCursor(Qt.SizeFDiagCursor)
        elif 'right' in edges and 'bottom' in edges:
            self.setCursor(Qt.SizeFDiagCursor)
        elif 'left' in edges and 'bottom' in edges:
            self.setCursor(Qt.SizeBDiagCursor)
        elif 'right' in edges and 'top' in edges:
            self.setCursor(Qt.SizeBDiagCursor)
        elif 'left' in edges or 'right' in edges:
            self.setCursor(Qt.SizeHorCursor)
        elif 'top' in edges or 'bottom' in edges:
            self.setCursor(Qt.SizeVerCursor)

    def enterEvent(self, event):
        """鼠标进入时取消模糊效果"""
        self.is_blurred = False
        self.update()

    def leaveEvent(self, event):
        """鼠标离开时恢复模糊效果"""
        self.is_blurred = True
        self.update()

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.resize_edge = self.get_resize_edge(event.pos())

            if self.resize_edge:
                self.resizing = True
                self.drag_position = event.globalPos()
                self.start_geometry = self.geometry()
            else:
                self.dragging = True
                self.drag_position = event.globalPos() - self.frameGeometry().topLeft()

    def mouseMoveEvent(self, event):
        # 更新光标
        if not self.dragging and not self.resizing:
            self.update_cursor(event.pos())

        # 处理拖动
        if event.buttons() == Qt.LeftButton:
            if self.dragging:
                new_pos = event.globalPos() - self.drag_position
                self.move(new_pos)
                # 保存位置到配置
                self.config.set('window.x', new_pos.x())
                self.config.set('window.y', new_pos.y())
            elif self.resizing and self.resize_edge:
                self.resize_window(event.globalPos())

    def resize_window(self, global_pos):
        """调整窗口大小"""
        delta = global_pos - self.drag_position
        new_geometry = QRect(self.start_geometry)

        if 'left' in self.resize_edge:
            new_geometry.setLeft(new_geometry.left() + delta.x())
        if 'right' in self.resize_edge:
            new_geometry.setRight(new_geometry.right() + delta.x())
        if 'top' in self.resize_edge:
            new_geometry.setTop(new_geometry.top() + delta.y())
        if 'bottom' in self.resize_edge:
            new_geometry.setBottom(new_geometry.bottom() + delta.y())

        # 设置最小尺寸
        if new_geometry.width() >= 50 and new_geometry.height() >= 30:
            self.setGeometry(new_geometry)
            # 保存尺寸到配置
            self.config.set('window.width', new_geometry.width())
            self.config.set('window.height', new_geometry.height())

    def mouseReleaseEvent(self, event):
        self.dragging = False
        self.resizing = False
        self.resize_edge = None

    def keyPressEvent(self, event):
        # ESC键退出
        if event.key() == Qt.Key_Escape:
            self.close()
            QApplication.quit()

    def reload_config(self):
        """重新加载配置"""
        self.config.load_config()
        self.setGeometry(
            self.config.get('window.x'),
            self.config.get('window.y'),
            self.config.get('window.width'),
            self.config.get('window.height')
        )
        self.update()

class MainApp(QApplication):
    def __init__(self, argv):
        super().__init__(argv)
        self.config = Config()
        self.mask_window = None
        self.tray_icon = None
        self.init_ui()

    def init_ui(self):
        # 创建系统托盘图标
        self.create_tray_icon()

        # 创建遮罩窗口
        self.show_mask()

    def create_tray_icon(self):
        """创建系统托盘图标"""
        # 创建图标（简单的彩色方块作为图标）
        pixmap = QPixmap(16, 16)
        pixmap.fill(QColor(100, 100, 100, 200))
        icon = QIcon(pixmap)

        # 创建托盘图标
        self.tray_icon = QSystemTrayIcon(icon, self)
        self.tray_icon.setToolTip("字幕遮罩")

        # 创建托盘菜单
        tray_menu = QMenu()

        # 显示/隐藏遮罩
        toggle_action = QAction("显示/隐藏遮罩", self)
        toggle_action.triggered.connect(self.toggle_mask)
        tray_menu.addAction(toggle_action)

        # 配置
        config_action = QAction("配置", self)
        config_action.triggered.connect(self.show_config_dialog)
        tray_menu.addAction(config_action)

        tray_menu.addSeparator()

        # 退出
        quit_action = QAction("退出", self)
        quit_action.triggered.connect(self.quit_app)
        tray_menu.addAction(quit_action)

        self.tray_icon.setContextMenu(tray_menu)

        # 双击托盘图标显示/隐藏
        self.tray_icon.activated.connect(self.on_tray_activated)

        # 显示托盘图标
        self.tray_icon.show()

    def on_tray_activated(self, reason):
        """托盘图标激活事件"""
        if reason == QSystemTrayIcon.DoubleClick:
            self.toggle_mask()

    def toggle_mask(self):
        """显示/隐藏遮罩"""
        if self.mask_window:
            if self.mask_window.isVisible():
                self.mask_window.hide()
            else:
                self.mask_window.show()
        else:
            self.show_mask()

    def show_mask(self):
        """显示遮罩窗口"""
        if not self.mask_window:
            self.mask_window = SubtitleMask(self.config)
            self.mask_window.config_changed.connect(self.on_config_changed)
        self.mask_window.show()

    def show_config_dialog(self):
        """显示配置对话框"""
        dialog = ConfigDialog(self.config)
        if dialog.exec_() == QDialog.Accepted:
            if self.mask_window:
                self.mask_window.reload_config()

    def on_config_changed(self):
        """配置变化时的处理"""
        if self.mask_window:
            self.mask_window.reload_config()

    def quit_app(self):
        """退出应用"""
        if self.mask_window:
            self.mask_window.close()
        self.tray_icon.hide()
        self.quit()

def main():
    app = MainApp(sys.argv)
    app.setQuitOnLastWindowClosed(False)  # 关闭窗口不退出程序，保持托盘运行
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()