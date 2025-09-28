import sys
from PyQt5.QtWidgets import QApplication, QWidget
from PyQt5.QtCore import Qt, QPoint, QRect
from PyQt5.QtGui import QPainter, QColor, QBrush, QPen

class SubtitleMask(QWidget):
    def __init__(self):
        super().__init__()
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

        # 初始位置和大小
        self.setGeometry(500, 300, 400, 100)

        # 设置鼠标追踪
        self.setMouseTracking(True)

        self.show()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        # 根据是否模糊设置不同的透明度
        if self.is_blurred:
            # 模糊效果：绘制多层半透明矩形来模拟更强的模糊
            for i in range(10):
                offset = int(i * 1.5)
                color = QColor(0, 0, 0, 200 - i * 15)
                painter.fillRect(self.rect().adjusted(-offset, -offset, offset, offset), color)
        else:
            # 非模糊效果：绘制更透明的矩形
            painter.fillRect(self.rect(), QColor(0, 0, 0, 80))

            # 绘制边框
            pen = QPen(QColor(255, 255, 255, 60))
            pen.setWidth(1)
            painter.setPen(pen)
            painter.drawRect(self.rect().adjusted(1, 1, -1, -1))

    def get_resize_edge(self, pos):
        """判断鼠标在哪个边缘"""
        edge_size = 10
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
                self.move(event.globalPos() - self.drag_position)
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

    def mouseReleaseEvent(self, event):
        self.dragging = False
        self.resizing = False
        self.resize_edge = None

    def keyPressEvent(self, event):
        # ESC键退出
        if event.key() == Qt.Key_Escape:
            self.close()

def main():
    app = QApplication(sys.argv)
    mask = SubtitleMask()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()