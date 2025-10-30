# Contributing to Agentic Football Blog

Thank you for your interest in contributing to the Agentic Football Blog project!

## How to Contribute

### Reporting Bugs

If you find a bug, please open an issue with:

- Clear description of the bug
- Steps to reproduce
- Expected behavior
- Actual behavior
- Environment details (OS, Python version, etc.)
- Relevant logs or error messages

### Suggesting Features

Feature suggestions are welcome! Please:

- Check existing issues first
- Provide clear use case
- Explain expected functionality
- Consider implementation impact

### Pull Requests

1. **Fork the repository**

2. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make your changes**
   - Follow existing code style
   - Add tests if applicable
   - Update documentation

4. **Test your changes**
   ```bash
   python manage.py test
   python manage.py check
   ```

5. **Commit your changes**
   ```bash
   git commit -m "Add: description of your changes"
   ```

6. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```

7. **Open a Pull Request**
   - Describe your changes
   - Reference related issues
   - Wait for review

## Development Guidelines

### Code Style

- Follow PEP 8 for Python code
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Keep functions focused and small

### Project Structure

- Models go in `blog/models.py`
- Business logic goes in `blog/services/`
- Views stay thin, delegate to services
- Use Django best practices

### Commit Messages

Use clear, descriptive commit messages:

- `Add: new feature description`
- `Fix: bug description`
- `Update: what was updated`
- `Refactor: what was refactored`
- `Docs: documentation changes`

### Testing

- Write tests for new features
- Ensure existing tests pass
- Test both success and failure cases

## Areas for Contribution

### High Priority

- Integration with real football data APIs
- Enhanced article quality and variety
- Performance optimizations
- Additional deployment platforms
- Monitoring and alerting

### Medium Priority

- UI/UX improvements
- Additional article types
- SEO optimization
- Social media integration
- RSS feeds

### Documentation

- Tutorials and guides
- API documentation
- Video walkthroughs
- Translation to other languages

## Questions?

If you have questions:

- Check existing documentation
- Search closed issues
- Open a new issue with your question

## Code of Conduct

- Be respectful and inclusive
- Provide constructive feedback
- Focus on the code, not the person
- Help create a welcoming environment

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

## Thank You!

Every contribution helps make this project better. Thank you for your time and effort!
