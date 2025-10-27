import sys
import os
import subprocess
import platform
import shutil
import tempfile
from pathlib import Path
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                            QLabel, QLineEdit, QPushButton, QTabWidget, QTextEdit, 
                            QMessageBox, QFileDialog, QCheckBox, QComboBox, QProgressBar,
                            QFrame, QGridLayout, QDialog, QDialogButtonBox, QMenuBar, 
                            QMenu, QAction, QActionGroup, QSplitter, QListWidget, QListWidgetItem,
                            QGroupBox, QRadioButton, QScrollArea, QToolBar, QStatusBar,
                            QSystemTrayIcon, QSpacerItem, QSizePolicy, QInputDialog,
                            QProgressDialog)
from PyQt5.QtCore import Qt, QPropertyAnimation, QRect, QEasingCurve, pyqtProperty, QTimer, QThread, pyqtSignal, QSize, QTranslator, QLocale
from PyQt5.QtGui import QFont, QColor, QPalette, QPainter, QPainterPath, QRegion, QIcon, QPixmap, QTextCursor
import threading
import json
import webbrowser
import psutil
import time
import glob

# 翻译字典
TRANSLATIONS = {
    'zh_CN': {
        # 主窗口
        'window_title': "GUInstaller",
        'menu_file': "文件",
        'menu_tools': "工具",
        'menu_view': "视图",
        'menu_help': "帮助",
        'action_new_project': "新建项目",
        'action_exit': "退出",
        'action_terminal': "命令终端",
        'action_python_manager': "Python环境管理",
        'action_about': "关于 GUInstaller",
        'theme_light': "浅色主题",
        'theme_dark': "暗色主题",
        'language_chinese': "中文",
        'language_english': "English",
        'project_list_title': "项目列表",
        'add_project_btn': "添加新项目",
        'menu_theme': '主题',
        'menu_language': '语言',
        
        # 项目配置
        'project_name': "项目名称:",
        'project_dir': "项目目录:",
        'main_file': "主文件:",
        'icon_file': "图标文件:",
        'python_env': "Python环境:",
        'target_platform': "目标平台:",
        'onefile_package': "单文件打包",
        'no_console': "无控制台窗口",
        'clean_build': "清理构建缓存",
        'start_build': "开始打包",
        'build_output': "打包输出:",
        
        # 自动化操作
        'auto_operations': "打包后自动化操作",
        'show_completion_dialog': "显示完成对话框",
        'delete_source': "删除源文件",
        'execute_command': "执行命令",
        'command_placeholder': "输入要执行的命令...",
        'shutdown_after': "打包完成后关机",
        'shutdown_options': ["立即", "5分钟后", "10分钟后", "30分钟后"],
        
        # 对话框
        'about': "关于",
        'version': "版本",
        'platform': "平台",
        'github_repo': "GitHub 仓库",
        'documentation': "使用文档",
        'report_issue': "报告问题",
        'ok': "确定",
        'cancel': "取消",
        'close': "关闭",
        'browse': "选择...",
        
        # 终端
        'command_terminal': "命令终端",
        'command': "命令:",
        'execute': "执行",
        'clear_output': "清空输出",
        'install_package': "安装库",
        'pyinstaller_commands': "打包命令",
        
        # 打包完成
        'build_complete': "打包完成",
        'build_complete_title': "🎉 打包完成!",
        'build_info': "构建信息:",
        'project': "项目:",
        'output_dir': "输出目录:",
        'build_time': "构建时间:",
        'file_size': "文件大小:",
        'generated_files': "生成的文件:",
        'open_directory': "打开目录",
        'finish': "完成",
        
        # Python环境管理
        'python_manager': "Python环境管理",
        'auto_detect_python': "自动检测Python",
        'available_environments': "可用的Python环境:",
        'environment_details': "环境详情:",
        'add_environment': "添加环境",
        'remove_environment': "移除环境",
        'refresh': "刷新",
        'check_python_version': "检查Python版本",
        'check_pyinstaller': "检查PyInstaller",
        'install_pyinstaller': "安装PyInstaller",
        'install_package_prompt': "安装Python库",
        'enter_package_name': "请输入要安装的库名:",
        'install': "安装",
        
        # 系统检查
        'system_check': "系统环境检查",
        'retry_check': "重试检查",
        'continue_startup': "继续启动",
        'quit_program': "退出程序",
        
        # 消息
        'warning': "警告",
        'error': "错误",
        'info': "提示",
        'success': "成功",
        
        # 默认Python环境选项
        'default_python_env': "默认Python环境 (使用pyinstaller命令)"
    },
    'en_US': {
        # Main Window
        'window_title': "GUInstaller",
        'menu_file': "File",
        'menu_tools': "Tools",
        'menu_view': "View",
        'menu_help': "Help",
        'action_new_project': "New Project",
        'action_exit': "Exit",
        'action_terminal': "Command Terminal",
        'action_python_manager': "Python Environment Manager",
        'action_about': "About GUInstaller",
        'theme_light': "Light Theme",
        'theme_dark': "Dark Theme",
        'language_chinese': "中文",
        'language_english': "English",
        'project_list_title': "Project List",
        'add_project_btn': "Add New Project",
        'menu_theme': 'Theme',
        'menu_language': 'Language',
        
        # Project Configuration
        'project_name': "Project Name:",
        'project_dir': "Project Directory:",
        'main_file': "Main File:",
        'icon_file': "Icon File:",
        'python_env': "Python Environment:",
        'target_platform': "Target Platform:",
        'onefile_package': "One File Package",
        'no_console': "No Console Window",
        'clean_build': "Clean Build Cache",
        'start_build': "Start Build",
        'build_output': "Build Output:",
        
        # Automation Operations
        'auto_operations': "Post-build Automation",
        'show_completion_dialog': "Show Completion Dialog",
        'delete_source': "Delete Source Files",
        'execute_command': "Execute Command",
        'command_placeholder': "Enter command to execute...",
        'shutdown_after': "Shutdown After Build",
        'shutdown_options': ["Immediately", "5 minutes later", "10 minutes later", "30 minutes later"],
        
        # Dialogs
        'about': "About",
        'version': "Version",
        'platform': "Platform",
        'github_repo': "GitHub Repository",
        'documentation': "Documentation",
        'report_issue': "Report Issue",
        'ok': "OK",
        'cancel': "Cancel",
        'close': "Close",
        'browse': "Browse...",
        
        # Terminal
        'command_terminal': "Command Terminal",
        'command': "Command:",
        'execute': "Execute",
        'clear_output': "Clear Output",
        'install_package': "Install Package",
        'pyinstaller_commands': "PyInstaller Commands",
        
        # Build Complete
        'build_complete': "Build Complete",
        'build_complete_title': "🎉 Build Complete!",
        'build_info': "Build Information:",
        'project': "Project:",
        'output_dir': "Output Directory:",
        'build_time': "Build Time:",
        'file_size': "File Size:",
        'generated_files': "Generated Files:",
        'open_directory': "Open Directory",
        'finish': "Finish",
        
        # Python Environment Management
        'python_manager': "Python Environment Manager",
        'auto_detect_python': "Auto Detect Python",
        'available_environments': "Available Python Environments:",
        'environment_details': "Environment Details:",
        'add_environment': "Add Environment",
        'remove_environment': "Remove Environment",
        'refresh': "Refresh",
        'check_python_version': "Check Python Version",
        'check_pyinstaller': "Check PyInstaller",
        'install_pyinstaller': "Install PyInstaller",
        'install_package_prompt': "Install Python Package",
        'enter_package_name': "Please enter package name:",
        'install': "Install",
        
        # System Check
        'system_check': "System Environment Check",
        'retry_check': "Retry Check",
        'continue_startup': "Continue Startup",
        'quit_program': "Quit Program",
        
        # Messages
        'warning': "Warning",
        'error': "Error",
        'info': "Information",
        'success': "Success",
        
        # Default Python Environment Option
        'default_python_env': "Default Python Environment (use pyinstaller command)"
    }
}

class Translator:
    def __init__(self):
        self.current_language = 'zh_CN'
        self.translator = QTranslator()
        
    def set_language(self, language):
        self.current_language = language
        return True
        
    def tr(self, key):
        """翻译键值对"""
        if self.current_language in TRANSLATIONS and key in TRANSLATIONS[self.current_language]:
            return TRANSLATIONS[self.current_language][key]
        return key

# 创建全局翻译器实例
translator = Translator()

# 关于对话框
class AboutDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()
        
    def setup_ui(self):
        self.setWindowTitle(translator.tr('about') + " GUInstaller")
        self.setModal(True)
        self.setFixedSize(400, 450)
        
        layout = QVBoxLayout()
        
        # 程序图标和名称
        header_widget = QWidget()
        header_layout = QHBoxLayout(header_widget)
        
        # 图标标签
        icon_label = QLabel("📦")
        icon_label.setStyleSheet("font-size: 64px; margin: 10px;")
        header_layout.addWidget(icon_label)
        
        # 程序信息
        info_widget = QWidget()
        info_layout = QVBoxLayout(info_widget)
        
        name_label = QLabel("GUInstaller")
        name_label.setStyleSheet("font-size: 24px; font-weight: bold;")
        info_layout.addWidget(name_label)
        
        version_label = QLabel(f"{translator.tr('version')} 1.0.0")
        version_label.setStyleSheet("font-size: 14px; color: #888;")
        info_layout.addWidget(version_label)
        
        header_layout.addWidget(info_widget)
        layout.addWidget(header_widget)
        
        # 分隔线
        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setFrameShadow(QFrame.Sunken)
        layout.addWidget(line)
        
        # 描述信息
        if translator.current_language == 'zh_CN':
            description_text = (
                "GUInstaller 是一个专业的Python应用程序打包工具。The GUI for PyInstaller.\n"
                "提供直观的图形界面来管理和打包您的Python项目。\n\n"
                "支持跨平台打包：\n"
                "• Windows: 生成 .exe 文件\n"
                "• macOS: 生成 .app 文件\n"
                "• Linux: 生成可执行文件"
            )
        else:
            description_text = (
                "GUInstaller is a professional Python application packaging tool.The GUI for PyInstaller.\n"
                "providing an intuitive graphical interface to manage and package your Python projects.\n\n"
                "Cross-platform packaging support:\n"
                "• Windows: Generate .exe files\n"
                "• macOS: Generate .app files\n"
                "• Linux: Generate executable files"
            )
        
        description = QLabel(description_text)
        description.setWordWrap(True)
        description.setStyleSheet("margin: 10px;")
        layout.addWidget(description)
        
        # 技术信息
        tech_frame = QFrame()
        tech_frame.setFrameStyle(QFrame.Box)
        tech_layout = QVBoxLayout(tech_frame)
        
        tech_title = QLabel("技术信息" if translator.current_language == 'zh_CN' else "Technical Information")
        tech_title.setStyleSheet("font-weight: bold;")
        tech_layout.addWidget(tech_title)
        
        # Python版本
        python_version = sys.version.split()[0]
        tech_layout.addWidget(QLabel(f"Python {translator.tr('version')}: {python_version}"))
        
        # Qt版本
        from PyQt5.QtCore import QT_VERSION_STR
        tech_layout.addWidget(QLabel(f"Qt {translator.tr('version')}: {QT_VERSION_STR}"))
        
        # PyQt版本
        try:
            from PyQt5.QtCore import PYQT_VERSION_STR
            tech_layout.addWidget(QLabel(f"PyQt {translator.tr('version')}: {PYQT_VERSION_STR}"))
        except ImportError:
            pass
        
        # 平台信息
        platform_info = f"{platform.system()} {platform.release()}"
        tech_layout.addWidget(QLabel(f"{translator.tr('platform')}: {platform_info}"))
        
        layout.addWidget(tech_frame)
        
        # 链接区域
        links_widget = QWidget()
        links_layout = QHBoxLayout(links_widget)
        
        # GitHub链接
        github_btn = QPushButton(translator.tr('github_repo'))
        github_btn.clicked.connect(lambda: webbrowser.open("https://github.com/JerryShiWen/GUInstaller"))
        links_layout.addWidget(github_btn)
        
        # 文档链接
        docs_btn = QPushButton(translator.tr('documentation'))
        docs_btn.clicked.connect(lambda: webbrowser.open("https://pyinstaller.org"))
        links_layout.addWidget(docs_btn)
        
        # 报告问题
        issue_btn = QPushButton(translator.tr('report_issue'))
        issue_btn.clicked.connect(lambda: webbrowser.open("https://github.com/JerryShiWen/GUInstaller/issues"))
        links_layout.addWidget(issue_btn)
        
        layout.addWidget(links_widget)
        
        # 按钮
        button_box = QDialogButtonBox(QDialogButtonBox.Ok)
        button_box.accepted.connect(self.accept)
        layout.addWidget(button_box)
        
        self.setLayout(layout)

# 命令终端窗口
class CommandTerminal(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()
        
    def setup_ui(self):
        self.setWindowTitle(translator.tr('command_terminal'))
        self.setGeometry(100, 100, 800, 600)
        
        layout = QVBoxLayout()
        
        # 命令输入区域
        input_layout = QHBoxLayout()
        input_layout.addWidget(QLabel(translator.tr('command')))
        
        self.command_input = QLineEdit()
        self.command_input.returnPressed.connect(self.execute_command)
        input_layout.addWidget(self.command_input)
        
        self.execute_btn = QPushButton(translator.tr('execute'))
        self.execute_btn.clicked.connect(self.execute_command)
        input_layout.addWidget(self.execute_btn)
        
        layout.addLayout(input_layout)
        
        # 输出区域
        self.output_text = QTextEdit()
        self.output_text.setReadOnly(True)
        layout.addWidget(self.output_text)
        
        # 按钮区域
        button_layout = QHBoxLayout()
        
        clear_btn = QPushButton(translator.tr('clear_output'))
        clear_btn.clicked.connect(self.output_text.clear)
        button_layout.addWidget(clear_btn)
        
        pip_install_btn = QPushButton(translator.tr('install_package'))
        pip_install_btn.clicked.connect(self.install_package)
        button_layout.addWidget(pip_install_btn)
        
        pyinstaller_btn = QPushButton(translator.tr('pyinstaller_commands'))
        pyinstaller_btn.clicked.connect(self.show_pyinstaller_help)
        button_layout.addWidget(pyinstaller_btn)
        
        button_layout.addStretch()
        
        close_btn = QPushButton(translator.tr('close'))
        close_btn.clicked.connect(self.close)
        button_layout.addWidget(close_btn)
        
        layout.addLayout(button_layout)
        
        self.setLayout(layout)
        
    def execute_command(self):
        command = self.command_input.text().strip()
        if not command:
            return
            
        self.output_text.append(f"> {command}")
        self.command_input.clear()
        
        # 在单独的线程中执行命令
        thread = threading.Thread(target=self.run_command, args=(command,))
        thread.daemon = True
        thread.start()
        
    def run_command(self, command):
        try:
            # 执行命令
            process = subprocess.Popen(
                command, 
                shell=True, 
                stdout=subprocess.PIPE, 
                stderr=subprocess.STDOUT,
                text=True,
                bufsize=1,
                universal_newlines=True
            )
            
            # 实时读取输出
            for line in iter(process.stdout.readline, ''):
                self.append_output(line.rstrip())
                
            process.stdout.close()
            return_code = process.wait()
            
            self.append_output(f"Command completed with return code: {return_code}")
            
        except Exception as e:
            self.append_output(f"Error executing command: {str(e)}")
            
    def append_output(self, text):
        def update_ui():
            self.output_text.append(text)
            # 自动滚动到底部
            scrollbar = self.output_text.verticalScrollBar()
            scrollbar.setValue(scrollbar.maximum())
            
        QTimer.singleShot(0, update_ui)
        
    def install_package(self):
        package, ok = QInputDialog.getText(self, translator.tr('install_package_prompt'), 
                                         translator.tr('enter_package_name'))
        if ok and package:
            self.command_input.setText(f"pip install {package}")
            self.execute_command()
            
    def show_pyinstaller_help(self):
        if translator.current_language == 'zh_CN':
            help_text = """
PyInstaller 常用命令:
- pyinstaller script.py                    # 基本打包
- pyinstaller --onefile script.py          # 打包为单个文件
- pyinstaller --windowed script.py         # 无控制台窗口
- pyinstaller --icon=icon.ico script.py    # 设置图标
- pyinstaller --name=MyApp script.py       # 设置应用名称
- pyinstaller --add-data "src;dest" script.py  # 添加数据文件
- pyinstaller --hidden-import=module script.py # 添加隐藏导入

完整文档: https://pyinstaller.org
            """
        else:
            help_text = """
PyInstaller Common Commands:
- pyinstaller script.py                    # Basic packaging
- pyinstaller --onefile script.py          # Package as single file
- pyinstaller --windowed script.py         # No console window
- pyinstaller --icon=icon.ico script.py    # Set icon
- pyinstaller --name=MyApp script.py       # Set application name
- pyinstaller --add-data "src;dest" script.py  # Add data files
- pyinstaller --hidden-import=module script.py # Add hidden imports

Full documentation: https://pyinstaller.org
            """
        self.output_text.append(help_text)

# 打包完成提醒对话框
class BuildCompleteDialog(QDialog):
    def __init__(self, build_info, parent=None):
        super().__init__(parent)
        self.build_info = build_info
        self.setup_ui()
        
    def setup_ui(self):
        self.setWindowTitle(translator.tr('build_complete'))
        self.setModal(True)
        self.setFixedSize(500, 400)
        
        layout = QVBoxLayout()
        
        # 标题
        title_label = QLabel(translator.tr('build_complete_title'))
        title_label.setStyleSheet("font-size: 24px; font-weight: bold; margin: 10px;")
        title_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(title_label)
        
        # 构建信息
        info_frame = QFrame()
        info_frame.setFrameStyle(QFrame.Box)
        info_layout = QVBoxLayout(info_frame)
        
        info_layout.addWidget(QLabel(translator.tr('build_info')))
        
        # 项目名称
        if 'project_name' in self.build_info:
            info_layout.addWidget(QLabel(f"{translator.tr('project')} {self.build_info['project_name']}"))
            
        # 输出目录
        if 'output_dir' in self.build_info:
            info_layout.addWidget(QLabel(f"{translator.tr('output_dir')} {self.build_info['output_dir']}"))
            
        # 构建时间
        if 'build_time' in self.build_info:
            info_layout.addWidget(QLabel(f"{translator.tr('build_time')} {self.build_info['build_time']}"))
            
        # 文件大小
        if 'file_size' in self.build_info:
            info_layout.addWidget(QLabel(f"{translator.tr('file_size')} {self.build_info['file_size']}"))
            
        layout.addWidget(info_frame)
        
        # 输出文件列表
        if 'output_files' in self.build_info and self.build_info['output_files']:
            files_frame = QFrame()
            files_frame.setFrameStyle(QFrame.Box)
            files_layout = QVBoxLayout(files_frame)
            
            files_layout.addWidget(QLabel(translator.tr('generated_files')))
            
            files_list = QListWidget()
            for file_path in self.build_info['output_files']:
                files_list.addItem(file_path)
            files_layout.addWidget(files_list)
            
            layout.addWidget(files_frame)
        
        # 按钮区域
        button_layout = QHBoxLayout()
        
        open_dir_btn = QPushButton(translator.tr('open_directory'))
        open_dir_btn.clicked.connect(self.open_output_directory)
        button_layout.addWidget(open_dir_btn)
        
        button_layout.addStretch()
        
        ok_btn = QPushButton(translator.tr('finish'))
        ok_btn.clicked.connect(self.accept)
        button_layout.addWidget(ok_btn)
        
        layout.addLayout(button_layout)
        
        self.setLayout(layout)
        
    def open_output_directory(self):
        if 'output_dir' in self.build_info and os.path.exists(self.build_info['output_dir']):
            if platform.system() == "Windows":
                os.startfile(self.build_info['output_dir'])
            elif platform.system() == "Darwin":  # macOS
                subprocess.Popen(["open", self.build_info['output_dir']])
            else:  # Linux
                subprocess.Popen(["xdg-open", self.build_info['output_dir']])

# Python环境管理器
class PythonManagerDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.python_environments = []
        self.setup_ui()
        self.load_environments()
        
    def setup_ui(self):
        self.setWindowTitle(translator.tr('python_manager'))
        self.setGeometry(100, 100, 800, 600)
        
        layout = QVBoxLayout()
        
        # 标题和操作按钮
        header_layout = QHBoxLayout()
        
        header_layout.addWidget(QLabel(translator.tr('python_manager')))
        
        auto_detect_btn = QPushButton(translator.tr('auto_detect_python'))
        auto_detect_btn.clicked.connect(self.auto_detect_python)
        header_layout.addWidget(auto_detect_btn)
        
        header_layout.addStretch()
        
        layout.addLayout(header_layout)
        
        # Python环境列表
        list_layout = QHBoxLayout()
        
        left_widget = QWidget()
        left_layout = QVBoxLayout(left_widget)
        
        left_layout.addWidget(QLabel(translator.tr('available_environments')))
        
        self.env_list = QListWidget()
        self.env_list.currentRowChanged.connect(self.on_env_selected)
        left_layout.addWidget(self.env_list)
        
        # 环境操作按钮
        env_buttons_layout = QHBoxLayout()
        
        add_env_btn = QPushButton(translator.tr('add_environment'))
        add_env_btn.clicked.connect(self.add_environment)
        env_buttons_layout.addWidget(add_env_btn)
        
        remove_env_btn = QPushButton(translator.tr('remove_environment'))
        remove_env_btn.clicked.connect(self.remove_environment)
        env_buttons_layout.addWidget(remove_env_btn)
        
        refresh_btn = QPushButton(translator.tr('refresh'))
        refresh_btn.clicked.connect(self.refresh_environments)
        env_buttons_layout.addWidget(refresh_btn)
        
        left_layout.addLayout(env_buttons_layout)
        
        list_layout.addWidget(left_widget)
        
        # 环境详情
        right_widget = QWidget()
        right_layout = QVBoxLayout(right_widget)
        
        right_layout.addWidget(QLabel(translator.tr('environment_details')))
        
        self.env_details = QTextEdit()
        self.env_details.setReadOnly(True)
        right_layout.addWidget(self.env_details)
        
        # 环境操作按钮
        detail_buttons_layout = QHBoxLayout()
        
        check_version_btn = QPushButton(translator.tr('check_python_version'))
        check_version_btn.clicked.connect(self.check_python_version)
        detail_buttons_layout.addWidget(check_version_btn)
        
        check_pyinstaller_btn = QPushButton(translator.tr('check_pyinstaller'))
        check_pyinstaller_btn.clicked.connect(self.check_pyinstaller)
        detail_buttons_layout.addWidget(check_pyinstaller_btn)
        
        install_pyinstaller_btn = QPushButton(translator.tr('install_pyinstaller'))
        install_pyinstaller_btn.clicked.connect(self.install_pyinstaller)
        detail_buttons_layout.addWidget(install_pyinstaller_btn)
        
        right_layout.addLayout(detail_buttons_layout)
        
        # 安装库区域
        install_layout = QHBoxLayout()
        
        install_layout.addWidget(QLabel(translator.tr('install_package') + ":"))
        
        self.package_input = QLineEdit()
        self.package_input.setPlaceholderText("numpy" if translator.current_language == 'en_US' else "输入库名，如: numpy")
        install_layout.addWidget(self.package_input)
        
        install_package_btn = QPushButton(translator.tr('install'))
        install_package_btn.clicked.connect(self.install_package)
        install_layout.addWidget(install_package_btn)
        
        right_layout.addLayout(install_layout)
        
        list_layout.addWidget(right_widget)
        
        layout.addLayout(list_layout)
        
        # 按钮区域
        button_layout = QHBoxLayout()
        
        button_layout.addStretch()
        
        close_btn = QPushButton(translator.tr('close'))
        close_btn.clicked.connect(self.close)
        button_layout.addWidget(close_btn)
        
        layout.addLayout(button_layout)
        
        self.setLayout(layout)
        
    def load_environments(self):
        # 添加系统Python
        system_python = {
            'name': 'System Python' if translator.current_language == 'en_US' else '系统Python',
            'path': sys.executable,
            'version': sys.version.split()[0],
            'type': 'system'
        }
        self.python_environments.append(system_python)
        
        # 添加程序目录下的Python
        app_python_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'Python')
        if os.path.exists(app_python_dir):
            for item in os.listdir(app_python_dir):
                python_path = os.path.join(app_python_dir, item, 'python.exe' if platform.system() == 'Windows' else 'python')
                if os.path.exists(python_path):
                    env_name = f'Built-in Python - {item}' if translator.current_language == 'en_US' else f'内置Python - {item}'
                    env = {
                        'name': env_name,
                        'path': python_path,
                        'version': 'Unknown' if translator.current_language == 'en_US' else '未知',
                        'type': 'builtin'
                    }
                    self.python_environments.append(env)
        
        # 自动检测常用Python目录
        self.auto_detect_python()
        
        self.update_env_list()
        
    def auto_detect_python(self):
        """自动检测常用Python安装目录"""
        detected_pythons = []
        
        if platform.system() == "Windows":
            # Windows系统常见Python目录
            common_paths = [
                # 官方安装包默认路径
                "C:\\Program Files\\Python*",
                "C:\\Program Files (x86)\\Python*",
                # 用户级安装
                os.path.expanduser("~\\AppData\\Local\\Programs\\Python\\Python*"),
                # 其他常见位置
                "C:\\Python*",
                "D:\\Python*",
                # Microsoft Store安装
                os.path.expanduser("~\\AppData\\Local\\Microsoft\\WindowsApps\\python*.exe"),
                # 虚拟环境常见位置
                os.path.expanduser("~\\*.venv\\Scripts\\python.exe"),
                os.path.expanduser("~\\venv\\Scripts\\python.exe"),
                os.path.expanduser("~\\env\\Scripts\\python.exe"),
                # Conda环境
                os.path.expanduser("~\\miniconda3\\python.exe"),
                os.path.expanduser("~\\anaconda3\\python.exe"),
                "C:\\ProgramData\\miniconda3\\python.exe",
                "C:\\ProgramData\\anaconda3\\python.exe",
            ]
            
        elif platform.system() == "Darwin":  # macOS
            common_paths = [
                # 系统预装
                "/usr/bin/python3",
                # 官方安装包
                "/Library/Frameworks/Python.framework/Versions/*/bin/python3",
                # Homebrew安装
                "/usr/local/bin/python3",
                "/opt/homebrew/bin/python3",  # Apple Silicon
                "/usr/local/opt/python@3.*/bin/python3",
                # 虚拟环境
                os.path.expanduser("~/*.venv/bin/python3"),
                os.path.expanduser("~/venv/bin/python3"),
                os.path.expanduser("~/env/bin/python3"),
                # Conda
                os.path.expanduser("~/miniconda3/bin/python"),
                os.path.expanduser("~/anaconda3/bin/python"),
                "/opt/miniconda3/bin/python",
                "/opt/anaconda3/bin/python",
            ]
            
        else:  # Linux
            common_paths = [
                # 系统预装
                "/usr/bin/python3",
                "/usr/bin/python",
                "/usr/local/bin/python3",
                "/usr/local/bin/python",
                # 手动编译安装
                "/usr/local/python3/bin/python3",
                "/opt/python*/bin/python3",
                # 虚拟环境
                os.path.expanduser("~/*.venv/bin/python3"),
                os.path.expanduser("~/venv/bin/python3"),
                os.path.expanduser("~/env/bin/python3"),
                # Conda
                os.path.expanduser("~/miniconda3/bin/python"),
                os.path.expanduser("~/anaconda3/bin/python"),
                "/opt/miniconda3/bin/python",
                "/opt/anaconda3/bin/python",
                # Snap安装
                "/snap/bin/python3",
            ]
        
        # 扫描所有路径
        for path_pattern in common_paths:
            try:
                # 使用glob匹配路径模式
                matched_paths = glob.glob(path_pattern)
                for python_path in matched_paths:
                    # 检查是否是有效的Python解释器
                    if self.is_valid_python(python_path):
                        version = self.get_python_version(python_path)
                        if version:
                            # 确定环境类型
                            env_type = "virtual" if any(x in python_path.lower() for x in ['venv', 'env', 'virtual']) else "detected"
                            env_type = "conda" if any(x in python_path.lower() for x in ['conda', 'anaconda', 'miniconda']) else env_type
                            
                            env_name = f'Detected Python - {os.path.basename(os.path.dirname(python_path))}' if translator.current_language == 'en_US' else f'检测到的Python - {os.path.basename(os.path.dirname(python_path))}'
                            
                            env = {
                                'name': env_name,
                                'path': python_path,
                                'version': version,
                                'type': env_type
                            }
                            
                            # 检查是否已存在相同路径的环境
                            if not any(e['path'] == python_path for e in self.python_environments + detected_pythons):
                                detected_pythons.append(env)
            except Exception as e:
                print(f"Error scanning path {path_pattern}: {e}")
        
        # 添加到环境列表
        for env in detected_pythons:
            self.python_environments.append(env)
            
        self.update_env_list()
        
        # 显示检测结果
        if detected_pythons:
            if translator.current_language == 'en_US':
                QMessageBox.information(self, "Auto Detection Complete", f"Detected {len(detected_pythons)} Python environments")
            else:
                QMessageBox.information(self, "自动检测完成", f"检测到 {len(detected_pythons)} 个Python环境")
        else:
            if translator.current_language == 'en_US':
                QMessageBox.information(self, "Auto Detection Complete", "No additional Python environments detected")
            else:
                QMessageBox.information(self, "自动检测完成", "未检测到额外的Python环境")
            
    def is_valid_python(self, python_path):
        """检查是否是有效的Python解释器"""
        try:
            if not os.path.exists(python_path):
                return False
                
            # 检查文件是否可执行
            if platform.system() != "Windows" and not os.access(python_path, os.X_OK):
                return False
                
            # 尝试运行 --version 命令
            result = subprocess.run([python_path, '--version'], 
                                  capture_output=True, text=True, timeout=5)
            return result.returncode == 0 and 'Python' in result.stdout
            
        except:
            return False
            
    def get_python_version(self, python_path):
        """获取Python版本"""
        try:
            result = subprocess.run([python_path, '--version'], 
                                  capture_output=True, text=True, timeout=5)
            if result.returncode == 0:
                return result.stdout.strip()
        except:
            pass
        return "Unknown" if translator.current_language == 'en_US' else "未知版本"
        
    def update_env_list(self):
        self.env_list.clear()
        for env in self.python_environments:
            # 根据类型设置图标
            icon = ""
            if env['type'] == 'system':
                icon = "🖥️ "
            elif env['type'] == 'builtin':
                icon = "📦 "
            elif env['type'] == 'conda':
                icon = "🐍 "
            elif env['type'] == 'virtual':
                icon = "🔒 "
            else:
                icon = "🔍 "
                
            item_text = f"{icon} {env['name']} ({env['version']})"
            item = QListWidgetItem(item_text)
            
            # 根据类型设置工具提示
            if translator.current_language == 'en_US':
                type_names = {
                    'system': 'System Python',
                    'builtin': 'Built-in Python',
                    'conda': 'Conda Environment',
                    'virtual': 'Virtual Environment',
                    'detected': 'Detected Python'
                }
            else:
                type_names = {
                    'system': '系统Python',
                    'builtin': '内置Python',
                    'conda': 'Conda环境',
                    'virtual': '虚拟环境',
                    'detected': '检测到的Python'
                }
                
            item.setToolTip(f"Path: {env['path']}\nType: {type_names.get(env['type'], 'Unknown')}")
            
            self.env_list.addItem(item)
            
    def on_env_selected(self, row):
        if row >= 0 and row < len(self.python_environments):
            env = self.python_environments[row]
            if translator.current_language == 'en_US':
                details = f"Name: {env['name']}\n"
                details += f"Path: {env['path']}\n"
                details += f"Version: {env['version']}\n"
                
                # 类型信息
                type_names = {
                    'system': 'System Python',
                    'builtin': 'Built-in Python',
                    'conda': 'Conda Environment',
                    'virtual': 'Virtual Environment',
                    'detected': 'Detected Python'
                }
                details += f"Type: {type_names.get(env['type'], 'Unknown')}\n\n"
                
                # 检查PyInstaller
                details += "Environment Check:\n"
            else:
                details = f"名称: {env['name']}\n"
                details += f"路径: {env['path']}\n"
                details += f"版本: {env['version']}\n"
                
                # 类型信息
                type_names = {
                    'system': '系统Python',
                    'builtin': '内置Python',
                    'conda': 'Conda环境',
                    'virtual': '虚拟环境',
                    'detected': '检测到的Python'
                }
                details += f"类型: {type_names.get(env['type'], '未知')}\n\n"
                
                # 检查PyInstaller
                details += "环境检查:\n"
                
            try:
                result = subprocess.run([env['path'], '-m', 'pyinstaller', '--version'], 
                                      capture_output=True, text=True, timeout=10)
                if result.returncode == 0:
                    if translator.current_language == 'en_US':
                        details += f"✓ PyInstaller: {result.stdout.strip()}\n"
                    else:
                        details += f"✓ PyInstaller: {result.stdout.strip()}\n"
                else:
                    if translator.current_language == 'en_US':
                        details += "✗ PyInstaller: Not installed\n"
                    else:
                        details += "✗ PyInstaller: 未安装\n"
            except:
                if translator.current_language == 'en_US':
                    details += "✗ PyInstaller: Check failed\n"
                else:
                    details += "✗ PyInstaller: 检查失败\n"
                    
            # 检查pip
            try:
                result = subprocess.run([env['path'], '-m', 'pip', '--version'], 
                                      capture_output=True, text=True, timeout=10)
                if result.returncode == 0:
                    if translator.current_language == 'en_US':
                        details += f"✓ pip: Available\n"
                    else:
                        details += f"✓ pip: 可用\n"
                else:
                    if translator.current_language == 'en_US':
                        details += "✗ pip: Not available\n"
                    else:
                        details += "✗ pip: 不可用\n"
            except:
                if translator.current_language == 'en_US':
                    details += "✗ pip: Check failed\n"
                else:
                    details += "✗ pip: 检查失败\n"
                    
            self.env_details.setText(details)
            
    def add_environment(self):
        file_path, _ = QFileDialog.getOpenFileName(self, 
                                                 "Select Python Interpreter" if translator.current_language == 'en_US' else "选择Python解释器", 
                                                 "", 
                                                 "Python Executable (python*);;All Files (*)")
        if file_path:
            # 检查Python是否有效
            if self.is_valid_python(file_path):
                version = self.get_python_version(file_path)
                env_name = f'Custom Python - {os.path.basename(file_path)}' if translator.current_language == 'en_US' else f'自定义Python - {os.path.basename(file_path)}'
                env = {
                    'name': env_name,
                    'path': file_path,
                    'version': version,
                    'type': 'custom'
                }
                self.python_environments.append(env)
                self.update_env_list()
            else:
                if translator.current_language == 'en_US':
                    QMessageBox.warning(self, "Error", "The selected file is not a valid Python interpreter")
                else:
                    QMessageBox.warning(self, "错误", "选择的文件不是有效的Python解释器")
                
    def remove_environment(self):
        current_row = self.env_list.currentRow()
        if current_row > 0:  # 不能删除系统Python
            env = self.python_environments[current_row]
            if translator.current_language == 'en_US':
                reply = QMessageBox.question(self, "Confirm Removal", 
                                           f"Are you sure you want to remove this Python environment?\n{env['name']}\n{env['path']}",
                                           QMessageBox.Yes | QMessageBox.No)
            else:
                reply = QMessageBox.question(self, "确认删除", 
                                           f"确定要删除Python环境吗?\n{env['name']}\n{env['path']}",
                                           QMessageBox.Yes | QMessageBox.No)
            if reply == QMessageBox.Yes:
                self.python_environments.pop(current_row)
                self.update_env_list()
                self.env_details.clear()
                
    def refresh_environments(self):
        """刷新环境列表"""
        # 保留系统Python和自定义添加的环境
        preserved_envs = [env for env in self.python_environments 
                         if env['type'] in ['system', 'builtin', 'custom']]
        
        self.python_environments = preserved_envs
        self.auto_detect_python()
        if translator.current_language == 'en_US':
            QMessageBox.information(self, "Refresh Complete", "Environment list refreshed")
        else:
            QMessageBox.information(self, "刷新完成", "环境列表已刷新")
            
    def check_python_version(self):
        current_row = self.env_list.currentRow()
        if current_row >= 0:
            env = self.python_environments[current_row]
            try:
                result = subprocess.run([env['path'], '--version'], 
                                      capture_output=True, text=True, timeout=10)
                if result.returncode == 0:
                    if translator.current_language == 'en_US':
                        QMessageBox.information(self, "Python Version", result.stdout.strip())
                    else:
                        QMessageBox.information(self, "Python版本", result.stdout.strip())
                else:
                    if translator.current_language == 'en_US':
                        QMessageBox.warning(self, "Error", "Unable to get Python version")
                    else:
                        QMessageBox.warning(self, "错误", "无法获取Python版本")
            except Exception as e:
                if translator.current_language == 'en_US':
                    QMessageBox.warning(self, "Error", f"Check failed: {str(e)}")
                else:
                    QMessageBox.warning(self, "错误", f"检查失败: {str(e)}")
                
    def check_pyinstaller(self):
        current_row = self.env_list.currentRow()
        if current_row >= 0:
            env = self.python_environments[current_row]
            try:
                result = subprocess.run([env['path'], '-m', 'pyinstaller', '--version'], 
                                      capture_output=True, text=True, timeout=10)
                if result.returncode == 0:
                    if translator.current_language == 'en_US':
                        QMessageBox.information(self, "Check Result", f"PyInstaller version: {result.stdout.strip()}")
                    else:
                        QMessageBox.information(self, "检查结果", f"PyInstaller版本: {result.stdout.strip()}")
                else:
                    if translator.current_language == 'en_US':
                        QMessageBox.warning(self, "Check Result", "PyInstaller not installed")
                    else:
                        QMessageBox.warning(self, "检查结果", "PyInstaller未安装")
            except Exception as e:
                if translator.current_language == 'en_US':
                    QMessageBox.warning(self, "Check Result", f"Check failed: {str(e)}")
                else:
                    QMessageBox.warning(self, "检查结果", f"检查失败: {str(e)}")
                
    def install_pyinstaller(self):
        current_row = self.env_list.currentRow()
        if current_row >= 0:
            env = self.python_environments[current_row]
            try:
                # 显示进度对话框
                if translator.current_language == 'en_US':
                    progress = QProgressDialog("Installing PyInstaller...", "Cancel", 0, 0, self)
                    progress.setWindowTitle("Installing")
                else:
                    progress = QProgressDialog("正在安装PyInstaller...", "取消", 0, 0, self)
                    progress.setWindowTitle("安装中")
                progress.setModal(True)
                progress.show()
                
                QApplication.processEvents()
                
                result = subprocess.run([env['path'], '-m', 'pip', 'install', 'pyinstaller'], 
                                      capture_output=True, text=True, timeout=120)
                
                progress.close()
                
                if result.returncode == 0:
                    if translator.current_language == 'en_US':
                        QMessageBox.information(self, "Installation Result", "PyInstaller installed successfully")
                    else:
                        QMessageBox.information(self, "安装结果", "PyInstaller安装成功")
                else:
                    error_msg = result.stderr if result.stderr else "Unknown error"
                    if translator.current_language == 'en_US':
                        QMessageBox.warning(self, "Installation Result", f"PyInstaller installation failed:\n{error_msg}")
                    else:
                        QMessageBox.warning(self, "安装结果", f"PyInstaller安装失败:\n{error_msg}")
            except Exception as e:
                if translator.current_language == 'en_US':
                    QMessageBox.warning(self, "Installation Result", f"Installation failed: {str(e)}")
                else:
                    QMessageBox.warning(self, "安装结果", f"安装失败: {str(e)}")
                
    def install_package(self):
        current_row = self.env_list.currentRow()
        if current_row >= 0:
            package = self.package_input.text().strip()
            if not package:
                if translator.current_language == 'en_US':
                    QMessageBox.warning(self, "Error", "Please enter a package name")
                else:
                    QMessageBox.warning(self, "错误", "请输入要安装的库名")
                return
                
            env = self.python_environments[current_row]
            try:
                # 显示进度对话框
                if translator.current_language == 'en_US':
                    progress = QProgressDialog(f"Installing {package}...", "Cancel", 0, 0, self)
                    progress.setWindowTitle("Installing")
                else:
                    progress = QProgressDialog(f"正在安装 {package}...", "取消", 0, 0, self)
                    progress.setWindowTitle("安装中")
                progress.setModal(True)
                progress.show()
                
                QApplication.processEvents()
                
                result = subprocess.run([env['path'], '-m', 'pip', 'install', package], 
                                      capture_output=True, text=True, timeout=120)
                
                progress.close()
                
                if result.returncode == 0:
                    if translator.current_language == 'en_US':
                        QMessageBox.information(self, "Installation Result", f"{package} installed successfully")
                    else:
                        QMessageBox.information(self, "安装结果", f"{package} 安装成功")
                    self.package_input.clear()
                else:
                    error_msg = result.stderr if result.stderr else "Unknown error"
                    if translator.current_language == 'en_US':
                        QMessageBox.warning(self, "Installation Result", f"{package} installation failed:\n{error_msg}")
                    else:
                        QMessageBox.warning(self, "安装结果", f"{package} 安装失败:\n{error_msg}")
            except Exception as e:
                if translator.current_language == 'en_US':
                    QMessageBox.warning(self, "Installation Result", f"Installation failed: {str(e)}")
                else:
                    QMessageBox.warning(self, "安装结果", f"安装失败: {str(e)}")

# 项目部件类
class ProjectWidget(QWidget):
    def __init__(self, project_name="新项目", parent=None):
        super().__init__(parent)
        self.project_name = project_name
        self.python_environments = parent.python_environments if hasattr(parent, 'python_environments') else []
        self.setup_ui()
        
    def setup_ui(self):
        layout = QVBoxLayout()
        
        # 项目标题
        title_label = QLabel(f"{translator.tr('project')}: {self.project_name}")
        title_label.setStyleSheet("font-size: 16px; font-weight: bold; margin: 10px;")
        layout.addWidget(title_label)
        
        # 配置区域
        config_frame = QFrame()
        config_frame.setFrameStyle(QFrame.Box)
        config_layout = QGridLayout(config_frame)
        
        # 项目名称
        config_layout.addWidget(QLabel(translator.tr('project_name')), 0, 0)
        self.project_name_edit = QLineEdit(self.project_name)
        config_layout.addWidget(self.project_name_edit, 0, 1, 1, 2)
        
        # 项目目录
        config_layout.addWidget(QLabel(translator.tr('project_dir')), 1, 0)
        self.project_dir_edit = QLineEdit()
        config_layout.addWidget(self.project_dir_edit, 1, 1)
        self.browse_dir_btn = QPushButton(translator.tr('browse'))
        self.browse_dir_btn.clicked.connect(self.browse_directory)
        config_layout.addWidget(self.browse_dir_btn, 1, 2)
        
        # 主文件
        config_layout.addWidget(QLabel(translator.tr('main_file')), 2, 0)
        self.main_file_edit = QLineEdit()
        config_layout.addWidget(self.main_file_edit, 2, 1)
        self.browse_file_btn = QPushButton(translator.tr('browse'))
        self.browse_file_btn.clicked.connect(self.browse_main_file)
        config_layout.addWidget(self.browse_file_btn, 2, 2)
        
        # 图标文件
        config_layout.addWidget(QLabel(translator.tr('icon_file')), 3, 0)
        self.icon_file_edit = QLineEdit()
        config_layout.addWidget(self.icon_file_edit, 3, 1)
        self.browse_icon_btn = QPushButton(translator.tr('browse'))
        self.browse_icon_btn.clicked.connect(self.browse_icon_file)
        config_layout.addWidget(self.browse_icon_btn, 3, 2)
        
        # Python环境选择
        config_layout.addWidget(QLabel(translator.tr('python_env')), 4, 0)
        self.python_env_combo = QComboBox()
        self.update_python_env_combo()
        config_layout.addWidget(self.python_env_combo, 4, 1, 1, 2)
        
        # 打包选项
        config_layout.addWidget(QLabel(translator.tr('target_platform')), 5, 0)
        self.platform_combo = QComboBox()
        self.platform_combo.addItems(["Windows", "macOS", "Linux"])
        config_layout.addWidget(self.platform_combo, 5, 1)
        
        self.onefile_check = QCheckBox(translator.tr('onefile_package'))
        self.onefile_check.setChecked(True)
        config_layout.addWidget(self.onefile_check, 6, 0, 1, 2)
        
        self.windowed_check = QCheckBox(translator.tr('no_console'))
        self.windowed_check.setChecked(True)
        config_layout.addWidget(self.windowed_check, 6, 2)
        
        self.clean_build_check = QCheckBox(translator.tr('clean_build'))
        self.clean_build_check.setChecked(True)
        config_layout.addWidget(self.clean_build_check, 7, 0, 1, 2)
        
        layout.addWidget(config_frame)
        
        # 打包后自动化操作
        auto_frame = QGroupBox(translator.tr('auto_operations'))
        auto_layout = QGridLayout(auto_frame)
        
        self.show_completion_dialog_check = QCheckBox(translator.tr('show_completion_dialog'))
        self.show_completion_dialog_check.setChecked(True)
        auto_layout.addWidget(self.show_completion_dialog_check, 0, 0)
        
        self.delete_source_check = QCheckBox(translator.tr('delete_source'))
        auto_layout.addWidget(self.delete_source_check, 0, 1)
        
        self.execute_command_check = QCheckBox(translator.tr('execute_command'))
        auto_layout.addWidget(self.execute_command_check, 1, 0)
        
        self.command_edit = QLineEdit()
        self.command_edit.setPlaceholderText(translator.tr('command_placeholder'))
        auto_layout.addWidget(self.command_edit, 1, 1, 1, 2)
        
        self.shutdown_check = QCheckBox(translator.tr('shutdown_after'))
        auto_layout.addWidget(self.shutdown_check, 2, 0)
        
        self.shutdown_delay_spin = QComboBox()
        self.shutdown_delay_spin.addItems(translator.tr('shutdown_options'))
        auto_layout.addWidget(self.shutdown_delay_spin, 2, 1)
        
        layout.addWidget(auto_frame)
        
        # 打包按钮
        self.build_btn = QPushButton(translator.tr('start_build'))
        self.build_btn.clicked.connect(self.build_project)
        self.build_btn.setStyleSheet("font-size: 14px; padding: 8px;")
        layout.addWidget(self.build_btn)
        
        # 进度条
        self.progress_bar = QProgressBar()
        layout.addWidget(self.progress_bar)
        
        # 输出区域
        output_label = QLabel(translator.tr('build_output'))
        output_label.setStyleSheet("font-weight: bold; margin-top: 10px;")
        layout.addWidget(output_label)
        
        self.output_text = QTextEdit()
        self.output_text.setReadOnly(True)
        layout.addWidget(self.output_text)
        
        self.setLayout(layout)
        
    def update_python_env_combo(self):
        self.python_env_combo.clear()
        
        # 添加默认Python环境选项
        self.python_env_combo.addItem("🔧 " + translator.tr('default_python_env'), "default")
        
        # 添加其他Python环境
        for env in self.python_environments:
            # 根据类型设置显示文本
            type_icon = ""
            if env['type'] == 'system':
                type_icon = "🖥️ "
            elif env['type'] == 'builtin':
                type_icon = "📦 "
            elif env['type'] == 'conda':
                type_icon = "🐍 "
            elif env['type'] == 'virtual':
                type_icon = "🔒 "
            else:
                type_icon = "🔍 "
                
            display_text = f"{type_icon} {env['name']} ({env['version']})"
            self.python_env_combo.addItem(display_text, env['path'])
            
    def browse_directory(self):
        directory = QFileDialog.getExistingDirectory(self, 
                                                   "Select Project Directory" if translator.current_language == 'en_US' else "选择项目目录")
        if directory:
            self.project_dir_edit.setText(directory)
            
    def browse_main_file(self):
        file_path, _ = QFileDialog.getOpenFileName(self, 
                                                 "Select Python Main File" if translator.current_language == 'en_US' else "选择Python主文件", 
                                                 "", "Python Files (*.py)")
        if file_path:
            self.main_file_edit.setText(file_path)
            
    def browse_icon_file(self):
        file_path, _ = QFileDialog.getOpenFileName(self, 
                                                 "Select Icon File" if translator.current_language == 'en_US' else "选择图标文件", 
                                                 "", 
                                                 "Icon Files (*.ico *.icns);;All Files (*)")
        if file_path:
            self.icon_file_edit.setText(file_path)
            
    def build_project(self):
        if not self.validate_inputs():
            return
            
        self.build_btn.setEnabled(False)
        self.progress_bar.setValue(0)
        self.output_text.clear()
        
        # 在单独的线程中执行打包
        build_thread = threading.Thread(target=self.execute_build)
        build_thread.daemon = True
        build_thread.start()
        
    def validate_inputs(self):
        if not self.project_name_edit.text().strip():
            QMessageBox.warning(self, translator.tr('warning'), 
                              "Please enter project name" if translator.current_language == 'en_US' else "请输入项目名称")
            return False
        if not self.project_dir_edit.text().strip():
            QMessageBox.warning(self, translator.tr('warning'), 
                              "Please select project directory" if translator.current_language == 'en_US' else "请选择项目目录")
            return False
        if not self.main_file_edit.text().strip():
            QMessageBox.warning(self, translator.tr('warning'), 
                              "Please select main file" if translator.current_language == 'en_US' else "请选择主文件")
            return False
            
        # 检查主文件是否存在
        if not os.path.exists(self.main_file_edit.text()):
            QMessageBox.warning(self, translator.tr('warning'), 
                              "Main file does not exist" if translator.current_language == 'en_US' else "主文件不存在")
            return False
            
        # 检查图标文件是否存在（如果提供了）
        if self.icon_file_edit.text().strip() and not os.path.exists(self.icon_file_edit.text()):
            QMessageBox.warning(self, translator.tr('warning'), 
                              "Icon file does not exist" if translator.current_language == 'en_US' else "图标文件不存在")
            return False
            
        return True
        
    def execute_build(self):
        build_info = {
            'project_name': self.project_name_edit.text(),
            'build_time': time.strftime("%Y-%m-%d %H:%M:%S"),
            'output_files': []
        }
        
        try:
            # 获取选择的Python环境
            python_path = self.python_env_combo.currentData()
            
            # 构建pyinstaller命令
            if python_path == "default":
                # 使用默认Python环境（直接调用pyinstaller命令）
                cmd = ['pyinstaller']
                python_info = "Default Python Environment (pyinstaller command)"
            else:
                # 使用特定Python环境
                if not python_path:
                    python_path = sys.executable
                cmd = [python_path, '-m', 'pyinstaller']
                python_info = python_path
                
            if self.onefile_check.isChecked():
                cmd.append("--onefile")
                
            if self.windowed_check.isChecked():
                cmd.append("--windowed")
                
            if self.clean_build_check.isChecked():
                cmd.append("--clean")
                
            if self.icon_file_edit.text().strip():
                cmd.extend(["--icon", self.icon_file_edit.text()])
                
            # 添加项目文件
            cmd.append(self.main_file_edit.text())
            
            # 切换到项目目录
            original_dir = os.getcwd()
            project_dir = self.project_dir_edit.text()
            os.chdir(project_dir)
            
            # 执行打包命令
            if translator.current_language == 'en_US':
                self.append_output(f"Starting build: {' '.join(cmd)}")
                self.append_output(f"Working directory: {project_dir}")
                self.append_output(f"Python environment: {python_info}")
            else:
                self.append_output(f"开始打包: {' '.join(cmd)}")
                self.append_output(f"工作目录: {project_dir}")
                self.append_output(f"Python环境: {python_info}")
            
            process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, 
                                     text=True, bufsize=1, universal_newlines=True)
            
            # 实时读取输出
            for line in iter(process.stdout.readline, ''):
                self.append_output(line.strip())
                
            process.stdout.close()
            return_code = process.wait()
            
            # 检查返回码
            if return_code == 0:
                if translator.current_language == 'en_US':
                    self.append_output("Build completed successfully!")
                else:
                    self.append_output("打包成功完成！")
                self.progress_bar.setValue(100)
                
                # 显示生成的文件位置
                dist_dir = os.path.join(project_dir, "dist")
                if os.path.exists(dist_dir):
                    build_info['output_dir'] = dist_dir
                    
                    # 获取生成的文件列表
                    for root, dirs, files in os.walk(dist_dir):
                        for file in files:
                            file_path = os.path.join(root, file)
                            build_info['output_files'].append(file_path)
                            # 计算文件大小
                            try:
                                file_size = os.path.getsize(file_path)
                                build_info['file_size'] = self.format_file_size(file_size)
                            except:
                                pass
                    
                    if translator.current_language == 'en_US':
                        self.append_output(f"Generated files located at: {dist_dir}")
                    else:
                        self.append_output(f"生成文件位于: {dist_dir}")
                    
                # 执行打包后操作
                self.execute_post_build_actions(build_info)
                
            else:
                if translator.current_language == 'en_US':
                    self.append_output(f"Build failed with return code: {return_code}")
                else:
                    self.append_output(f"打包失败，返回码: {return_code}")
                
            # 恢复原始目录
            os.chdir(original_dir)
            
        except Exception as e:
            if translator.current_language == 'en_US':
                self.append_output(f"Error during build process: {str(e)}")
            else:
                self.append_output(f"打包过程中发生错误: {str(e)}")
        finally:
            self.build_btn.setEnabled(True)
            
    def execute_post_build_actions(self, build_info):
        # 显示完成对话框
        if self.show_completion_dialog_check.isChecked():
            QTimer.singleShot(0, lambda: self.show_build_complete_dialog(build_info))
            
        # 删除源文件
        if self.delete_source_check.isChecked():
            try:
                source_file = self.main_file_edit.text()
                if os.path.exists(source_file):
                    os.remove(source_file)
                    if translator.current_language == 'en_US':
                        self.append_output(f"Deleted source file: {source_file}")
                    else:
                        self.append_output(f"已删除源文件: {source_file}")
            except Exception as e:
                if translator.current_language == 'en_US':
                    self.append_output(f"Failed to delete source file: {str(e)}")
                else:
                    self.append_output(f"删除源文件失败: {str(e)}")
                
        # 执行命令
        if self.execute_command_check.isChecked() and self.command_edit.text().strip():
            try:
                command = self.command_edit.text()
                subprocess.Popen(command, shell=True)
                if translator.current_language == 'en_US':
                    self.append_output(f"Executed command: {command}")
                else:
                    self.append_output(f"已执行命令: {command}")
            except Exception as e:
                if translator.current_language == 'en_US':
                    self.append_output(f"Failed to execute command: {str(e)}")
                else:
                    self.append_output(f"执行命令失败: {str(e)}")
                
        # 关机
        if self.shutdown_check.isChecked():
            delay_option = self.shutdown_delay_spin.currentText()
            delay_seconds = 0
            if delay_option == translator.tr('shutdown_options')[1]:  # "5分钟后" or "5 minutes later"
                delay_seconds = 300
            elif delay_option == translator.tr('shutdown_options')[2]:  # "10分钟后" or "10 minutes later"
                delay_seconds = 600
            elif delay_option == translator.tr('shutdown_options')[3]:  # "30分钟后" or "30 minutes later"
                delay_seconds = 1800
                
            try:
                if platform.system() == "Windows":
                    os.system(f"shutdown /s /t {delay_seconds}")
                elif platform.system() == "Darwin":  # macOS
                    os.system(f"sudo shutdown -h +{delay_seconds//60}")
                else:  # Linux
                    os.system(f"shutdown -h +{delay_seconds//60}")
                    
                if translator.current_language == 'en_US':
                    self.append_output(f"System will shutdown {delay_option.lower()}")
                else:
                    self.append_output(f"系统将在 {delay_option} 后关机")
            except Exception as e:
                if translator.current_language == 'en_US':
                    self.append_output(f"Failed to set shutdown: {str(e)}")
                else:
                    self.append_output(f"设置关机失败: {str(e)}")
                
    def show_build_complete_dialog(self, build_info):
        dialog = BuildCompleteDialog(build_info, self)
        self.parent().parent().apply_theme_to_dialog(dialog)
        dialog.exec_()
            
    def format_file_size(self, size_bytes):
        """格式化文件大小"""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size_bytes < 1024.0:
                return f"{size_bytes:.2f} {unit}"
            size_bytes /= 1024.0
        return f"{size_bytes:.2f} TB"
            
    def append_output(self, text):
        def update_ui():
            self.output_text.append(text)
            # 自动滚动到底部
            scrollbar = self.output_text.verticalScrollBar()
            scrollbar.setValue(scrollbar.maximum())
            
        QTimer.singleShot(0, update_ui)

# 主窗口类
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.island = None
        self.self_check_dialog = None
        self.check_thread = None
        self.current_theme = "dark"  # 默认暗色主题
        self.project_count = 0
        self.python_environments = []
        
        # 先显示自检对话框
        self.show_self_check_dialog()
        
    def show_self_check_dialog(self):
        self.self_check_dialog = SelfCheckDialog(self)
        self.self_check_dialog.show()
        self.start_self_check()
        
    def start_self_check(self):
        # 创建灵动岛
        if not self.island:
            self.island = FloatingIsland()
            screen_geometry = QApplication.desktop().screenGeometry()
            island_x = screen_geometry.width() - 60
            self.island.move(island_x, 20)
            self.island.show()
        
        # 启动自检线程
        self.check_thread = SelfCheckThread()
        self.check_thread.update_signal.connect(self.on_check_update)
        self.check_thread.check_complete.connect(self.on_check_complete)
        self.check_thread.start()
        
    def on_check_update(self, text, status):
        # 更新灵动岛
        if self.island:
            self.island.update_content(text, status)
            
        # 更新对话框
        if self.self_check_dialog:
            self.self_check_dialog.update_status(text, status)
            
    def on_check_complete(self, success):
        if success:
            QTimer.singleShot(1500, self.show_main_interface)
        else:
            # 检查失败，对话框已经显示错误状态
            pass
            
    def show_main_interface(self):
        # 隐藏灵动岛
        if self.island:
            self.island.hide()
            self.island = None
            
        # 关闭自检对话框
        if self.self_check_dialog:
            self.self_check_dialog.accept()
            
        # 显示主界面
        self.setup_main_interface()
        self.apply_theme(self.current_theme)
        self.show()
        
    def setup_main_interface(self):
        self.setWindowTitle(translator.tr('window_title'))
        self.setGeometry(100, 100, 1000, 700)
        
        # 创建菜单栏
        self.setup_menu_bar()
        
        # 创建中心窗口
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # 主布局
        main_layout = QHBoxLayout(central_widget)
        
        # 左侧项目列表
        self.setup_project_list(main_layout)
        
        # 右侧标签页区域
        self.setup_tab_area(main_layout)
        
        # 加载Python环境
        self.load_python_environments()
        
    def setup_menu_bar(self):
        menu_bar = QMenuBar(self)
        
        # 文件菜单
        file_menu = menu_bar.addMenu(translator.tr('menu_file'))
        
        new_project_action = QAction(translator.tr('action_new_project'), self)
        new_project_action.triggered.connect(self.add_new_project)
        file_menu.addAction(new_project_action)
        
        file_menu.addSeparator()
        
        exit_action = QAction(translator.tr('action_exit'), self)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        # 工具菜单
        tools_menu = menu_bar.addMenu(translator.tr('menu_tools'))
        
        # 命令终端
        terminal_action = QAction(translator.tr('action_terminal'), self)
        terminal_action.triggered.connect(self.open_terminal)
        tools_menu.addAction(terminal_action)
        
        # Python环境管理
        python_manager_action = QAction(translator.tr('action_python_manager'), self)
        python_manager_action.triggered.connect(self.open_python_manager)
        tools_menu.addAction(python_manager_action)
        
        # 视图菜单
        view_menu = menu_bar.addMenu(translator.tr('menu_view'))
        
        # 主题子菜单 - 修复这里
        theme_menu = view_menu.addMenu(translator.tr('menu_theme'))
        
        light_theme_action = QAction(translator.tr('theme_light'), self)
        light_theme_action.triggered.connect(lambda: self.apply_theme("light"))
        
        dark_theme_action = QAction(translator.tr('theme_dark'), self)
        dark_theme_action.triggered.connect(lambda: self.apply_theme("dark"))
        
        theme_group = QActionGroup(self)
        theme_group.addAction(light_theme_action)
        theme_group.addAction(dark_theme_action)
        
        theme_menu.addAction(light_theme_action)
        theme_menu.addAction(dark_theme_action)
        
        # 语言子菜单 - 修复这里
        language_menu = view_menu.addMenu(translator.tr('menu_language'))
        
        chinese_action = QAction(translator.tr('language_chinese'), self)
        chinese_action.triggered.connect(lambda: self.change_language('zh_CN'))
        
        english_action = QAction(translator.tr('language_english'), self)
        english_action.triggered.connect(lambda: self.change_language('en_US'))
        
        language_group = QActionGroup(self)
        language_group.addAction(chinese_action)
        language_group.addAction(english_action)
        
        language_menu.addAction(chinese_action)
        language_menu.addAction(english_action)
        
        # 设置暗色主题和当前语言为默认选中
        dark_theme_action.setChecked(True)
        if translator.current_language == 'zh_CN':
            chinese_action.setChecked(True)
        else:
            english_action.setChecked(True)
        
        # 帮助菜单
        help_menu = menu_bar.addMenu(translator.tr('menu_help'))
        
        about_action = QAction(translator.tr('action_about'), self)
        about_action.triggered.connect(self.show_about_dialog)
        help_menu.addAction(about_action)
        
        self.setMenuBar(menu_bar)
        
    def setup_project_list(self, main_layout):
        # 左侧项目列表
        left_widget = QWidget()
        left_widget.setMaximumWidth(200)
        left_layout = QVBoxLayout(left_widget)
        
        # 项目列表标题
        project_label = QLabel(translator.tr('project_list_title'))
        project_label.setStyleSheet("font-size: 16px; font-weight: bold; margin: 10px;")
        left_layout.addWidget(project_label)
        
        # 项目列表
        self.project_list = QListWidget()
        self.project_list.currentRowChanged.connect(self.on_project_selected)
        left_layout.addWidget(self.project_list)
        
        # 添加项目按钮
        add_project_btn = QPushButton(translator.tr('add_project_btn'))
        add_project_btn.clicked.connect(self.add_new_project)
        left_layout.addWidget(add_project_btn)
        
        main_layout.addWidget(left_widget)
        
    def setup_tab_area(self, main_layout):
        # 右侧标签页区域
        right_widget = QWidget()
        right_layout = QVBoxLayout(right_widget)
        
        # 标签页控件
        self.tab_widget = QTabWidget()
        self.tab_widget.setTabsClosable(True)
        self.tab_widget.tabCloseRequested.connect(self.close_project_tab)
        right_layout.addWidget(self.tab_widget)
        
        main_layout.addWidget(right_widget, 1)  # 1表示可伸缩
        
        # 添加初始项目
        self.add_new_project()
        
    def add_new_project(self):
        self.project_count += 1
        if translator.current_language == 'en_US':
            project_name = f"Project{self.project_count}"
        else:
            project_name = f"项目{self.project_count}"
        
        # 创建项目部件
        project_widget = ProjectWidget(project_name, self)
        
        # 添加到标签页
        tab_index = self.tab_widget.addTab(project_widget, project_name)
        self.tab_widget.setCurrentIndex(tab_index)
        
        # 添加到项目列表
        list_item = QListWidgetItem(project_name)
        self.project_list.addItem(list_item)
        self.project_list.setCurrentItem(list_item)
        
    def close_project_tab(self, index):
        if self.tab_widget.count() > 1:
            # 从项目列表中移除
            item_text = self.tab_widget.tabText(index)
            items = self.project_list.findItems(item_text, Qt.MatchExactly)
            if items:
                row = self.project_list.row(items[0])
                self.project_list.takeItem(row)
                
            # 移除标签页
            self.tab_widget.removeTab(index)
            
            # 如果删除了当前选中的项目，选择第一个项目
            if self.project_list.count() > 0:
                self.project_list.setCurrentRow(0)
        else:
            if translator.current_language == 'en_US':
                QMessageBox.information(self, translator.tr('info'), "At least one project must be kept")
            else:
                QMessageBox.information(self, translator.tr('info'), "至少需要保留一个项目")
            
    def on_project_selected(self, row):
        if row >= 0 and row < self.tab_widget.count():
            self.tab_widget.setCurrentIndex(row)
            
    def load_python_environments(self):
        # 添加系统Python
        system_python = {
            'name': 'System Python' if translator.current_language == 'en_US' else '系统Python',
            'path': sys.executable,
            'version': sys.version.split()[0],
            'type': 'system'
        }
        self.python_environments.append(system_python)
        
        # 添加程序目录下的Python
        app_python_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'Python')
        if os.path.exists(app_python_dir):
            for item in os.listdir(app_python_dir):
                python_path = os.path.join(app_python_dir, item, 'python.exe' if platform.system() == 'Windows' else 'python')
                if os.path.exists(python_path):
                    env_name = f'Built-in Python - {item}' if translator.current_language == 'en_US' else f'内置Python - {item}'
                    env = {
                        'name': env_name,
                        'path': python_path,
                        'version': 'Unknown' if translator.current_language == 'en_US' else '未知',
                        'type': 'builtin'
                    }
                    self.python_environments.append(env)
                    
    def open_terminal(self):
        terminal = CommandTerminal(self)
        self.apply_theme_to_dialog(terminal)
        terminal.exec_()
        
    def open_python_manager(self):
        python_manager = PythonManagerDialog(self)
        self.apply_theme_to_dialog(python_manager)
        python_manager.exec_()
        
    def change_language(self, language):
        """切换语言"""
        if translator.set_language(language):
            # 重新加载界面
            self.setup_main_interface()
            self.apply_theme(self.current_theme)
            
    def show_about_dialog(self):
        about_dialog = AboutDialog(self)
        self.apply_theme_to_dialog(about_dialog)
        about_dialog.exec_()
        
    def apply_theme_to_dialog(self, dialog):
        """为对话框应用当前主题"""
        if hasattr(self, 'current_theme'):
            if self.current_theme == "light":
                dialog.setStyleSheet("""
                    QDialog {
                        background-color: #f5f5f5;
                        color: #333333;
                    }
                    QFrame {
                        background-color: white;
                        border: 1px solid #c0c0c0;
                        border-radius: 4px;
                    }
                    QGroupBox {
                        background-color: white;
                        border: 1px solid #c0c0c0;
                        border-radius: 4px;
                        margin-top: 1ex;
                        padding-top: 10px;
                        color: #333333;
                    }
                    QGroupBox::title {
                        subcontrol-origin: margin;
                        left: 10px;
                        padding: 0 5px 0 5px;
                        color: #333333;
                    }
                    QTextEdit, QLineEdit, QListWidget, QComboBox {
                        background-color: white;
                        color: #333333;
                        border: 1px solid #c0c0c0;
                        border-radius: 4px;
                    }
                    QPushButton {
                        background-color: #4CAF50;
                        color: white;
                        border: none;
                        padding: 8px 16px;
                        border-radius: 4px;
                    }
                    QPushButton:hover {
                        background-color: #45a049;
                    }
                    QProgressBar {
                        border: 1px solid #c0c0c0;
                        border-radius: 4px;
                        text-align: center;
                    }
                    QProgressBar::chunk {
                        background-color: #4CAF50;
                    }
                """)
            else:
                dialog.setStyleSheet("""
                    QDialog {
                        background-color: #2b2b2b;
                        color: #e0e0e0;
                    }
                    QFrame {
                        background-color: #3c3c3c;
                        border: 1px solid #555555;
                        border-radius: 4px;
                    }
                    QGroupBox {
                        background-color: #3c3c3c;
                        border: 1px solid #555555;
                        border-radius: 4px;
                        margin-top: 1ex;
                        padding-top: 10px;
                        color: #e0e0e0;
                    }
                    QGroupBox::title {
                        subcontrol-origin: margin;
                        left: 10px;
                        padding: 0 5px 0 5px;
                        color: #e0e0e0;
                    }
                    QTextEdit, QLineEdit, QListWidget, QComboBox {
                        background-color: #404040;
                        color: #e0e0e0;
                        border: 1px solid #555555;
                        border-radius: 4px;
                    }
                    QPushButton {
                        background-color: #4CAF50;
                        color: white;
                        border: none;
                        padding: 8px 16px;
                        border-radius: 4px;
                    }
                    QPushButton:hover {
                        background-color: #45a049;
                    }
                    QProgressBar {
                        border: 1px solid #555555;
                        border-radius: 4px;
                        text-align: center;
                        background-color: #404040;
                        color: #e0e0e0;
                    }
                    QProgressBar::chunk {
                        background-color: #4CAF50;
                    }
                """)
            
    def apply_theme(self, theme):
        self.current_theme = theme
        
        if theme == "light":
            # 浅色主题
            light_stylesheet = """
                QMainWindow, QWidget {
                    background-color: #f5f5f5;
                    color: #333333;
                }
                QTabWidget::pane {
                    border: 1px solid #c0c0c0;
                    background-color: white;
                }
                QTabBar::tab {
                    background-color: #e0e0e0;
                    color: #333333;
                    padding: 8px 16px;
                    margin-right: 2px;
                    border: 1px solid #c0c0c0;
                    border-bottom: none;
                    border-top-left-radius: 4px;
                    border-top-right-radius: 4px;
                }
                QTabBar::tab:selected {
                    background-color: white;
                    border-bottom: 1px solid white;
                }
                QFrame {
                    background-color: white;
                    border: 1px solid #c0c0c0;
                    border-radius: 4px;
                }
                QGroupBox {
                    background-color: white;
                    border: 1px solid #c0c0c0;
                    border-radius: 4px;
                    margin-top: 1ex;
                    padding-top: 10px;
                }
                QGroupBox::title {
                    subcontrol-origin: margin;
                    left: 10px;
                    padding: 0 5px 0 5px;
                }
                QTextEdit, QLineEdit, QListWidget, QComboBox {
                    background-color: white;
                    color: #333333;
                    border: 1px solid #c0c0c0;
                    border-radius: 4px;
                    padding: 4px;
                }
                QPushButton {
                    background-color: #4CAF50;
                    color: white;
                    border: none;
                    padding: 8px 16px;
                    border-radius: 4px;
                }
                QPushButton:hover {
                    background-color: #45a049;
                }
                QPushButton:disabled {
                    background-color: #cccccc;
                    color: #666666;
                }
                QProgressBar {
                    border: 1px solid #c0c0c0;
                    border-radius: 4px;
                    text-align: center;
                }
                QProgressBar::chunk {
                    background-color: #4CAF50;
                }
                QMenuBar {
                    background-color: #f0f0f0;
                    color: #333333;
                }
                QMenuBar::item:selected {
                    background-color: #e0e0e0;
                }
                QMenu {
                    background-color: white;
                    color: #333333;
                    border: 1px solid #c0c0c0;
                }
                QMenu::item:selected {
                    background-color: #4CAF50;
                    color: white;
                }
                QCheckBox {
                    spacing: 5px;
                }
                QCheckBox::indicator {
                    width: 13px;
                    height: 13px;
                }
                QCheckBox::indicator:unchecked {
                    border: 1px solid #c0c0c0;
                    background-color: white;
                }
                QCheckBox::indicator:checked {
                    border: 1px solid #4CAF50;
                    background-color: #4CAF50;
                }
            """
            self.setStyleSheet(light_stylesheet)
            
        else:  # dark theme
            # 暗色主题
            dark_stylesheet = """
                QMainWindow, QWidget {
                    background-color: #2b2b2b;
                    color: #e0e0e0;
                }
                QTabWidget::pane {
                    border: 1px solid #555555;
                    background-color: #3c3c3c;
                }
                QTabBar::tab {
                    background-color: #404040;
                    color: #e0e0e0;
                    padding: 8px 16px;
                    margin-right: 2px;
                    border: 1px solid #555555;
                    border-bottom: none;
                    border-top-left-radius: 4px;
                    border-top-right-radius: 4px;
                }
                QTabBar::tab:selected {
                    background-color: #2b2b2b;
                    border-bottom: 1px solid #2b2b2b;
                }
                QFrame {
                    background-color: #3c3c3c;
                    border: 1px solid #555555;
                    border-radius: 4px;
                }
                QGroupBox {
                    background-color: #3c3c3c;
                    border: 1px solid #555555;
                    border-radius: 4px;
                    margin-top: 1ex;
                    padding-top: 10px;
                    color: #e0e0e0;
                }
                QGroupBox::title {
                    subcontrol-origin: margin;
                    left: 10px;
                    padding: 0 5px 0 5px;
                    color: #e0e0e0;
                }
                QTextEdit, QLineEdit, QListWidget, QComboBox {
                    background-color: #404040;
                    color: #e0e0e0;
                    border: 1px solid #555555;
                    border-radius: 4px;
                    padding: 4px;
                }
                QPushButton {
                    background-color: #4CAF50;
                    color: white;
                    border: none;
                    padding: 8px 16px;
                    border-radius: 4px;
                }
                QPushButton:hover {
                    background-color: #45a049;
                }
                QPushButton:disabled {
                    background-color: #555555;
                    color: #888888;
                }
                QProgressBar {
                    border: 1px solid #555555;
                    border-radius: 4px;
                    text-align: center;
                    background-color: #404040;
                    color: #e0e0e0;
                }
                QProgressBar::chunk {
                    background-color: #4CAF50;
                }
                QMenuBar {
                    background-color: #353535;
                    color: #e0e0e0;
                }
                QMenuBar::item:selected {
                    background-color: #505050;
                }
                QMenu {
                    background-color: #404040;
                    color: #e0e0e0;
                    border: 1px solid #555555;
                }
                QMenu::item:selected {
                    background-color: #4CAF50;
                }
                QCheckBox {
                    spacing: 5px;
                    color: #e0e0e0;
                }
                QCheckBox::indicator {
                    width: 13px;
                    height: 13px;
                }
                QCheckBox::indicator:unchecked {
                    border: 1px solid #555555;
                    background-color: #404040;
                }
                QCheckBox::indicator:checked {
                    border: 1px solid #4CAF50;
                    background-color: #4CAF50;
                }
            """
            self.setStyleSheet(dark_stylesheet)

# 其他类保持不变 (FloatingIsland, SelfCheckThread, SelfCheckDialog)
class FloatingIsland(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()
        self.animation_setup()
        
    def setup_ui(self):
        # 设置无边框、半透明、置顶
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool)
        self.setAttribute(Qt.WA_TranslucentBackground)
        
        # 主窗口
        self.main_frame = QFrame(self)
        self.main_frame.setStyleSheet("""
            QFrame {
                background-color: rgba(40, 40, 40, 220);
                border-radius: 25px;
                border: 1px solid rgba(255, 255, 255, 100);
            }
        """)
        
        # 布局
        layout = QVBoxLayout(self.main_frame)
        if translator.current_language == 'en_US':
            self.content_label = QLabel("System self-checking...")
        else:
            self.content_label = QLabel("系统自检中...")
        self.content_label.setStyleSheet("color: white; font-size: 12px; padding: 5px;")
        self.content_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.content_label)
        
        # 进度指示器
        self.progress_label = QLabel("●")
        self.progress_label.setStyleSheet("color: #4CAF50; font-size: 16px;")
        self.progress_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.progress_label)
        
        self.setFixedSize(50, 50)  # 初始大小
        self.main_frame.setGeometry(0, 0, 50, 50)
        
    def animation_setup(self):
        # 展开动画
        self.expand_animation = QPropertyAnimation(self.main_frame, b"geometry")
        self.expand_animation.setDuration(300)
        self.expand_animation.setEasingCurve(QEasingCurve.OutCubic)
        
        # 收起动画
        self.collapse_animation = QPropertyAnimation(self.main_frame, b"geometry")
        self.collapse_animation.setDuration(300)
        self.collapse_animation.setEasingCurve(QEasingCurve.OutCubic)
        
        self.is_expanded = False
        
    def enterEvent(self, event):
        self.expand()
        
    def leaveEvent(self, event):
        self.collapse()
        
    def expand(self):
        if not self.is_expanded:
            self.is_expanded = True
            self.expand_animation.setStartValue(QRect(0, 0, 50, 50))
            self.expand_animation.setEndValue(QRect(0, 0, 250, 100))
            self.setFixedSize(250, 100)
            self.expand_animation.start()
            
    def collapse(self):
        if self.is_expanded:
            self.is_expanded = False
            self.collapse_animation.setStartValue(QRect(0, 0, 250, 100))
            self.collapse_animation.setEndValue(QRect(0, 0, 50, 50))
            self.setFixedSize(50, 50)
            self.collapse_animation.start()
            
    def update_content(self, text, status="info"):
        self.content_label.setText(text)
        
        # 根据状态更新进度指示器颜色
        color_map = {
            "info": "#2196F3",      # 蓝色 - 信息
            "success": "#4CAF50",   # 绿色 - 成功
            "warning": "#FF9800",   # 橙色 - 警告
            "error": "#F44336",     # 红色 - 错误
            "working": "#9C27B0"    # 紫色 - 工作中
        }
        
        color = color_map.get(status, "#2196F3")
        self.progress_label.setStyleSheet(f"color: {color}; font-size: 16px;")

class SelfCheckThread(QThread):
    update_signal = pyqtSignal(str, str)  # text, status
    check_complete = pyqtSignal(bool)     # success
    
    def __init__(self):
        super().__init__()
        
    def run(self):
        if translator.current_language == 'en_US':
            self.update_signal.emit("Starting system self-check...", "info")
        else:
            self.update_signal.emit("开始系统自检...", "info")
        
        # 检查Python
        python_ok = self.check_python()
        if not python_ok:
            self.check_complete.emit(False)
            return
            
        # 检查PyInstaller
        pyinstaller_ok = self.check_pyinstaller()
        if not pyinstaller_ok:
            self.check_complete.emit(False)
            return
            
        if translator.current_language == 'en_US':
            self.update_signal.emit("All checks passed, preparing to launch main interface...", "success")
        else:
            self.update_signal.emit("所有检查通过，准备启动主界面...", "success")
        self.check_complete.emit(True)
        
    def check_python(self):
        if translator.current_language == 'en_US':
            self.update_signal.emit("Checking Python installation...", "working")
        else:
            self.update_signal.emit("检查Python安装...", "working")
        
        try:
            # 尝试运行 python --version
            result = subprocess.run(['python', '--version'], 
                                  capture_output=True, text=True, timeout=10)
            
            if result.returncode == 0:
                version = result.stdout.strip()
                if 'Python 3' in version:
                    if translator.current_language == 'en_US':
                        self.update_signal.emit(f"Python check passed: {version}", "success")
                    else:
                        self.update_signal.emit(f"Python检查通过: {version}", "success")
                    return True
                else:
                    if translator.current_language == 'en_US':
                        self.update_signal.emit(f"Unsupported Python version: {version}", "warning")
                    else:
                        self.update_signal.emit(f"Python版本不受支持: {version}", "warning")
            else:
                if translator.current_language == 'en_US':
                    self.update_signal.emit("Python check failed", "error")
                else:
                    self.update_signal.emit("Python检查失败", "error")
                
        except FileNotFoundError:
            if translator.current_language == 'en_US':
                self.update_signal.emit("Python not installed or not in PATH", "error")
            else:
                self.update_signal.emit("Python未安装或未添加到PATH", "error")
        except subprocess.TimeoutExpired:
            if translator.current_language == 'en_US':
                self.update_signal.emit("Python check timeout", "error")
            else:
                self.update_signal.emit("Python检查超时", "error")
        except Exception as e:
            if translator.current_language == 'en_US':
                self.update_signal.emit(f"Python check exception: {str(e)}", "error")
            else:
                self.update_signal.emit(f"Python检查异常: {str(e)}", "error")
            
        return False
        
    def check_pyinstaller(self):
        if translator.current_language == 'en_US':
            self.update_signal.emit("Checking PyInstaller...", "working")
        else:
            self.update_signal.emit("检查PyInstaller...", "working")
        
        try:
            # 尝试运行 pyinstaller --version
            result = subprocess.run(['pyinstaller', '--version'], 
                                  capture_output=True, text=True, timeout=10)
            
            if result.returncode == 0:
                version = result.stdout.strip()
                if translator.current_language == 'en_US':
                    self.update_signal.emit(f"PyInstaller check passed: {version}", "success")
                else:
                    self.update_signal.emit(f"PyInstaller检查通过: {version}", "success")
                return True
            else:
                if translator.current_language == 'en_US':
                    self.update_signal.emit("PyInstaller not properly installed", "warning")
                else:
                    self.update_signal.emit("PyInstaller未正确安装", "warning")
                
        except FileNotFoundError:
            if translator.current_language == 'en_US':
                self.update_signal.emit("PyInstaller not installed", "warning")
            else:
                self.update_signal.emit("PyInstaller未安装", "warning")
        except subprocess.TimeoutExpired:
            if translator.current_language == 'en_US':
                self.update_signal.emit("PyInstaller check timeout", "error")
            else:
                self.update_signal.emit("PyInstaller检查超时", "error")
        except Exception as e:
            if translator.current_language == 'en_US':
                self.update_signal.emit(f"PyInstaller check exception: {str(e)}", "error")
            else:
                self.update_signal.emit(f"PyInstaller检查异常: {str(e)}", "error")
            
        # 尝试安装PyInstaller
        return self.install_pyinstaller()
        
    def install_pyinstaller(self):
        if translator.current_language == 'en_US':
            self.update_signal.emit("Installing PyInstaller...", "working")
        else:
            self.update_signal.emit("正在安装PyInstaller...", "working")
        
        try:
            # 使用pip安装pyinstaller
            result = subprocess.run([sys.executable, '-m', 'pip', 'install', 'pyinstaller'], 
                                  capture_output=True, text=True, timeout=120)
            
            if result.returncode == 0:
                if translator.current_language == 'en_US':
                    self.update_signal.emit("PyInstaller installation successful", "success")
                else:
                    self.update_signal.emit("PyInstaller安装成功", "success")
                
                # 验证安装
                verify_result = subprocess.run(['pyinstaller', '--version'], 
                                             capture_output=True, text=True, timeout=10)
                if verify_result.returncode == 0:
                    if translator.current_language == 'en_US':
                        self.update_signal.emit("PyInstaller verification passed", "success")
                    else:
                        self.update_signal.emit("PyInstaller验证通过", "success")
                    return True
                else:
                    if translator.current_language == 'en_US':
                        self.update_signal.emit("PyInstaller verification failed after installation", "error")
                    else:
                        self.update_signal.emit("PyInstaller安装后验证失败", "error")
            else:
                error_msg = result.stderr.strip() if result.stderr else "Unknown error"
                if translator.current_language == 'en_US':
                    self.update_signal.emit(f"PyInstaller installation failed: {error_msg}", "error")
                else:
                    self.update_signal.emit(f"PyInstaller安装失败: {error_msg}", "error")
                
        except subprocess.TimeoutExpired:
            if translator.current_language == 'en_US':
                self.update_signal.emit("PyInstaller installation timeout", "error")
            else:
                self.update_signal.emit("PyInstaller安装超时", "error")
        except Exception as e:
            if translator.current_language == 'en_US':
                self.update_signal.emit(f"PyInstaller installation exception: {str(e)}", "error")
            else:
                self.update_signal.emit(f"PyInstaller安装异常: {str(e)}", "error")
            
        return False

class SelfCheckDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()
        
    def setup_ui(self):
        self.setWindowTitle(translator.tr('system_check') + " - GUInstaller")
        self.setModal(True)
        self.setFixedSize(400, 300)
        
        layout = QVBoxLayout()
        
        # 标题
        title_label = QLabel(translator.tr('system_check'))
        title_label.setStyleSheet("font-size: 18px; font-weight: bold; margin: 10px;")
        title_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(title_label)
        
        # 状态图标和文本
        status_widget = QWidget()
        status_layout = QHBoxLayout(status_widget)
        
        self.status_icon = QLabel("⏳")
        self.status_icon.setStyleSheet("font-size: 48px; margin: 10px;")
        status_layout.addWidget(self.status_icon)
        
        if translator.current_language == 'en_US':
            self.status_text = QLabel("Checking system environment...")
        else:
            self.status_text = QLabel("正在检查系统环境...")
        self.status_text.setStyleSheet("font-size: 14px; margin: 10px;")
        self.status_text.setWordWrap(True)
        status_layout.addWidget(self.status_text)
        
        layout.addWidget(status_widget)
        
        # 详细输出
        self.detail_text = QTextEdit()
        self.detail_text.setReadOnly(True)
        self.detail_text.setMaximumHeight(120)
        if translator.current_language == 'en_US':
            layout.addWidget(QLabel("Detailed output:"))
        else:
            layout.addWidget(QLabel("详细输出:"))
        layout.addWidget(self.detail_text)
        
        # 按钮
        button_box = QDialogButtonBox()
        self.retry_button = QPushButton(translator.tr('retry_check'))
        self.continue_button = QPushButton(translator.tr('continue_startup'))
        self.quit_button = QPushButton(translator.tr('quit_program'))
        
        self.retry_button.clicked.connect(self.retry_check)
        self.continue_button.clicked.connect(self.accept)
        self.quit_button.clicked.connect(self.reject)
        
        button_box.addButton(self.retry_button, QDialogButtonBox.ActionRole)
        button_box.addButton(self.continue_button, QDialogButtonBox.AcceptRole)
        button_box.addButton(self.quit_button, QDialogButtonBox.RejectRole)
        
        layout.addWidget(button_box)
        
        self.setLayout(layout)
        
        # 初始状态
        self.continue_button.setEnabled(False)
        
    def update_status(self, text, status_type="info"):
        self.detail_text.append(f"[{status_type.upper()}] {text}")
        
        # 滚动到底部
        scrollbar = self.detail_text.verticalScrollBar()
        scrollbar.setValue(scrollbar.maximum())
        
        # 更新状态显示
        if translator.current_language == 'en_US':
            status_config = {
                "info": ("⏳", "Checking system environment..."),
                "working": ("🔄", "Performing operation..."),
                "success": ("✅", "Check passed"),
                "warning": ("⚠️", "Warning found"),
                "error": ("❌", "Check failed")
            }
        else:
            status_config = {
                "info": ("⏳", "正在检查系统环境..."),
                "working": ("🔄", "正在执行操作..."),
                "success": ("✅", "检查通过"),
                "warning": ("⚠️", "发现警告"),
                "error": ("❌", "检查失败")
            }
        
        icon, default_text = status_config.get(status_type, ("⏳", "Checking..." if translator.current_language == 'en_US' else "正在检查..."))
        self.status_icon.setText(icon)
        
        if status_type in ["success", "error"]:
            self.status_text.setText(text)
        else:
            self.status_text.setText(default_text)
            
        # 根据最终状态更新按钮状态
        if status_type == "success":
            self.continue_button.setEnabled(True)
            self.retry_button.setEnabled(False)
        elif status_type == "error":
            self.continue_button.setEnabled(False)
            self.retry_button.setEnabled(True)
            
    def retry_check(self):
        self.detail_text.clear()
        if translator.current_language == 'en_US':
            self.update_status("Restarting system check...", "info")
        else:
            self.update_status("重新开始系统检查...", "info")
        self.continue_button.setEnabled(False)
        self.retry_button.setEnabled(False)
        self.parent().start_self_check()

def main():
    app = QApplication(sys.argv)
    
    # 设置应用样式
    app.setStyle('Fusion')
    
    # 设置应用程序名称
    app.setApplicationName("GUInstaller")
    app.setApplicationVersion("1.0.0")
    
    window = MainWindow()
    
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()