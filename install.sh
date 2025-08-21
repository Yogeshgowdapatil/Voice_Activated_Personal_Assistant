#!/bin/bash
# Voice Assistant CLI Installation Script

echo "🎤 Voice-Activated Personal Assistant - CLI Installer"
echo "======================================================"

# Get the current directory (where the voice assistant is located)
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
echo "📂 Project directory: $SCRIPT_DIR"

# Check if main.py exists
if [ ! -f "$SCRIPT_DIR/main.py" ]; then
    echo "❌ Error: main.py not found in $SCRIPT_DIR"
    echo "💡 Make sure you're running this script from the Voice-Activated Personal Assistant directory"
    exit 1
fi

# Install Python dependencies
echo ""
echo "📦 Installing Python dependencies..."
if pip3 install -r "$SCRIPT_DIR/requirements.txt"; then
    echo "✅ Dependencies installed successfully"
else
    echo "❌ Failed to install dependencies"
    exit 1
fi

# Create ~/.local/bin if it doesn't exist
mkdir -p ~/.local/bin

# Create the CLI wrapper
echo ""
echo "🔧 Creating CLI wrapper..."
cat > ~/.local/bin/voice-assistant << EOF
#!/usr/bin/env python3
"""
Voice Assistant CLI - System-wide launcher
A command-line wrapper for the Voice-Activated Personal Assistant
"""

import os
import sys

# Path to the voice assistant project
PROJECT_DIR = "$SCRIPT_DIR"
MAIN_SCRIPT = os.path.join(PROJECT_DIR, "main.py")

def main():
    """Main entry point for the CLI"""
    print("🎤 Voice-Activated Personal Assistant")
    print("=====================================")
    
    # Check if main.py exists
    if not os.path.exists(MAIN_SCRIPT):
        print(f"❌ Error: Voice assistant not found at {MAIN_SCRIPT}")
        print("💡 Make sure the Voice-Activated Personal Assistant is properly installed.")
        sys.exit(1)
    
    # Run the voice assistant
    try:
        # Import and run the assistant directly
        sys.path.insert(0, PROJECT_DIR)
        from main import main as run_assistant
        run_assistant()
    except KeyboardInterrupt:
        print("\\n👋 Voice assistant stopped by user")
        sys.exit(0)
    except Exception as e:
        print(f"❌ Error running voice assistant: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
EOF

# Make the CLI wrapper executable
chmod +x ~/.local/bin/voice-assistant
echo "✅ CLI wrapper created at ~/.local/bin/voice-assistant"

# Check if ~/.local/bin is in PATH
if [[ ":$PATH:" != *":$HOME/.local/bin:"* ]]; then
    echo ""
    echo "🔧 Adding ~/.local/bin to PATH..."
    
    # Detect shell and add to appropriate config file
    if [ -n "$ZSH_VERSION" ]; then
        echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zshrc
        echo "✅ Added to ~/.zshrc"
    elif [ -n "$BASH_VERSION" ]; then
        echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
        echo "✅ Added to ~/.bashrc"
    else
        echo "❓ Unknown shell. Please manually add ~/.local/bin to your PATH"
    fi
    
    echo "💡 Restart your terminal or run: source ~/.zshrc"
else
    echo "✅ ~/.local/bin is already in PATH"
fi

echo ""
echo "🎉 Installation complete!"
echo ""
echo "🚀 Usage:"
echo "  - Run: voice-assistant (if ~/.local/bin is in PATH)"
echo "  - Or run: ~/.local/bin/voice-assistant"
echo "  - Or run: python3 $SCRIPT_DIR/main.py"
echo ""
echo "💡 Features:"
echo "  - Wikipedia searches"
echo "  - Weather updates"  
echo "  - Jokes"
echo "  - Time/Date"
echo "  - YouTube search"
echo "  - Google search"
echo "  - Voice or text input modes"
echo ""
echo "🔧 To enable voice mode:"
echo "  - System Preferences → Security & Privacy → Privacy → Microphone"
echo "  - Enable Terminal"
echo ""
echo "📝 Type 'help' once running to see all commands"
