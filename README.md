### GUInstaller
---------------------------------------------------------------------------------------------------------
### Basic Usage / 基本使用

1. **Create New Project / 创建新项目**
   - Click "Add New Project" button / 点击"添加新项目"按钮
   - Set project name and directory / 设置项目名称和目录

2. **Configure Project / 配置项目**
   - Select main Python file / 选择主 Python 文件
   - Set application icon (optional) / 设置应用程序图标（可选）
   - Select target platform and packaging options / 选择目标平台和打包选项

3. **Start Packaging / 开始打包**
   - Click "Start Build" button / 点击"开始打包"按钮
   - View real-time build output / 查看实时构建输出
   - Wait for packaging to complete / 等待打包完成

## 📖 Detailed Usage Guide / 详细使用指南

### Project Configuration / 项目配置

**Basic Settings / 基本设置**
- **Project Name**: Name of the packaged application / 打包后应用程序的名称
- **Project Directory**: Folder containing the Python project / Python 项目所在的文件夹
- **Main File**: Entry point Python file of the project / 项目的入口 Python 文件
- **Icon File**: Application icon (supports .ico, .icns formats) / 应用程序图标（支持 .ico, .icns 格式）

**Python Environment / Python 环境**
- Automatically detects system Python environments / 自动检测系统 Python 环境
- Supports virtual environments and Conda environments / 支持虚拟环境和 Conda 环境
- Can manually add custom Python interpreters / 可手动添加自定义 Python 解释器

**Packaging Options / 打包选项**
- **One-file Packaging**: Package all dependencies into a single executable file / 将所有依赖打包到单个可执行文件
- **No Console Window**: Hide command line window (suitable for GUI applications) / 隐藏命令行窗口（适用于 GUI 应用）
- **Clean Build Cache**: Clear previous build files / 清除之前的构建文件

### Automation Operations / 自动化操作

After packaging completes, you can perform the following operations / 打包完成后可执行以下操作：
- **Show Completion Dialog** - View build details and generated files / 显示完成对话框 - 查看构建详情和生成文件
- **Delete Source Files** - Automatically clean up source code (optional) / 删除源文件 - 自动清理源代码（可选）
- **Execute Commands** - Run custom commands / 执行命令 - 运行自定义命令
- **Automatic Shutdown** - Set delayed shutdown time / 自动关机 - 设置延迟关机时间

### Python Environment Management / Python 环境管理

Through "Tools" → "Python Environment Manager" you can / 通过"工具" → "Python环境管理"可以：
- View all available Python environments / 查看所有可用的 Python 环境
- Check PyInstaller installation status / 检查 PyInstaller 安装状态
- Install/update PyInstaller / 安装/更新 PyInstaller
- Manage Python package dependencies / 管理 Python 包依赖

## 🛠️ Development & Contribution / 开发与贡献

### Project Structure / 项目结构

GUInstaller/
├── Program Code/
│ └── 1.0.0/
│ └── GUInstaller.py # Main program file / 主程序文件
├── requirements.txt # Dependency package list / 依赖包列表
└── README.md # Project documentation / 项目说明文档
### Development Environment Setup / 开发环境设置

1. **Create Virtual Environment / 创建虚拟环境**
bash
python -m venv venv
source venv/bin/activate # Linux/macOS
venv\Scripts\activate # Windows
2. **Install Development Dependencies / 安装开发依赖**
bash
pip install -r requirements.txt
3. **Run Development Version / 运行开发版本**
bash
python GUInstaller.py

### Contribution Guidelines / 贡献指南

We welcome contributions in all forms! Please follow these steps / 我们欢迎各种形式的贡献！请遵循以下步骤：

1. Fork the repository / Fork 本仓库
2. Create a feature branch / 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. Commit your changes / 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch / 推送到分支 (`git push origin feature/AmazingFeature`)
5. Create a Pull Request / 创建 Pull Request

## 📋 System Requirements / 系统要求

### Operating System / 操作系统
- **Windows**: 7/8/10/11 (64-bit)
- **macOS**: 10.14 or higher / 10.14 或更高版本
- **Linux**: Ubuntu 16.04+, CentOS 7+, or other modern distributions / Ubuntu 16.04+, CentOS 7+, 或其他现代发行版

### Hardware Requirements / 硬件要求
- **Memory**: At least 2GB RAM / 至少 2GB RAM
- **Storage**: At least 500MB free space / 至少 500MB 可用空间
- **Display**: Supports 1024x768 resolution / 支持 1024x768 分辨率

## 🔍 FAQ / 常见问题

### Q: Getting "PyInstaller not found" error during packaging
A: Make sure PyInstaller is installed: `pip install pyinstaller`

### Q: 打包时出现 "PyInstaller not found" 错误
A: 请确保已安装 PyInstaller: `pip install pyinstaller`

### Q: The packaged file is too large, what should I do?
A: Try excluding unnecessary dependencies, or use virtual environment to reduce package size

### Q: 打包后的文件太大怎么办？
A: 可以尝试排除不必要的依赖，或使用虚拟环境减少包大小

### Q: How to add icons to the application?
A: Select icon file in project configuration, supports .ico (Windows) and .icns (macOS) formats

### Q: 如何为应用程序添加图标？
A: 在项目配置中选择图标文件，支持 .ico (Windows) 和 .icns (macOS) 格式

### Q: Does it support Python 2?
A: No, GUInstaller only supports Python 3.6 and above

### Q: 支持 Python 2 吗？
A: 不支持，GUInstaller 仅支持 Python 3.6 及以上版本

## 📄 License / 许可证

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 🙏 Acknowledgements / 致谢

Thanks to the following open source projects for support / 感谢以下开源项目的支持：
- [PyInstaller](https://www.pyinstaller.org/) - Powerful Python packaging tool / 强大的 Python 打包工具
- [PyQt5](https://riverbankcomputing.com/software/pyqt/) - Cross-platform GUI framework / 跨平台 GUI 框架
- [psutil](https://github.com/giampaolo/psutil) - System monitoring tool / 系统监控工具

## 📞 Contact & Support / 联系与支持

- **Project Homepage**: [https://github.com/JerryShiWen/GUInstaller](https://github.com/JerryShiWen/GUInstaller)
- **Issue Tracker**: [GitHub Issues](https://github.com/JerryShiWen/GUInstaller/issues)
- **Email Contact**: Get author contact information through GitHub homepage

- **项目主页**: [https://github.com/JerryShiWen/GUInstaller](https://github.com/JerryShiWen/GUInstaller)
- **问题反馈**: [GitHub Issues](https://github.com/JerryShiWen/GUInstaller/issues)
- **邮箱联系**: 通过 GitHub 主页获取作者联系方式

---

⭐ If this project helps you, please give it a star! Your support is our motivation for continuous improvement!

⭐ 如果这个项目对你有帮助，请给个 Star！你的支持是我们持续改进的动力！
