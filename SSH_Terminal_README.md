# SSH Terminal Emulator

A comprehensive terminal-based SSH client for managing and connecting to remote servers with an intuitive interface.

## Features

- 🚀 **Easy Server Management**: Add, edit, delete, and organize your SSH servers
- 🔐 **Multiple Authentication Methods**: Support for password and SSH key authentication
- 🖥️ **Interactive Shell Sessions**: Full terminal emulation with real-time interaction
- 📁 **Configuration Management**: Save/load server configurations, export/import settings
- 🎨 **Colored Interface**: Beautiful terminal UI with color-coded output
- 🔧 **Connection Testing**: Test connections before attempting to connect
- ⚡ **Quick Access**: Fast server selection and connection

## Installation

The application is ready to run! All dependencies are already installed.

### Prerequisites (Already Met)

- Python 3.9+ ✅
- paramiko library 3.4.0 ✅ (fixed version to avoid public_blob errors)
- cryptography library ✅

## Usage

### Quick Start

1. **Launch the application:**
   ```bash
   python3 ssh_terminal.py
   # OR
   ./ssh_terminal.sh
   ```

2. **Add your first server:**
   - Choose option `2` from the main menu
   - Enter server details (name, hostname, username, port)
   - Choose authentication method (password or SSH key)

3. **Connect to your server:**
   - Choose option `5` from the main menu
   - Select your server
   - Enter credentials when prompted

### Main Menu Options

- **1. List servers** - View all configured servers
- **2. Add new server** - Add a new server configuration
- **3. Edit server** - Modify existing server settings
- **4. Delete server** - Remove server configurations
- **5. Connect to server** - Start interactive SSH session
- **6. Test connection** - Test connectivity without full session
- **7. Export/Import config** - Backup and restore configurations
- **0. Exit** - Close the application

### Authentication Methods

#### Password Authentication
Simply select option `1` when adding a server. You'll be prompted for the password when connecting.

#### SSH Key Authentication
1. Select option `2` when adding a server
2. Provide the path to your private key file (e.g., `~/.ssh/id_rsa`)
3. The key will be used automatically when connecting

### Interactive Shell Features

When connected to a server:
- **Full terminal emulation** with command history and editing
- **Real-time output** display
- **Keyboard shortcuts** work as expected
- **Ctrl+C** to disconnect and return to menu
- **Terminal resizing** support

### Configuration Storage

- Server configurations are stored in `~/.ssh_terminal_config.json`
- Passwords are never saved to disk for security
- SSH key paths are stored and validated on connection

## Example Usage

### Adding a Server with SSH Key

```
Server name: production-web
Hostname/IP: 192.168.1.100
Username: deploy
Port (default 22): 22
Description (optional): Production web server
Authentication method (1=password, 2=key file): 2
Path to private key file: ~/.ssh/id_rsa
```

### Adding a Server with Password

```
Server name: development
Hostname/IP: dev.company.com
Username: developer
Port (default 22): 2222
Description (optional): Development environment
Authentication method (1=password, 2=key file): 1
```

## Security Features

- **No password storage**: Passwords are requested at connection time
- **SSH host key verification**: Automatic host key management
- **Secure key handling**: Private keys are loaded securely
- **Connection timeouts**: Prevents hanging connections

## Troubleshooting

### Common Issues

1. **Connection refused**
   - Verify the hostname/IP and port
   - Check if SSH service is running on the target server
   - Ensure firewall allows SSH connections

2. **Authentication failed**
   - Verify username and password/key file
   - Check SSH key permissions (should be 600)
   - Ensure the user exists on the target server

3. **Key file not found**
   - Use full path to key file (e.g., `/Users/username/.ssh/id_rsa`)
   - Verify file permissions and ownership

4. **Terminal display issues**
   - Ensure your terminal supports the required features
   - Try using a different terminal emulator if issues persist

### SSH Key Setup

If you don't have SSH keys set up:

```bash
# Generate a new SSH key pair
ssh-keygen -t rsa -b 4096 -C "your_email@example.com"

# Copy public key to server
ssh-copy-id username@hostname

# Test the connection
ssh username@hostname
```

## File Structure

```
ssh_terminal.py                    # Main application
ssh_terminal.sh                    # Launch script
SSH_Terminal_README.md             # This documentation
SSH_Terminal_Troubleshooting.md    # Detailed troubleshooting guide
~/.ssh_terminal_config.json        # Server configurations (auto-created)
```

## Advanced Features

### Bulk Operations
- Export all server configurations to share or backup
- Import configurations from JSON files
- Batch server management

### Connection Testing
- Quick connectivity tests without full sessions
- Performance metrics (connection time)
- Error diagnostics

## Support

For issues or feature requests:
1. Check the troubleshooting section
2. Verify your SSH setup works with standard `ssh` command
3. Ensure all dependencies are properly installed

## Security Notes

- Always use SSH keys when possible for better security
- Regularly rotate SSH keys and passwords
- Monitor SSH access logs on your servers
- Use non-standard SSH ports when appropriate
- Keep the application and dependencies updated

---

**Happy SSH-ing!** 🚀
