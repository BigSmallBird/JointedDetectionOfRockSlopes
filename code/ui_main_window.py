from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1200, 800)

        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        # 主布局 - 水平布局
        main_layout = QtWidgets.QHBoxLayout(self.centralwidget)

        # 左侧面板 - 图片显示区域
        left_panel = QtWidgets.QVBoxLayout()

        # 图片显示标签
        self.image_label = QtWidgets.QLabel()
        self.image_label.setAlignment(QtCore.Qt.AlignCenter)
        self.image_label.setMinimumSize(600, 400)
        self.image_label.setStyleSheet("border: 1px solid gray; background-color: white;")
        self.image_label.setText("请上传图片")
        left_panel.addWidget(self.image_label)

        # 按钮布局
        button_layout = QtWidgets.QHBoxLayout()

        self.upload_btn = QtWidgets.QPushButton("上传图片")
        self.analyze_btn = QtWidgets.QPushButton("分析图片")
        self.reset_btn = QtWidgets.QPushButton("重置图片")

        # 初始禁用分析按钮和重置按钮
        self.analyze_btn.setEnabled(False)
        self.reset_btn.setEnabled(False)

        button_layout.addWidget(self.upload_btn)
        button_layout.addWidget(self.analyze_btn)
        button_layout.addWidget(self.reset_btn)

        left_panel.addLayout(button_layout)

        # 右侧面板 - 控制区域
        right_panel = QtWidgets.QVBoxLayout()

        # 创建选项卡
        self.tabs = QtWidgets.QTabWidget()

        # 图片信息选项卡
        self.info_tab = QtWidgets.QWidget()
        self.info_layout = QtWidgets.QVBoxLayout(self.info_tab)

        self.info_text = QtWidgets.QTextEdit()
        self.info_text.setReadOnly(True)
        self.info_text.setPlaceholderText("图片分析信息将显示在这里...")
        self.info_layout.addWidget(self.info_text)

        # 图片处理选项卡
        self.process_tab = QtWidgets.QWidget()
        self.process_layout = QtWidgets.QVBoxLayout(self.process_tab)

        # 图片处理按钮
        self.blur_btn = QtWidgets.QPushButton("模糊处理")
        self.sharpen_btn = QtWidgets.QPushButton("锐化处理")
        self.brightness_btn = QtWidgets.QPushButton("增加亮度")
        self.contrast_btn = QtWidgets.QPushButton("增加对比度")
        self.grayscale_btn = QtWidgets.QPushButton("灰度化")

        # 初始禁用所有处理按钮
        self.blur_btn.setEnabled(False)
        self.sharpen_btn.setEnabled(False)
        self.brightness_btn.setEnabled(False)
        self.contrast_btn.setEnabled(False)
        self.grayscale_btn.setEnabled(False)

        # 添加按钮到布局
        self.process_layout.addWidget(self.blur_btn)
        self.process_layout.addWidget(self.sharpen_btn)
        self.process_layout.addWidget(self.brightness_btn)
        self.process_layout.addWidget(self.contrast_btn)
        self.process_layout.addWidget(self.grayscale_btn)
        self.process_layout.addStretch()

        # 添加选项卡
        self.tabs.addTab(self.info_tab, "图片信息")
        self.tabs.addTab(self.process_tab, "图片处理")

        right_panel.addWidget(self.tabs)

        # 进度条
        self.progress_bar = QtWidgets.QProgressBar()
        self.progress_bar.setVisible(False)
        right_panel.addWidget(self.progress_bar)

        # 状态标签
        self.status_label = QtWidgets.QLabel("就绪")
        right_panel.addWidget(self.status_label)

        # 将左右面板添加到主布局
        main_layout.addLayout(left_panel, 2)  # 左侧占2份
        main_layout.addLayout(right_panel, 1)  # 右侧占1份

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "图片上传与分析工具"))
        self.info_tab.setAccessibleName(_translate("MainWindow", "图片信息"))
        self.process_tab.setAccessibleName(_translate("MainWindow", "图片处理"))