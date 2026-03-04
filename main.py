#!/usr/bin/env python3
"""Accord - Personal Finance CLI System Entry Point"""

import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from cli import cli

if __name__ == '__main__':
    cli()