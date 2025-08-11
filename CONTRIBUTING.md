# Contributing to RAG Pipeline

We love your input! We want to make contributing to this RAG pipeline as easy and transparent as possible, whether it's:

- Reporting a bug
- Discussing the current state of the code
- Submitting a fix
- Proposing new features
- Becoming a maintainer

## Development Process

We use GitHub to host code, to track issues and feature requests, as well as accept pull requests.

## Pull Requests

1. Fork the repo and create your branch from `main`.
2. If you've added code that should be tested, add tests.
3. If you've changed APIs, update the documentation.
4. Ensure the test suite passes.
5. Make sure your code lints.
6. Issue that pull request!

## Development Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/rag-pipeline-haystack.git
   cd rag-pipeline-haystack
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv env
   source env/bin/activate  # On Windows: env\Scripts\activate
   ```

3. **Install development dependencies**
   ```bash
   pip install -e ".[dev]"
   ```

4. **Set up environment variables**
   ```bash
   cp .env.template .env
   # Edit .env with your API keys
   ```

## Code Style

We use Black for code formatting and Flake8 for linting.

```bash
# Format code
black .

# Check linting
flake8 .
```

## Testing

Run the test suite with:

```bash
pytest
```

## Any contributions you make will be under the MIT Software License

In short, when you submit code changes, your submissions are understood to be under the same [MIT License](http://choosealicense.com/licenses/mit/) that covers the project. Feel free to contact the maintainers if that's a concern.

## Report bugs using GitHub's [issue tracker](https://github.com/your-username/rag-pipeline-haystack/issues)

We use GitHub issues to track public bugs. Report a bug by [opening a new issue](https://github.com/your-username/rag-pipeline-haystack/issues/new).

## Write bug reports with detail, background, and sample code

**Great Bug Reports** tend to have:

- A quick summary and/or background
- Steps to reproduce
  - Be specific!
  - Give sample code if you can
- What you expected would happen
- What actually happens
- Notes (possibly including why you think this might be happening, or stuff you tried that didn't work)

## Feature Requests

We welcome feature requests! Please provide:

- A clear description of the feature
- Why you think it would be useful
- Any implementation ideas you might have

## Areas for Contribution

- **Documentation**: Improve README, add examples, write tutorials
- **Testing**: Add unit tests, integration tests, performance tests
- **Features**: New document types, different vector databases, improved UI
- **Performance**: Optimization, caching, better error handling
- **Examples**: More use cases, different domains, advanced configurations

## Questions?

Feel free to open an issue with the `question` label or reach out to the maintainers.

Thank you for contributing! 🎉
