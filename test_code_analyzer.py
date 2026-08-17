#!/usr/bin/env python3
"""
Simple tests for code_analyzer.py
"""

import tempfile
import os
from pathlib import Path


def test_analyze_simple_code():
    """Test analyzing simple Python code."""
    print("Testing code analysis...")
    
    # Create a temporary Python file
    test_code = '''
def hello():
    """Say hello."""
    print("Hello, World!")

def add(a, b):
    """Add two numbers."""
    return a + b

class Calculator:
    """A simple calculator."""
    
    def multiply(self, a, b):
        """Multiply two numbers."""
        return a * b
'''
    
    with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
        f.write(test_code)
        temp_file = f.name
    
    try:
        # Import and test
        from code_analyzer import analyze_file
        
        result = analyze_file(temp_file)
        
        # Basic assertions
        # Note: The analyzer counts both standalone functions and class methods
        assert result['functions'] == 3, f"Expected 3 functions (including class method), got {result['functions']}"
        assert result['classes'] == 1, f"Expected 1 class, got {result['classes']}"
        assert result['lines_of_code'] > 0, "Lines of code should be greater than 0"
        
        print("[OK] Code analysis test passed")
        
    finally:
        # Cleanup
        os.unlink(temp_file)


def test_analyze_complexity():
    """Test complexity calculation."""
    print("Testing complexity calculation...")
    
    # Create code with some complexity
    test_code = '''
def complex_function(x):
    if x > 0:
        for i in range(x):
            if i % 2 == 0:
                print(i)
    elif x < 0:
        while x < 0:
            x += 1
    return x
'''
    
    with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
        f.write(test_code)
        temp_file = f.name
    
    try:
        from code_analyzer import analyze_file
        
        result = analyze_file(temp_file)
        
        # Complexity should be > 1 due to if/for/while
        assert result['complexity'] > 1, f"Expected complexity > 1, got {result['complexity']}"
        
        print("[OK] Complexity calculation test passed")
        
    finally:
        os.unlink(temp_file)


if __name__ == "__main__":
    print("Running code analyzer tests...")
    test_analyze_simple_code()
    test_analyze_complexity()
    print("\nAll tests passed!")