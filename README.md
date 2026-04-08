# 🔊 Volume Control Taskbar

A professional, minimalist system tray utility to control Windows volume with a clean, fluent aesthetic. Built for simplicity and performance.

## ✨ Features
- **Minimalist Design**: Lightweight system tray icon that complements Windows 11 Fluent Design.
- **Toggle Mute**: Instantly mute/unmute audio with a single click or menu selection.
- **Dynamic Icons**: The icon updates in real-time to show active or muted status.
- **Background Sync**: Stays in sync even if you change volume using hardware buttons.
- **Zero Configuration**: Just run the script (or exe) and it works.

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- Dependencies: `pystray`, `pycaw`, `Pillow`

### Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/Volume-Control-Taskbar.git
   cd Volume-Control-Taskbar
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application:
   ```bash
   python src/main.py
   ```

## 🛠️ Enhancements & Customization
- **Change Icons**: Replace icons in the `assets/` folder to customize the taskbar look.
- **Custom Steps**: Modify `audio_handler.py` to change volume increment steps (default is 5%).

## 📦 Building for Distribution
To create a standalone `.exe`:
```bash
pip install pyinstaller
pyinstaller --noconsole --onefile --icon=assets/icon_active.ico src/main.py
```

## 📜 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---
*Created as part of the EliteSuite project by [Nandha](https://github.com/your-profile).* 
