import pytest
from code_writer import CodeWriter
from io import StringIO

@pytest.fixture
def writer_4space_120():
    return CodeWriter(StringIO())

@pytest.fixture
def writer_4space_60():
    return CodeWriter(StringIO(), max_line_width=60)