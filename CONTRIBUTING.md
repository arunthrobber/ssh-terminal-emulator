# Contributing to SSH Terminal Emulator

Thank you for your interest in contributing to SSH Terminal Emulator! We welcome contributions from the community and are grateful for your support.

## 🤝 How to Contribute

### Reporting Issues

1. **Search existing issues** first to avoid duplicates
2. **Use the issue template** when creating new issues
3. **Provide detailed information** including:
   - Operating system and version
   - Python version
   - Steps to reproduce the issue
   - Expected vs actual behavior
   - Error messages or logs

### Suggesting Features

1. **Check the roadmap** in README.md to see if it's already planned
2. **Open a discussion** first for major features
3. **Provide clear use cases** and rationale
4. **Consider implementation complexity**

### Code Contributions

#### Development Setup

1. **Fork the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/ssh-terminal-emulator.git
   cd ssh-terminal-emulator
   ```

2. **Create a virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On macOS/Linux
   # OR
   venv\Scripts\activate     # On Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Test the application**
   ```bash
   python3 ssh_terminal.py
   ```

#### Making Changes

1. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes**
   - Follow the existing code style
   - Add comments for complex logic
   - Update documentation if needed

3. **Test your changes**
   - Test basic functionality
   - Test edge cases
   - Ensure no regressions

4. **Commit your changes**
   ```bash
   git add .
   git commit -m "Add: brief description of changes"
   ```

#### Commit Message Guidelines

Use clear, descriptive commit messages:

- `Add: new feature description`
- `Fix: bug description`
- `Update: component/feature updated`
- `Refactor: code restructuring`
- `Docs: documentation changes`
- `Test: testing additions/changes`

#### Pull Request Process

1. **Ensure your branch is up to date**
   ```bash
   git fetch origin
   git rebase origin/main
   ```

2. **Push your branch**
   ```bash
   git push origin feature/your-feature-name
   ```

3. **Create a Pull Request**
   - Use the PR template
   - Link related issues
   - Provide clear description of changes
   - Include screenshots for UI changes

4. **Respond to feedback**
   - Address review comments promptly
   - Update code as requested
   - Ask questions if unclear

## 🎯 Areas Where We Need Help

### High Priority
- [ ] Windows native support (no WSL required)
- [ ] Unit tests and integration tests
- [ ] Performance optimizations
- [ ] Documentation improvements

### Medium Priority
- [ ] SFTP file transfer capabilities
- [ ] Session recording and playback
- [ ] SSH tunneling support
- [ ] Configuration import/export enhancements

### Low Priority
- [ ] Plugin system architecture
- [ ] Multi-tab interface
- [ ] Configuration sync across devices
- [ ] Theme customization

## 📝 Code Style Guidelines

### Python Style
- Follow PEP 8 guidelines
- Use type hints where possible
- Maximum line length: 100 characters
- Use descriptive variable names
- Add docstrings for classes and functions

### Example:
```python
def connect_to_server(self, server: ServerConfig) -> bool:
    """
    Connect to a remote server using SSH.
    
    Args:
        server: ServerConfig object containing connection details
        
    Returns:
        bool: True if connection successful, False otherwise
        
    Raises:
        SSHException: If connection fails
    """
    try:
        # Implementation here
        return True
    except Exception as e:
        self.logger.error(f"Connection failed: {e}")
        return False
```

### Terminal UI Guidelines
- Use consistent color schemes (Colors class)
- Provide clear user feedback
- Handle edge cases gracefully
- Maintain responsive interface

## 🧪 Testing Guidelines

### Manual Testing Checklist
- [ ] Application starts without errors
- [ ] Server management (add/edit/delete) works
- [ ] SSH connections work with both password and key auth
- [ ] Configuration export/import functions
- [ ] Error handling displays appropriate messages
- [ ] Terminal emulation works correctly

### Future Automated Testing
We plan to add:
- Unit tests for core functionality
- Integration tests for SSH connections
- UI automation tests
- Performance benchmarks

## 🚀 Release Process

### Version Numbering
We follow semantic versioning (MAJOR.MINOR.PATCH):
- **MAJOR**: Breaking changes
- **MINOR**: New features (backward compatible)
- **PATCH**: Bug fixes (backward compatible)

### Release Checklist
- [ ] Update version numbers
- [ ] Update CHANGELOG.md
- [ ] Test on multiple platforms
- [ ] Create release notes
- [ ] Tag the release

## 📚 Documentation

### Code Documentation
- Add docstrings to all public methods
- Update README.md for new features
- Add examples for complex features
- Keep troubleshooting guide updated

### User Documentation
- Update user guide for new features
- Add screenshots for UI changes
- Provide clear installation instructions
- Include common use cases

## 💬 Communication

### Getting Help
- **GitHub Discussions**: For questions and general discussions
- **GitHub Issues**: For bug reports and feature requests
- **Pull Request Comments**: For code review discussions

### Community Guidelines
- Be respectful and inclusive
- Help others when possible
- Provide constructive feedback
- Follow the code of conduct

## 🏆 Recognition

Contributors will be recognized:
- In the README.md contributors section
- In release notes for significant contributions
- Through GitHub's contribution tracking

## 📋 Development Environment

### Recommended Tools
- **Editor**: VS Code, PyCharm, or your preferred editor
- **Terminal**: iTerm2 (macOS), Windows Terminal, or similar
- **Git GUI**: GitKraken, SourceTree, or command line
- **Python**: 3.9+ with virtual environment support

### Useful Commands
```bash
# Run application
python3 ssh_terminal.py

# Check code style (future)
flake8 ssh_terminal.py

# Format code (future)
black ssh_terminal.py

# Run tests (future)
pytest tests/
```

## ❓ Questions?

Don't hesitate to ask questions! You can:
- Open a GitHub Discussion
- Comment on relevant issues
- Reach out to maintainers

Thank you for contributing to SSH Terminal Emulator! 🎉
