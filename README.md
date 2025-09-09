# ShowMD - Beautiful Markdown Viewer

A simple yet powerful command-line utility that converts Markdown files to beautifully styled HTML and displays them in your default web browser.

![ShowMD Demo](https://img.shields.io/badge/markdown-viewer-blue) ![Python](https://img.shields.io/badge/python-3.6+-green) ![License](https://img.shields.io/badge/license-MIT-brightgreen)

## ✨ Features

- 🌐 **Browser-based rendering** - Opens in your default web browser for the best viewing experience
- 🎨 **Dual themes** - Choose between light (default) and dark themes
- 💻 **Syntax highlighting** - Beautiful code syntax highlighting for multiple languages
- 📊 **Table support** - Professional table rendering with proper borders
- 🔗 **Full Markdown support** - Headers, lists, links, blockquotes, and more
- 🚀 **Fast and lightweight** - No heavy GUI dependencies
- 📱 **Responsive design** - Adapts to any browser window size

## 🛠 Installation

### Prerequisites

- Python 3.6 or higher
- `markdown` library (automatically installed)

### Method 1: Quick Install (Recommended)

```bash
# Clone or download the repository
cd /path/to/showmd

# Run the installer
./install.sh
```

### Method 2: Manual Installation

```bash
# Make the script executable
chmod +x showmd.py

# Create a symlink in your PATH
sudo ln -sf /path/to/showmd/showmd.py /usr/local/bin/showmd
```

### Method 3: Python Package

```bash
# Install as a Python package
pip3 install -e .
```

## 🚀 Usage

### Basic Usage

```bash
# View a markdown file (light theme - default)
showmd document.md

# View with dark theme
showmd document.md --theme dark

# Show help
showmd --help
```

### Command Line Options

```
usage: showmd [-h] [--theme {light,dark}] markdown_file

Convert markdown file to HTML and display in default browser

positional arguments:
  markdown_file         Path to the markdown file to convert

options:
  -h, --help            show this help message and exit
  --theme {light,dark}  Choose theme: light (default) or dark
```

## 🎨 Themes

### Light Theme (Default)
- Clean, professional white background
- GitHub-style markdown rendering
- Perfect for documentation and reading

### Dark Theme
- Beautiful dark background inspired by GitHub Dark
- Reduced eye strain in low-light environments
- Syntax highlighting optimized for dark backgrounds

## 📝 Supported Markdown Features

- **Headers** (H1-H6) with proper typography
- **Text formatting** - **bold**, *italic*, `inline code`
- **Code blocks** with syntax highlighting
- **Tables** with professional borders
- **Lists** - both ordered and unordered
- **Blockquotes** with visual left borders
- **Links** with hover effects
- **Images** (responsive)
- **Horizontal rules**

## 🖼 Examples

### Code Blocks
```python
def hello_world():
    print("Hello, World!")
    return True
```

### Tables
| Feature | Status |
|---------|--------|
| Markdown parsing | ✅ |
| HTML conversion | ✅ |
| Browser display | ✅ |

### Blockquotes
> This is a sample blockquote that demonstrates the visual styling of quoted text in ShowMD.

## 🔧 Dependencies

- **Python 3.6+** - Core runtime
- **markdown** - Markdown to HTML conversion with extensions
  - `extra` - Additional markdown features
  - `codehilite` - Syntax highlighting
  - `toc` - Table of contents support

Install dependencies:
```bash
pip3 install markdown
```

## 📁 Project Structure

```
showmd/
├── showmd.py          # Main application
├── install.sh         # Installation script
├── setup.py          # Python package setup
├── sample.md         # Sample markdown file
└── README.md         # This file
```

## 🛡 How It Works

1. **Parse** - Reads the markdown file and validates input
2. **Convert** - Uses Python's `markdown` library to convert to HTML
3. **Style** - Applies beautiful CSS styling based on selected theme
4. **Display** - Creates temporary HTML file and opens in default browser
5. **Clean** - Temporary files are cleaned up on system restart

## 🔍 Troubleshooting

### Common Issues

**Command not found**
```bash
# Check if showmd is in your PATH
which showmd

# If not, reinstall or add to PATH manually
```

**Python not found**
```bash
# Make sure Python 3 is installed
python3 --version

# Install Python 3 if needed (macOS)
brew install python3
```

**Module not found: markdown**
```bash
# Install the markdown library
pip3 install markdown
```

### Browser doesn't open automatically
The HTML file path is printed to the terminal. You can manually copy and paste it into your browser.

## 🤝 Contributing

Contributions are welcome! Here are some ways you can help:

- 🐛 Report bugs
- 💡 Suggest new features
- 🎨 Improve themes and styling
- 📚 Improve documentation
- 🧪 Add tests

## 📄 License

This project is licensed under the MIT License - see below for details:

```
MIT License

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## 🙏 Acknowledgments

- **Python Markdown** - For the excellent markdown parsing library
- **GitHub** - For the beautiful styling inspiration
- **The Markdown community** - For creating such a wonderful markup language

## 📊 Version History

- **v1.0.0** - Initial release
  - Browser-based rendering
  - Light and dark themes
  - Full markdown support
  - Syntax highlighting
  - Professional table rendering

---

**Made with ❤️ for the Markdown community**

*Happy reading! 📖*