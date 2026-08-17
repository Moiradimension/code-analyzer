# Code Analyzer

A simple tool to analyze Python code complexity and provide basic metrics.

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
# Analyze a single file
python code_analyzer.py analyze path/to/file.py

# Analyze all Python files in a directory
python code_analyzer.py analyze-dir path/to/directory

# Get detailed analysis
python code_analyzer.py analyze --detailed path/to/file.py
```

## Metrics Provided

- Lines of code (LOC)
- Number of functions
- Number of classes
- Cyclomatic complexity (simplified)
- Comments ratio

## Features

- Simple AST-based analysis
- No external dependencies (except for optional pretty printing)
- Fast and lightweight
- Can analyze single files or entire directories

## Requirements

- Python 3.6+

## License

MIT