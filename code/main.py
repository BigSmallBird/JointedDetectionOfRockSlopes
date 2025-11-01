import sys
from turtle import mode
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont, QPalette, QColor, QPixmap, QImage
from PyQt5.QtWidgets import (QApplication, QMainWindow, QFileDialog, QMessageBox, QLineEdit)
from ui_login_window import Ui_LoginWindow
from ui_main_window import Ui_MainWindow
import cv2
import numpy as np
from model import Model


class LoginWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_LoginWindow()
        self.ui.setupUi(self)

        # 模拟用户数据库
        self.users = {
            "admin": "admin123"  # 默认用户
        }

        # 连接信号和槽
        self.connect_signals()

    def connect_signals(self):
        """连接信号和槽"""
        # 登录页面信号
        self.ui.login_button.clicked.connect(self.login)
        self.ui.register_link.mousePressEvent = self.switch_to_register

        # 注册页面信号
        self.ui.register_button.clicked.connect(self.register)
        self.ui.login_link.mousePressEvent = self.switch_to_login

    def switch_to_register(self, event):
        """切换到注册页面"""
        self.ui.stacked_widget.setCurrentIndex(1)
        # 清空注册表单
        self.ui.register_username_input.clear()
        self.ui.register_password_input.clear()
        self.ui.confirm_password_input.clear()

    def switch_to_login(self, event):
        """切换到登录页面"""
        self.ui.stacked_widget.setCurrentIndex(0)
        # 清空登录表单
        self.ui.login_username_input.clear()
        self.ui.login_password_input.clear()

    def login(self):
        """登录验证"""
        # 获取输入的用户名和密码
        username = self.ui.login_username_input.text().strip()
        password = self.ui.login_password_input.text().strip()

        # 验证输入
        if not username or not password:
            QMessageBox.warning(self, '输入错误', '请输入用户名和密码！')
            return

        # 验证用户
        if username in self.users and self.users[username] == password:
            QMessageBox.information(self, '登录成功', f'欢迎回来，{username}！')
            # 登录成功后跳转到主应用界面
            self.open_main_application()
        else:
            QMessageBox.warning(self, '登录失败', '用户名或密码错误！')

    def register(self):
        """用户注册"""
        # 获取输入的用户名和密码
        username = self.ui.register_username_input.text().strip()
        password = self.ui.register_password_input.text().strip()
        confirm_password = self.ui.confirm_password_input.text().strip()

        # 验证输入
        if not username or not password or not confirm_password:
            QMessageBox.warning(self, '输入错误', '请填写所有字段！')
            return

        if password != confirm_password:
            QMessageBox.warning(self, '输入错误', '两次输入的密码不一致！')
            return

        if len(password) < 6:
            QMessageBox.warning(self, '输入错误', '密码长度至少为6位！')
            return

        # 检查用户名是否已存在
        if username in self.users:
            QMessageBox.warning(self, '注册失败', '用户名已存在！')
            return

        # 注册新用户
        self.users[username] = password
        QMessageBox.information(self, '注册成功', '注册成功，请返回登录！')
        # 切换到登录页面
        self.switch_to_login(None)

    def open_main_application(self):
        """打开主应用界面"""
        self.main_window = ImageAnalysisToolUI()
        self.main_window.show()
        self.close()  # 关闭登录窗口


class ImageAnalysisToolUI(QMainWindow):
    def __init__(self):
        super().__init__()
        self.image_path = None
        self.cv_img = None  # 新增：用于存储opencv格式图片
        self.model = None   # 新增：模型实例按需初始化
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # 初始化界面状态
        self.init_ui_state()

        # 连接信号和槽
        self.connect_signals()

    def init_ui_state(self):
        """初始化界面状态"""
        # 设置初始文本
        self.ui.image_label.setText("请上传图片")
        self.ui.info_text.setPlaceholderText("图片分析信息将显示在这里...")
        self.ui.status_label.setText("就绪")

        # 初始禁用按钮
        self.ui.analyze_btn.setEnabled(False)
        self.ui.reset_btn.setEnabled(False)
        self.ui.blur_btn.setEnabled(False)
        self.ui.sharpen_btn.setEnabled(False)
        self.ui.brightness_btn.setEnabled(False)
        self.ui.contrast_btn.setEnabled(False)
        self.ui.grayscale_btn.setEnabled(False)

        # 隐藏进度条
        self.ui.progress_bar.setVisible(False)

    def connect_signals(self):
        """连接信号和槽"""
        self.ui.upload_btn.clicked.connect(self.upload_image)
        self.ui.analyze_btn.clicked.connect(self.analyze_image)
        self.ui.reset_btn.clicked.connect(self.reset_image)
        self.ui.blur_btn.clicked.connect(self.apply_blur)
        self.ui.sharpen_btn.clicked.connect(self.apply_sharpen)
        self.ui.brightness_btn.clicked.connect(self.increase_brightness)
        self.ui.contrast_btn.clicked.connect(self.increase_contrast)
        self.ui.grayscale_btn.clicked.connect(self.convert_grayscale)

    def upload_image(self):
        """上传图片"""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "选择图片",
            "",
            "图片文件 (*.png *.jpg *.jpeg *.bmp *.gif)"
        )

        if file_path:
            self.image_path = file_path
            self.load_image()

    def load_image(self):
        """加载图片"""
        try:
            # 直接使用QPixmap加载图片
            pixmap = QPixmap(self.image_path)
            if pixmap.isNull():
                QMessageBox.critical(self, "错误", "无法加载图片文件")
                return

            # OpenCV加载图片，兼容中文路径
            self.cv_img = cv2.imdecode(
                np.fromfile(self.image_path, dtype=np.uint8), cv2.IMREAD_COLOR
            )

            # 显示图片
            self.display_image(pixmap)

            # 启用按钮
            self.ui.analyze_btn.setEnabled(True)
            self.ui.reset_btn.setEnabled(True)
            self.ui.blur_btn.setEnabled(True)
            self.ui.sharpen_btn.setEnabled(True)
            self.ui.brightness_btn.setEnabled(True)
            self.ui.contrast_btn.setEnabled(True)
            self.ui.grayscale_btn.setEnabled(True)

            self.ui.status_label.setText(f"已加载图片: {self.image_path}")

        except Exception as e:
            QMessageBox.critical(self, "错误", f"无法加载图片: {str(e)}")

    def display_image(self, pixmap):
        """显示图片"""
        # 缩放图片以适应标签大小
        scaled_pixmap = pixmap.scaled(
            self.ui.image_label.width(),
            self.ui.image_label.height(),
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation
        )

        self.ui.image_label.setPixmap(scaled_pixmap)

    def analyze_image(self):
        """分析图片（调用YOLO+传统检测）"""
        if not self.image_path or self.cv_img is None:
            return

        # 显示进度条
        self.ui.progress_bar.setVisible(True)
        self.ui.progress_bar.setValue(0)
        QApplication.processEvents()

        try:
            # 初始化模型，只创建一次
            if self.model is None:
                self.model = Model(self.cv_img)
            else:
                self.model.img = self.cv_img

            result_img = self.model.get_the_handleImg(self.cv_img)

            if result_img is not None:
                # OpenCV(BGR)转QPixmap显示
                show_img = cv2.cvtColor(result_img, cv2.COLOR_BGR2RGB)
                h, w, ch = show_img.shape
                bytes_per_line = ch * w
                qt_img = QImage(show_img.data, w, h, bytes_per_line, QImage.Format_RGB888).copy()
                pixmap = QPixmap.fromImage(qt_img)
                self.display_image(pixmap)
                self.cv_img = result_img  # 保存为当前图片，便于后面操作
                self.ui.status_label.setText("YOLO+传统方法分析完成")
            else:
                QMessageBox.warning(self, "分析失败", "模型分析未产生有效结果")
        except Exception as e:
            QMessageBox.critical(self, "分析出错", str(e))

        self.ui.progress_bar.setVisible(False)

    def reset_image(self):
        """重置图片"""
        if self.image_path:
            # 重新从文件加载，cv图也一并重置
            self.cv_img = cv2.imdecode(
                np.fromfile(self.image_path, dtype=np.uint8), cv2.IMREAD_COLOR
            )
            pixmap = QPixmap(self.image_path)
            self.display_image(pixmap)
            self.ui.status_label.setText("图片已重置")

    # 以下为空的图片处理函数 - 仅UI演示
    def apply_blur(self):
        self.ui.status_label.setText("模糊处理功能 (演示)")
        QMessageBox.information(self, "功能演示", "模糊处理功能 - 实际应用中这里会实现模糊算法")

    def apply_sharpen(self):
        self.ui.status_label.setText("锐化处理功能 (演示)")
        QMessageBox.information(self, "功能演示", "锐化处理功能 - 实际应用中这里会实现锐化算法")

    def increase_brightness(self):
        self.ui.status_label.setText("亮度调整功能 (演示)")
        QMessageBox.information(self, "功能演示", "亮度调整功能 - 实际应用中这里会实现亮度调整算法")

    def increase_contrast(self):
        self.ui.status_label.setText("对比度调整功能 (演示)")
        QMessageBox.information(self, "功能演示", "对比度调整功能 - 实际应用中这里会实现对比度调整算法")

    def convert_grayscale(self):
        self.ui.status_label.setText("灰度化功能 (演示)")
        QMessageBox.information(self, "功能演示", "灰度化功能 - 实际应用中这里会实现灰度转换算法")


if __name__ == '__main__':
    app = QApplication(sys.argv)

    # 设置应用样式
    app.setStyle('Fusion')

    # 创建并显示登录窗口
    login_window = LoginWindow()
    login_window.show()

    sys.exit(app.exec_())