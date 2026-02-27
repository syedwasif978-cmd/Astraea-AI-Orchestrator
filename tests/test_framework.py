import pytest
import sys
import os

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), '../src'))

from astraea_ai import AstraeaFramework

def test_framework_initialization():
    """Test that the AstraeaFramework can be initialized correctly."""
    framework = AstraeaFramework(db_type='local')
    assert framework is not None
    assert framework.db is not None

def test_function_registration_interface():
    """Test that the registration interface methods exist."""
    framework = AstraeaFramework(db_type='local')
    assert hasattr(framework, 'register_function')
    assert hasattr(framework, 'execute_function')
