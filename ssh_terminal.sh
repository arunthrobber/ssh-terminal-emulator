#!/bin/bash
"""
SSH Terminal Emulator Launcher
Quick launcher script for the SSH Terminal Emulator application.
"""

# Check if Python 3 is available
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed or not in PATH"
    exit 1
fi

# Check if paramiko is installed
python3 -c "import paramiko" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "Error: paramiko library not found. Installing..."
    pip3 install paramiko==3.4.0 cryptography
    if [ $? -ne 0 ]; then
        echo "Failed to install required dependencies. Please install manually:"
        echo "pip3 install paramiko==3.4.0 cryptography"
        exit 1
    fi
else
    # Check if we have the right version (avoid public_blob issues)
    python3 -c "import paramiko; assert '3.' in paramiko.__version__" 2>/dev/null
    if [ $? -ne 0 ]; then
        echo "Updating paramiko to compatible version..."
        pip3 install paramiko==3.4.0
    fi
fi

# Get the directory where this script is located
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )"

# Launch the SSH Terminal Emulator
python3 "${SCRIPT_DIR}/ssh_terminal.py" "$@"
