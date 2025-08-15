# SSH Terminal Emulator

[![Python](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/platform-macOS%20%7C%20Linux-lightgrey.svg)]()

A comprehensive terminal-based SSH client for managing and connecting to remote servers with an intuitive interface. Built with Python and featuring full terminal emulation, server management, and secure authentication.

![SSH Terminal Emulator Demo](https://via.placeholder.com/800x400/2C3E50/ECF0F1?text=SSH+Terminal+Emulator)

## ✨ Features

- 🚀 **Easy Server Management**: Add, edit, delete, and organize your SSH servers
- 🔐 **Multiple Authentication Methods**: Support for password and SSH key authentication  
- 🖥️ **Interactive Shell Sessions**: Full terminal emulation with real-time interaction
- 📁 **Configuration Management**: Save/load server configurations, export/import settings
- 🎨 **Colored Interface**: Beautiful terminal UI with color-coded output
- 🔧 **Connection Testing**: Test connections before attempting to connect
- ⚡ **Quick Access**: Fast server selection and connection
- 🛡️ **Security Features**: No password storage, secure key handling, connection timeouts

## 🚀 Quick Start

### Prerequisites

- Python 3.9 or higher
- macOS or Linux (Windows support via WSL)

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/[YOUR_USERNAME]/ssh-terminal-emulator.git
   cd ssh-terminal-emulator
   ```

2. **Install dependencies:**
   ```bash
   pip3 install paramiko==3.4.0 cryptography
   ```

3. **Make scripts executable:**
   ```bash
   chmod +x ssh_terminal.py ssh_terminal.sh
   ```

4. **Run the application:**
   ```bash
   python3 ssh_terminal.py
   # OR
   ./ssh_terminal.sh
   ```

## 🎯 Usage

### Main Menu Options

- **1. List servers** - View all configured servers
- **2. Add new server** - Add a new server configuration  
- **3. Edit server** - Modify existing server settings
- **4. Delete server** - Remove server configurations
- **5. Connect to server** - Start interactive SSH session
- **6. Test connection** - Test connectivity without full session
- **7. Export/Import config** - Backup and restore configurations
- **0. Exit** - Close the application

### Adding Your First Server

1. Choose option `2` from the main menu
2. Enter server details:
   ```
   Server name: production-web
   Hostname/IP: 192.168.1.100
   Username: deploy
   Port (default 22): 22
   Description: Production web server
   Authentication method (1=password, 2=key file): 2
   Path to private key file: ~/.ssh/id_rsa
   ```

3. Connect using option `5`

## 🔐 Authentication Methods

### Password Authentication
- Simple username/password authentication
- Passwords are never stored (requested at connection time)
- Secure input with hidden password entry

### SSH Key Authentication  
- Support for RSA, ECDSA, and Ed25519 keys
- Automatic key file validation
- Proper key permission checking
- Works with `~/.ssh/id_rsa`, `~/.ssh/id_ecdsa`, etc.

## 📖 Documentation

- [**User Guide**](SSH_Terminal_README.md) - Detailed usage instructions
- [**Troubleshooting Guide**](SSH_Terminal_Troubleshooting.md) - Solutions for common issues
- [**API Documentation**](docs/) - Code documentation (coming soon)

## 🛠️ Technical Details

### Built With
- **Python 3.9+** - Core language
- **Paramiko 3.4.0** - SSH client library (fixed version to avoid public_blob issues)
- **Cryptography** - Security and encryption
- **Threading** - Concurrent I/O handling
- **Termios/TTY** - Terminal control

### Architecture
```
ssh_terminal.py              # Main application
├── SSHTerminalEmulator      # Core application class
├── ServerConfig            # Server configuration management
├── Colors                  # Terminal color utilities
└── Authentication handling # SSH connection management

ssh_terminal.sh             # Launch script with dependency management
```

## 🔧 Configuration

Server configurations are stored in `~/.ssh_terminal_config.json`:

```json
{
  "servers": [
    {
      "name": "production-web",
      "host": "192.168.1.100", 
      "username": "deploy",
      "port": 22,
      "key_file": "/Users/username/.ssh/id_rsa",
      "description": "Production web server"
    }
  ]
}
```

## 🐛 Troubleshooting

### Common Issues

1. **`public_blob` Error** ✅ FIXED
   - Resolved by using paramiko 3.4.0 and disabling SSH agent
   - See [Troubleshooting Guide](SSH_Terminal_Troubleshooting.md) for details

2. **Connection Refused**
   - Check hostname/IP and port
   - Verify SSH service is running on target server
   - Ensure firewall allows SSH connections

3. **Authentication Failed**
   - Verify username and credentials
   - Check SSH key permissions (`chmod 600 ~/.ssh/id_rsa`)
   - Ensure user exists on target server

For more issues, see the [complete troubleshooting guide](SSH_Terminal_Troubleshooting.md).

## 🚦 Testing

The application includes built-in connection testing:

```bash
# Test the application loads correctly
python3 -c "from ssh_terminal import SSHTerminalEmulator; print('✅ Import successful')"

# Test connection to a server
# Use option 6 in the main menu
```

## 🤝 Contributing

Contributions are welcome! Here's how to get started:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Setup

```bash
git clone https://github.com/[YOUR_USERNAME]/ssh-terminal-emulator.git
cd ssh-terminal-emulator
pip3 install -r requirements.txt  # Coming soon
python3 ssh_terminal.py
```

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Paramiko](https://www.paramiko.org/) - SSH client library for Python
- [Cryptography](https://cryptography.io/) - Cryptographic recipes and primitives
- Python community for excellent terminal handling libraries

## 📊 Project Stats

- **Language**: Python
- **Lines of Code**: ~800+
- **Features**: 7 main features
- **Dependencies**: 2 main (paramiko, cryptography)
- **Platform Support**: macOS, Linux, WSL

## 🔮 Roadmap

- [ ] Windows native support
- [ ] SFTP file transfer capabilities
- [ ] Session recording and playback
- [ ] Multi-tab interface
- [ ] SSH tunneling support
- [ ] Configuration sync across devices
- [ ] Plugin system for extensions

## 📬 Support

- **Issues**: [GitHub Issues](https://github.com/[YOUR_USERNAME]/ssh-terminal-emulator/issues)
- **Discussions**: [GitHub Discussions](https://github.com/[YOUR_USERNAME]/ssh-terminal-emulator/discussions)
- **Documentation**: [Project Wiki](https://github.com/[YOUR_USERNAME]/ssh-terminal-emulator/wiki)

---

**Made with ❤️ for the terminal community**

⭐ **Star this repository if you find it useful!**
