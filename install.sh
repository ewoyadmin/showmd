#!/bin/bash
# Install script for showmd

# Get the directory where this script is located
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )"
SHOWMD_PATH="$SCRIPT_DIR/showmd.py"

# Make showmd.py executable
chmod +x "$SHOWMD_PATH"

# Create wrapper script
cat > /tmp/showmd << 'EOF'
#!/bin/bash
# ShowMD wrapper script
SCRIPT_DIR="$(dirname "$(readlink -f "$0" 2>/dev/null || echo "$0")")"
SHOWMD_SCRIPT="__SHOWMD_PATH__"

# Check if Python 3 is available
if command -v python3 >/dev/null 2>&1; then
    python3 "$SHOWMD_SCRIPT" "$@"
elif command -v python >/dev/null 2>&1; then
    python "$SHOWMD_SCRIPT" "$@"
else
    echo "Error: Python 3 is required but not installed." >&2
    exit 1
fi
EOF

# Replace placeholder with actual path
sed "s|__SHOWMD_PATH__|$SHOWMD_PATH|g" /tmp/showmd > /tmp/showmd_final

# Install to /usr/local/bin
sudo cp /tmp/showmd_final /usr/local/bin/showmd
sudo chmod +x /usr/local/bin/showmd

# Clean up
rm /tmp/showmd /tmp/showmd_final

echo "✅ ShowMD installed successfully!"
echo "You can now use 'showmd' from anywhere in your terminal."
echo ""
echo "Examples:"
echo "  showmd document.md"
echo "  showmd document.md --theme dark"
echo "  showmd --help"