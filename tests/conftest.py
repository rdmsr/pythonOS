import pytest
import tempfile
import os
from pathlib import Path
from unittest.mock import MagicMock


@pytest.fixture
def temp_dir():
    """Create a temporary directory for test files."""
    with tempfile.TemporaryDirectory() as tmp_dir:
        yield Path(tmp_dir)


@pytest.fixture
def temp_file():
    """Create a temporary file for tests."""
    with tempfile.NamedTemporaryFile(mode='w', delete=False) as tmp_file:
        yield Path(tmp_file.name)
    os.unlink(tmp_file.name)


@pytest.fixture
def mock_vga_memory():
    """Mock VGA memory operations for OS kernel tests."""
    return MagicMock()


@pytest.fixture
def mock_builtin_write_mem():
    """Mock the __builtin_write_mem function."""
    return MagicMock()


@pytest.fixture
def sample_vga_colors():
    """Provide sample VGA color constants."""
    return {
        'GREEN': 0x2,
        'WHITE': 0x7,
        'RED': 0x4,
        'BLUE': 0x1
    }


@pytest.fixture
def sample_test_string():
    """Provide a sample test string for OS testing."""
    return "Hello Test World!"


@pytest.fixture
def mock_os_system(mocker):
    """Mock os.system calls to prevent actual system execution."""
    return mocker.patch('os.system')


@pytest.fixture
def mock_file_operations(mocker):
    """Mock file operations for build script testing."""
    return {
        'exists': mocker.patch('os.path.exists'),
        'makedirs': mocker.patch('os.makedirs')
    }