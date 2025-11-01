from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_LoginWindow(object):
    def setupUi(self, LoginWindow):
        LoginWindow.setObjectName("LoginWindow")
        LoginWindow.resize(800, 700)
        LoginWindow.setFixedSize(800, 700)

        # 设置背景色
        palette = QtGui.QPalette()
        palette.setColor(QtGui.QPalette.Window, QtGui.QColor(245, 245, 245))
        LoginWindow.setPalette(palette)

        self.centralwidget = QtWidgets.QWidget(LoginWindow)
        self.centralwidget.setObjectName("centralwidget")

        # 创建堆叠窗口
        self.stacked_widget = QtWidgets.QStackedWidget(self.centralwidget)
        self.stacked_widget.setGeometry(QtCore.QRect(0, 0, 800, 700))

        # 创建登录页面
        self.login_page = QtWidgets.QWidget()
        self.setup_login_page()
        self.stacked_widget.addWidget(self.login_page)

        # 创建注册页面
        self.register_page = QtWidgets.QWidget()
        self.setup_register_page()
        self.stacked_widget.addWidget(self.register_page)

        LoginWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(LoginWindow)
        QtCore.QMetaObject.connectSlotsByName(LoginWindow)

    def setup_login_page(self):
        self.login_page.setObjectName("login_page")
        layout = QtWidgets.QVBoxLayout(self.login_page)
        layout.setAlignment(QtCore.Qt.AlignCenter)
        layout.setSpacing(30)

        # 添加顶部间距
        layout.addStretch(1)

        # 标题
        self.login_title = QtWidgets.QLabel("登录")
        self.login_title.setAlignment(QtCore.Qt.AlignCenter)
        font = QtGui.QFont()
        font.setPointSize(24)
        font.setBold(True)
        self.login_title.setFont(font)
        layout.addWidget(self.login_title)

        # 表单容器
        form_frame = QtWidgets.QFrame()
        form_frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        form_frame.setStyleSheet("QFrame { background-color: white; border-radius: 10px; padding: 20px; }")
        form_frame.setFixedWidth(300)
        form_layout = QtWidgets.QVBoxLayout(form_frame)
        form_layout.setSpacing(20)

        # 用户名输入
        username_layout = QtWidgets.QVBoxLayout()
        username_layout.setSpacing(5)

        username_label = QtWidgets.QLabel("用户名：")
        username_label.setStyleSheet("font-size: 14px; color: #666;")
        username_layout.addWidget(username_label)

        self.login_username_input = QtWidgets.QLineEdit()
        self.login_username_input.setPlaceholderText("请输入用户名")
        self.login_username_input.setStyleSheet("""
            QLineEdit {
                border: 1px solid #ddd;
                border-radius: 5px;
                padding: 10px;
                font-size: 14px;
            }
            QLineEdit:focus {
                border: 1px solid #4a90e2;
            }
        """)
        username_layout.addWidget(self.login_username_input)
        form_layout.addLayout(username_layout)

        # 密码输入 - 修正这里
        password_layout = QtWidgets.QVBoxLayout()
        password_layout.setSpacing(5)

        password_label = QtWidgets.QLabel("密码：")
        password_label.setStyleSheet("font-size: 14px; color: #666;")
        password_layout.addWidget(password_label)

        self.login_password_input = QtWidgets.QLineEdit()
        self.login_password_input.setPlaceholderText("请输入密码")
        # 修正：使用 QtWidgets.QLineEdit.Password
        self.login_password_input.setEchoMode(QtWidgets.QLineEdit.Password)
        self.login_password_input.setStyleSheet("""
            QLineEdit {
                border: 1px solid #ddd;
                border-radius: 5px;
                padding: 10px;
                font-size: 14px;
            }
            QLineEdit:focus {
                border: 1px solid #4a90e2;
            }
        """)
        password_layout.addWidget(self.login_password_input)
        form_layout.addLayout(password_layout)

        # 记住密码
        self.remember_checkbox = QtWidgets.QCheckBox("记住")
        self.remember_checkbox.setStyleSheet("QCheckBox { font-size: 14px; color: #666; }")
        form_layout.addWidget(self.remember_checkbox)

        # 登录按钮
        self.login_button = QtWidgets.QPushButton("登录")
        self.login_button.setStyleSheet("""
            QPushButton {
                background-color: #4a90e2;
                color: white;
                border: none;
                border-radius: 5px;
                padding: 12px;
                font-size: 16px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #3a80d2;
            }
            QPushButton:pressed {
                background-color: #2a70c2;
            }
        """)
        self.login_button.setCursor(QtCore.Qt.PointingHandCursor)
        form_layout.addWidget(self.login_button)

        layout.addWidget(form_frame)
        layout.addStretch(1)

        # 注册链接
        link_layout = QtWidgets.QHBoxLayout()
        link_layout.setAlignment(QtCore.Qt.AlignCenter)

        register_label = QtWidgets.QLabel("还没有账号？")
        register_label.setStyleSheet("color: #666; font-size: 14px;")
        link_layout.addWidget(register_label)

        self.register_link = QtWidgets.QLabel("注册")
        self.register_link.setStyleSheet("QLabel { color: #4a90e2; font-size: 14px; text-decoration: underline; }")
        self.register_link.setCursor(QtCore.Qt.PointingHandCursor)
        link_layout.addWidget(self.register_link)

        layout.addLayout(link_layout)

    def setup_register_page(self):
        self.register_page.setObjectName("register_page")
        layout = QtWidgets.QVBoxLayout(self.register_page)
        layout.setAlignment(QtCore.Qt.AlignCenter)
        layout.setSpacing(30)

        # 添加顶部间距
        layout.addStretch(1)

        # 标题
        self.register_title = QtWidgets.QLabel("注册")
        self.register_title.setAlignment(QtCore.Qt.AlignCenter)
        font = QtGui.QFont()
        font.setPointSize(24)
        font.setBold(True)
        self.register_title.setFont(font)
        layout.addWidget(self.register_title)

        # 表单容器
        form_frame = QtWidgets.QFrame()
        form_frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        form_frame.setStyleSheet("QFrame { background-color: white; border-radius: 10px; padding: 20px; }")
        form_frame.setFixedWidth(300)
        form_layout = QtWidgets.QVBoxLayout(form_frame)
        form_layout.setSpacing(20)

        # 用户名输入
        username_layout = QtWidgets.QVBoxLayout()
        username_layout.setSpacing(5)

        username_label = QtWidgets.QLabel("用户名：")
        username_label.setStyleSheet("font-size: 14px; color: #666;")
        username_layout.addWidget(username_label)

        self.register_username_input = QtWidgets.QLineEdit()
        self.register_username_input.setPlaceholderText("请输入用户名")
        self.register_username_input.setStyleSheet("""
            QLineEdit {
                border: 1px solid #ddd;
                border-radius: 5px;
                padding: 10px;
                font-size: 14px;
            }
            QLineEdit:focus {
                border: 1px solid #4a90e2;
            }
        """)
        username_layout.addWidget(self.register_username_input)
        form_layout.addLayout(username_layout)

        # 密码输入 - 修正这里
        password_layout = QtWidgets.QVBoxLayout()
        password_layout.setSpacing(5)

        password_label = QtWidgets.QLabel("密码：")
        password_label.setStyleSheet("font-size: 14px; color: #666;")
        password_layout.addWidget(password_label)

        self.register_password_input = QtWidgets.QLineEdit()
        self.register_password_input.setPlaceholderText("请输入密码")
        # 修正：使用 QtWidgets.QLineEdit.Password
        self.register_password_input.setEchoMode(QtWidgets.QLineEdit.Password)
        self.register_password_input.setStyleSheet("""
            QLineEdit {
                border: 1px solid #ddd;
                border-radius: 5px;
                padding: 10px;
                font-size: 14px;
            }
            QLineEdit:focus {
                border: 1px solid #4a90e2;
            }
        """)
        password_layout.addWidget(self.register_password_input)
        form_layout.addLayout(password_layout)

        # 确认密码 - 修正这里
        confirm_layout = QtWidgets.QVBoxLayout()
        confirm_layout.setSpacing(5)

        confirm_label = QtWidgets.QLabel("确认密码：")
        confirm_label.setStyleSheet("font-size: 14px; color: #666;")
        confirm_layout.addWidget(confirm_label)

        self.confirm_password_input = QtWidgets.QLineEdit()
        self.confirm_password_input.setPlaceholderText("请再次输入密码")
        # 修正：使用 QtWidgets.QLineEdit.Password
        self.confirm_password_input.setEchoMode(QtWidgets.QLineEdit.Password)
        self.confirm_password_input.setStyleSheet("""
            QLineEdit {
                border: 1px solid #ddd;
                border-radius: 5px;
                padding: 10px;
                font-size: 14px;
            }
            QLineEdit:focus {
                border: 1px solid #4a90e2;
            }
        """)
        confirm_layout.addWidget(self.confirm_password_input)
        form_layout.addLayout(confirm_layout)

        # 注册按钮
        self.register_button = QtWidgets.QPushButton("注册")
        self.register_button.setStyleSheet("""
            QPushButton {
                background-color: #4a90e2;
                color: white;
                border: none;
                border-radius: 5px;
                padding: 12px;
                font-size: 16px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #3a80d2;
            }
            QPushButton:pressed {
                background-color: #2a70c2;
            }
        """)
        self.register_button.setCursor(QtCore.Qt.PointingHandCursor)
        form_layout.addWidget(self.register_button)

        layout.addWidget(form_frame)
        layout.addStretch(1)

        # 登录链接
        link_layout = QtWidgets.QHBoxLayout()
        link_layout.setAlignment(QtCore.Qt.AlignCenter)

        login_label = QtWidgets.QLabel("已有账号？")
        login_label.setStyleSheet("color: #666; font-size: 14px;")
        link_layout.addWidget(login_label)

        self.login_link = QtWidgets.QLabel("登录")
        self.login_link.setStyleSheet("QLabel { color: #4a90e2; font-size: 14px; text-decoration: underline; }")
        self.login_link.setCursor(QtCore.Qt.PointingHandCursor)
        link_layout.addWidget(self.login_link)

        layout.addLayout(link_layout)

    def retranslateUi(self, LoginWindow):
        _translate = QtCore.QCoreApplication.translate
        LoginWindow.setWindowTitle(_translate("LoginWindow", "登录/注册"))