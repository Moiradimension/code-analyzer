#!/usr/bin/env python3
"""
Code Analyzer - A simple tool to analyze Python code complexity.
"""

import ast
import sys
import click
from pathlib import Path
from typing import Dict, List, Any


class CodeAnalyzer:
    """Analyzes Python code using AST."""
    
    def __init__(self, code: str, filename: str = "<string>"):
        self.code = code
        self.filename = filename
        self.tree = None
        self.metrics = {}
        
    def parse(self):
        """Parse the code into AST."""
        try:
            self.tree = ast.parse(self.code, filename=self.filename)
            return True
        except SyntaxError as e:
            print(f"Syntax error in {self.filename}: {e}")
            return False
    
    def analyze(self) -> Dict[str, Any]:
        """Analyze the code and return metrics."""
        if not self.parse():
            return {}
        
        self.metrics = {
            "filename": self.filename,
            "lines_of_code": self._count_lines(),
            "functions": self._count_functions(),
            "classes": self._count_classes(),
            "complexity": self._calculate_complexity(),
            "comments": self._count_comments(),
        }
        
        return self.metrics
    
    def _count_lines(self) -> int:
        """Count lines of code (excluding empty lines)."""
        lines = self.code.split('\n')
        non_empty = [line for line in lines if line.strip()]
        return len(non_empty)
    
    def _count_functions(self) -> int:
        """Count number of function definitions."""
        return len([node for node in ast.walk(self.tree) 
                   if isinstance(node, ast.FunctionDef)])
    
    def _count_classes(self) -> int:
        """Count number of class definitions."""
        return len([node for node in ast.walk(self.tree) 
                   if isinstance(node, ast.ClassDef)])
    
    def _calculate_complexity(self) -> int:
        """Calculate simplified cyclomatic complexity."""
        complexity = 1  # Base complexity
        
        for node in ast.walk(self.tree):
            if isinstance(node, (ast.If, ast.While, ast.For, ast.ExceptHandler)):
                complexity += 1
            elif isinstance(node, ast.BoolOp):
                complexity += len(node.values) - 1
        
        return complexity
    
    def _count_comments(self) -> int:
        """Count number of comments."""
        lines = self.code.split('\n')
        comments = [line for line in lines if line.strip().startswith('#')]
        return len(comments)


def analyze_file(filepath: str, detailed: bool = False) -> Dict[str, Any]:
    """Analyze a single Python file."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            code = f.read()
        
        analyzer = CodeAnalyzer(code, filepath)
        metrics = analyzer.analyze()
        
        if detailed:
            metrics["detailed"] = {
                "code_lines": code.split('\n'),
                "ast_nodes": len(list(ast.walk(analyzer.tree))) if analyzer.tree else 0
            }
        
        return metrics
    except Exception as e:
        return {"error": str(e), "filename": filepath}


def analyze_directory(dirpath: str) -> List[Dict[str, Any]]:
    """Analyze all Python files in a directory."""
    results = []
    path = Path(dirpath)
    
    if not path.exists():
        return [{"error": f"Directory {dirpath} does not exist"}]
    
    for py_file in path.rglob("*.py"):
        result = analyze_file(str(py_file))
        results.append(result)
    
    return results


@click.group()
def cli():
    """Code Analyzer - Analyze Python code complexity."""
    pass


@cli.command()
@click.argument('filepath')
@click.option('--detailed', is_flag=True, help='Show detailed analysis')
def analyze(filepath, detailed):
    """Analyze a single Python file."""
    result = analyze_file(filepath, detailed)
    
    if "error" in result:
        click.echo(f"Error: {result['error']}")
        return
    
    click.echo(f"Analysis of {result['filename']}:")
    click.echo(f"  Lines of code: {result['lines_of_code']}")
    click.echo(f"  Functions: {result['functions']}")
    click.echo(f"  Classes: {result['classes']}")
    click.echo(f"  Complexity: {result['complexity']}")
    click.echo(f"  Comments: {result['comments']}")
    
    if detailed and "detailed" in result:
        click.echo(f"  AST nodes: {result['detailed']['ast_nodes']}")


@cli.command('analyze-dir')
@click.argument('dirpath')
def analyze_dir(dirpath):
    """Analyze all Python files in a directory."""
    results = analyze_directory(dirpath)
    
    if not results:
        click.echo("No Python files found.")
        return
    
    click.echo(f"Found {len(results)} Python files:")
    
    total_loc = 0
    total_functions = 0
    total_classes = 0
    
    for result in results:
        if "error" in result:
            click.echo(f"  Error in {result['filename']}: {result['error']}")
            continue
        
        click.echo(f"  {result['filename']}: {result['lines_of_code']} LOC, "
                  f"{result['functions']} functions, {result['classes']} classes")
        
        total_loc += result['lines_of_code']
        total_functions += result['functions']
        total_classes += result['classes']
    
    click.echo(f"\nTotal:")
    click.echo(f"  Lines of code: {total_loc}")
    click.echo(f"  Functions: {total_functions}")
    click.echo(f"  Classes: {total_classes}")


if __name__ == '__main__':
    cli()