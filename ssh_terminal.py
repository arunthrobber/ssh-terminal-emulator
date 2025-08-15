#!/usr/bin/env python3
"""
SSH Terminal Emulator
A terminal-based SSH client for managing and connecting to remote servers.
"""

import os
import sys
import json
import getpass
import threading
import select
import termios
import tty
import signal
import time
from typing import Dict, List, Optional, Any
import paramiko
from paramiko import SSHClient, AutoAddPolicy

class Colors:
    """Terminal color codes for better UI"""
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    END = '\033[0m'

class ServerConfig:
    """Server configuration class"""
    def __init__(self, name: str, host: str, username: str, port: int = 22, 
                 key_file: str = None, password: str = None, description: str = ""):
        self.name = name
        self.host = host
        self.username = username
        self.port = port
        self.key_file = key_file
        self.password = password
        self.description = description
    
    def to_dict(self) -> Dict:
        return {
            'name': self.name,
            'host': self.host,
            'username': self.username,
            'port': self.port,
            'key_file': self.key_file,
            'description': self.description
            # Note: We don't save passwords to file for security
        }
    
    @classmethod
    def from_dict(cls, data: Dict):
        return cls(
            name=data.get('name', ''),
            host=data.get('host', ''),
            username=data.get('username', ''),
            port=data.get('port', 22),
            key_file=data.get('key_file'),
            description=data.get('description', '')
        )

class SSHTerminalEmulator:
    """Main SSH Terminal Emulator class"""
    
    def __init__(self):
        self.config_file = os.path.expanduser('~/.ssh_terminal_config.json')
        self.servers: Dict[str, ServerConfig] = {}
        self.current_connection: Optional[SSHClient] = None
        self.current_shell = None
        self.running = False
        
        # Load saved server configurations
        self.load_config()
        
        # Set up signal handling
        signal.signal(signal.SIGINT, self.signal_handler)
        signal.signal(signal.SIGTERM, self.signal_handler)
    
    def signal_handler(self, signum, frame):
        """Handle interrupt signals gracefully"""
        print(f"\n{Colors.WARNING}Received signal {signum}. Closing connections...{Colors.END}")
        self.cleanup()
        sys.exit(0)
    
    def cleanup(self):
        """Clean up resources"""
        if self.current_shell:
            self.current_shell.close()
        if self.current_connection:
            self.current_connection.close()
    
    def load_config(self):
        """Load server configurations from file"""
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, 'r') as f:
                    data = json.load(f)
                    for server_data in data.get('servers', []):
                        server = ServerConfig.from_dict(server_data)
                        self.servers[server.name] = server
                print(f"{Colors.GREEN}Loaded {len(self.servers)} server configurations{Colors.END}")
            except Exception as e:
                print(f"{Colors.WARNING}Error loading config: {e}{Colors.END}")
    
    def save_config(self):
        """Save server configurations to file"""
        try:
            data = {
                'servers': [server.to_dict() for server in self.servers.values()]
            }
            with open(self.config_file, 'w') as f:
                json.dump(data, f, indent=2)
            print(f"{Colors.GREEN}Configuration saved{Colors.END}")
        except Exception as e:
            print(f"{Colors.FAIL}Error saving config: {e}{Colors.END}")
    
    def print_banner(self):
        """Print application banner"""
        banner = f"""
{Colors.CYAN}{Colors.BOLD}
╔═════════════════════════════════════════════════════╗
║         SSH Terminal Emulator                       ║
║     Manage and connect to servers                   ║
║ Developed and maintained by Arun Yadav              ║
║ reports your bug here: arunyadav14799@gmail.com     ║
╚═════════════════════════════════════════════════════╝
{Colors.END}
        """
        print(banner)
    
    def print_menu(self):
        """Print main menu"""
        menu = f"""
{Colors.HEADER}Main Menu:{Colors.END}
{Colors.BLUE}1.{Colors.END} List servers
{Colors.BLUE}2.{Colors.END} Add new server
{Colors.BLUE}3.{Colors.END} Edit server
{Colors.BLUE}4.{Colors.END} Delete server
{Colors.BLUE}5.{Colors.END} Connect to server
{Colors.BLUE}6.{Colors.END} Test connection
{Colors.BLUE}7.{Colors.END} Export/Import config
{Colors.BLUE}0.{Colors.END} Exit

{Colors.WARNING}Enter your choice:{Colors.END} """
        
        choice = input(menu).strip()
        return choice
    
    def list_servers(self):
        """List all configured servers"""
        if not self.servers:
            print(f"\n{Colors.WARNING}No servers configured yet.{Colors.END}")
            return
        
        print(f"\n{Colors.HEADER}Configured Servers:{Colors.END}")
        print("-" * 70)
        print(f"{'Name':<15} {'Host':<20} {'User':<15} {'Port':<6} {'Description':<15}")
        print("-" * 70)
        
        for server in self.servers.values():
            key_indicator = "🔑" if server.key_file else "🔐"
            description = server.description[:12] + "..." if len(server.description) > 15 else server.description
            print(f"{server.name:<15} {server.host:<20} {server.username:<15} {server.port:<6} {key_indicator} {description}")
        
        print()
    
    def add_server(self):
        """Add a new server configuration"""
        print(f"\n{Colors.HEADER}Add New Server:{Colors.END}")
        
        name = input("Server name: ").strip()
        if not name:
            print(f"{Colors.FAIL}Server name cannot be empty{Colors.END}")
            return
        
        if name in self.servers:
            print(f"{Colors.FAIL}Server with this name already exists{Colors.END}")
            return
        
        host = input("Hostname/IP: ").strip()
        if not host:
            print(f"{Colors.FAIL}Hostname cannot be empty{Colors.END}")
            return
        
        username = input("Username: ").strip()
        if not username:
            print(f"{Colors.FAIL}Username cannot be empty{Colors.END}")
            return
        
        port_str = input("Port (default 22): ").strip()
        port = 22
        if port_str:
            try:
                port = int(port_str)
            except ValueError:
                print(f"{Colors.WARNING}Invalid port, using default 22{Colors.END}")
        
        description = input("Description (optional): ").strip()
        
        # Ask for authentication method
        auth_method = input("Authentication method (1=password, 2=key file): ").strip()
        key_file = None
        
        if auth_method == "2":
            key_file = input("Path to private key file: ").strip()
            if key_file:
                key_file = os.path.expanduser(key_file)
                if not os.path.exists(key_file):
                    print(f"{Colors.WARNING}Key file not found, but saving configuration anyway{Colors.END}")
        
        server = ServerConfig(name, host, username, port, key_file, None, description)
        self.servers[name] = server
        self.save_config()
        print(f"{Colors.GREEN}Server '{name}' added successfully{Colors.END}")
    
    def edit_server(self):
        """Edit an existing server configuration"""
        if not self.servers:
            print(f"\n{Colors.WARNING}No servers configured yet.{Colors.END}")
            return
        
        self.list_servers()
        name = input(f"\n{Colors.HEADER}Enter server name to edit:{Colors.END} ").strip()
        
        if name not in self.servers:
            print(f"{Colors.FAIL}Server '{name}' not found{Colors.END}")
            return
        
        server = self.servers[name]
        print(f"\n{Colors.HEADER}Editing server '{name}':{Colors.END}")
        print(f"Current values shown in brackets. Press Enter to keep current value.")
        
        # Edit each field
        new_host = input(f"Hostname/IP [{server.host}]: ").strip()
        if new_host:
            server.host = new_host
        
        new_username = input(f"Username [{server.username}]: ").strip()
        if new_username:
            server.username = new_username
        
        new_port = input(f"Port [{server.port}]: ").strip()
        if new_port:
            try:
                server.port = int(new_port)
            except ValueError:
                print(f"{Colors.WARNING}Invalid port, keeping current value{Colors.END}")
        
        new_description = input(f"Description [{server.description}]: ").strip()
        if new_description:
            server.description = new_description
        
        # Key file
        current_key = server.key_file or "None"
        new_key = input(f"Key file path [{current_key}]: ").strip()
        if new_key.lower() == "none":
            server.key_file = None
        elif new_key:
            server.key_file = os.path.expanduser(new_key)
        
        self.save_config()
        print(f"{Colors.GREEN}Server '{name}' updated successfully{Colors.END}")
    
    def delete_server(self):
        """Delete a server configuration"""
        if not self.servers:
            print(f"\n{Colors.WARNING}No servers configured yet.{Colors.END}")
            return
        
        self.list_servers()
        name = input(f"\n{Colors.HEADER}Enter server name to delete:{Colors.END} ").strip()
        
        if name not in self.servers:
            print(f"{Colors.FAIL}Server '{name}' not found{Colors.END}")
            return
        
        confirm = input(f"Are you sure you want to delete '{name}'? (y/N): ").strip().lower()
        if confirm == 'y':
            del self.servers[name]
            self.save_config()
            print(f"{Colors.GREEN}Server '{name}' deleted successfully{Colors.END}")
        else:
            print("Delete cancelled")
    
    def test_connection(self):
        """Test connection to a server"""
        if not self.servers:
            print(f"\n{Colors.WARNING}No servers configured yet.{Colors.END}")
            return
        
        self.list_servers()
        name = input(f"\n{Colors.HEADER}Enter server name to test:{Colors.END} ").strip()
        
        if name not in self.servers:
            print(f"{Colors.FAIL}Server '{name}' not found{Colors.END}")
            return
        
        server = self.servers[name]
        print(f"\n{Colors.CYAN}Testing connection to {server.name}...{Colors.END}")
        
        try:
            client = SSHClient()
            client.set_missing_host_key_policy(AutoAddPolicy())
            
            # Disable SSH agent to avoid public_blob issues
            client._agent = None
            
            # Prepare authentication
            connect_kwargs = {
                'hostname': server.host,
                'port': server.port,
                'username': server.username,
                'timeout': 10,
                'allow_agent': False,  # Disable SSH agent
                'look_for_keys': False  # Don't automatically look for keys
            }
            
            if server.key_file:
                try:
                    # Expand path and check if file exists
                    key_path = os.path.expanduser(server.key_file)
                    if not os.path.exists(key_path):
                        print(f"{Colors.FAIL}Key file not found: {key_path}{Colors.END}")
                        return
                    
                    connect_kwargs['key_filename'] = key_path
                    connect_kwargs['look_for_keys'] = True  # Re-enable for specific key
                    print(f"Using key file: {key_path}")
                except Exception as e:
                    print(f"{Colors.WARNING}Key file error: {e}{Colors.END}")
                    return
            else:
                password = getpass.getpass("Password: ")
                connect_kwargs['password'] = password
            
            # Connect
            start_time = time.time()
            client.connect(**connect_kwargs)
            connect_time = time.time() - start_time
            
            # Test command execution
            stdin, stdout, stderr = client.exec_command('echo "Connection test successful" && uptime')
            output = stdout.read().decode().strip()
            error = stderr.read().decode().strip()
            
            print(f"{Colors.GREEN}✓ Connection successful!{Colors.END}")
            print(f"Connection time: {connect_time:.2f}s")
            if output:
                print(f"Remote response:\n{output}")
            if error:
                print(f"Errors: {error}")
            
            client.close()
            
        except paramiko.AuthenticationException as e:
            print(f"{Colors.FAIL}✗ Authentication failed: {e}{Colors.END}")
            print(f"{Colors.WARNING}Please check your username/password or SSH key{Colors.END}")
        except paramiko.SSHException as e:
            print(f"{Colors.FAIL}✗ SSH connection failed: {e}{Colors.END}")
        except Exception as e:
            print(f"{Colors.FAIL}✗ Connection failed: {e}{Colors.END}")
            # Print more detailed error info for debugging
            import traceback
            print(f"{Colors.WARNING}Debug info: {traceback.format_exc()}{Colors.END}")
    
    def connect_to_server(self):
        """Connect to a server and start interactive session"""
        if not self.servers:
            print(f"\n{Colors.WARNING}No servers configured yet.{Colors.END}")
            return
        
        self.list_servers()
        name = input(f"\n{Colors.HEADER}Enter server name to connect:{Colors.END} ").strip()
        
        if name not in self.servers:
            print(f"{Colors.FAIL}Server '{name}' not found{Colors.END}")
            return
        
        server = self.servers[name]
        print(f"\n{Colors.CYAN}Connecting to {server.name} ({server.host})...{Colors.END}")
        
        try:
            client = SSHClient()
            client.set_missing_host_key_policy(AutoAddPolicy())
            
            # Disable SSH agent to avoid public_blob issues
            client._agent = None
            
            # Prepare authentication
            connect_kwargs = {
                'hostname': server.host,
                'port': server.port,
                'username': server.username,
                'timeout': 30,
                'allow_agent': False,  # Disable SSH agent
                'look_for_keys': False  # Don't automatically look for keys
            }
            
            if server.key_file:
                # Expand path and check if file exists
                key_path = os.path.expanduser(server.key_file)
                if not os.path.exists(key_path):
                    print(f"{Colors.FAIL}Key file not found: {key_path}{Colors.END}")
                    return
                
                connect_kwargs['key_filename'] = key_path
                connect_kwargs['look_for_keys'] = True  # Re-enable for specific key
                print(f"Using key file: {key_path}")
            else:
                password = getpass.getpass("Password: ")
                connect_kwargs['password'] = password
            
            # Connect
            client.connect(**connect_kwargs)
            print(f"{Colors.GREEN}Connected successfully!{Colors.END}")
            print(f"{Colors.WARNING}Starting interactive session... (Use Ctrl+C to disconnect){Colors.END}")
            
            # Start interactive shell
            self.start_interactive_shell(client, server)
            
        except paramiko.AuthenticationException as e:
            print(f"{Colors.FAIL}Authentication failed: {e}{Colors.END}")
            print(f"{Colors.WARNING}Please check your username/password or SSH key{Colors.END}")
        except paramiko.SSHException as e:
            print(f"{Colors.FAIL}SSH connection failed: {e}{Colors.END}")
        except Exception as e:
            print(f"{Colors.FAIL}Connection failed: {e}{Colors.END}")
    
    def start_interactive_shell(self, client: SSHClient, server: ServerConfig):
        """Start interactive shell session"""
        try:
            # Create shell channel
            shell = client.invoke_shell()
            self.current_connection = client
            self.current_shell = shell
            
            # Set terminal size
            shell.resize_pty(width=120, height=30)
            
            print(f"\n{Colors.GREEN}=== Interactive session started with {server.name} ==={Colors.END}")
            print(f"{Colors.WARNING}Press Ctrl+C to disconnect{Colors.END}\n")
            
            # Save original terminal settings
            old_settings = termios.tcgetattr(sys.stdin)
            
            try:
                # Set raw mode
                tty.setraw(sys.stdin.fileno())
                
                self.running = True
                
                # Start threads for input/output handling
                input_thread = threading.Thread(target=self.handle_input, args=(shell,))
                output_thread = threading.Thread(target=self.handle_output, args=(shell,))
                
                input_thread.daemon = True
                output_thread.daemon = True
                
                input_thread.start()
                output_thread.start()
                
                # Wait for threads or interrupt
                while self.running:
                    time.sleep(0.1)
                    if not shell.active:
                        break
                
            except KeyboardInterrupt:
                print(f"\n{Colors.WARNING}Disconnecting...{Colors.END}")
            finally:
                # Restore terminal settings
                termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old_settings)
                self.running = False
                shell.close()
                client.close()
                print(f"\n{Colors.GREEN}Session ended.{Colors.END}")
        
        except Exception as e:
            print(f"{Colors.FAIL}Shell session error: {e}{Colors.END}")
    
    def handle_input(self, shell):
        """Handle user input and send to remote shell"""
        try:
            while self.running and shell.active:
                if select.select([sys.stdin], [], [], 0.1)[0]:
                    char = sys.stdin.read(1)
                    if char:
                        shell.send(char.encode())
        except:
            self.running = False
    
    def handle_output(self, shell):
        """Handle output from remote shell and display"""
        try:
            while self.running and shell.active:
                if shell.recv_ready():
                    data = shell.recv(1024)
                    if data:
                        sys.stdout.write(data.decode('utf-8', errors='ignore'))
                        sys.stdout.flush()
                    else:
                        break
                time.sleep(0.01)
        except:
            self.running = False
    
    def export_import_config(self):
        """Export or import server configurations"""
        print(f"\n{Colors.HEADER}Export/Import Configuration:{Colors.END}")
        print("1. Export configuration to file")
        print("2. Import configuration from file")
        choice = input("Enter choice (1-2): ").strip()
        
        if choice == "1":
            filename = input("Export filename (default: ssh_servers.json): ").strip()
            if not filename:
                filename = "ssh_servers.json"
            
            try:
                data = {
                    'servers': [server.to_dict() for server in self.servers.values()],
                    'exported_at': time.ctime()
                }
                with open(filename, 'w') as f:
                    json.dump(data, f, indent=2)
                print(f"{Colors.GREEN}Configuration exported to {filename}{Colors.END}")
            except Exception as e:
                print(f"{Colors.FAIL}Export failed: {e}{Colors.END}")
        
        elif choice == "2":
            filename = input("Import filename: ").strip()
            if not filename or not os.path.exists(filename):
                print(f"{Colors.FAIL}File not found{Colors.END}")
                return
            
            try:
                with open(filename, 'r') as f:
                    data = json.load(f)
                
                imported_count = 0
                for server_data in data.get('servers', []):
                    server = ServerConfig.from_dict(server_data)
                    if server.name in self.servers:
                        overwrite = input(f"Server '{server.name}' exists. Overwrite? (y/N): ").strip().lower()
                        if overwrite != 'y':
                            continue
                    
                    self.servers[server.name] = server
                    imported_count += 1
                
                self.save_config()
                print(f"{Colors.GREEN}Imported {imported_count} servers{Colors.END}")
            
            except Exception as e:
                print(f"{Colors.FAIL}Import failed: {e}{Colors.END}")
    
    def run(self):
        """Main application loop"""
        self.print_banner()
        
        while True:
            try:
                choice = self.print_menu()
                
                if choice == "0":
                    print(f"\n{Colors.CYAN}Thank you for using SSH Terminal Emulator!{Colors.END}")
                    break
                elif choice == "1":
                    self.list_servers()
                elif choice == "2":
                    self.add_server()
                elif choice == "3":
                    self.edit_server()
                elif choice == "4":
                    self.delete_server()
                elif choice == "5":
                    self.connect_to_server()
                elif choice == "6":
                    self.test_connection()
                elif choice == "7":
                    self.export_import_config()
                else:
                    print(f"{Colors.WARNING}Invalid choice. Please try again.{Colors.END}")
                
                if choice != "0":
                    input(f"\n{Colors.CYAN}Press Enter to continue...{Colors.END}")
                    print("\n" + "="*50)
            
            except KeyboardInterrupt:
                print(f"\n{Colors.WARNING}Interrupted by user{Colors.END}")
                break
            except Exception as e:
                print(f"{Colors.FAIL}An error occurred: {e}{Colors.END}")
                input(f"{Colors.CYAN}Press Enter to continue...{Colors.END}")
        
        self.cleanup()

def main():
    """Main entry point"""
    try:
        app = SSHTerminalEmulator()
        app.run()
    except Exception as e:
        print(f"Fatal error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
