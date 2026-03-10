from code_writer import CodeWriter
from .util import *

def test_write_line(writer_4space_120):
    writer_4space_120.write_line('test')

    assert writer_content(writer_4space_120) == "test\n"


def test_indent(writer_4space_120):
    writer_4space_120.indent()
    writer_4space_120.write_line('test')

    assert writer_4space_120.current_indentation == "    "
    assert writer_content(writer_4space_120) == "    test\n"


def test_unindent(writer_4space_120):
    writer_4space_120.indent()
    writer_4space_120.write_line('test')
    writer_4space_120.unindent()
    writer_4space_120.write_line('it')

    assert writer_4space_120.current_indentation == ""
    assert writer_content(writer_4space_120) == "    test\nit\n"


def test_write_block(writer_4space_120):
    writer_4space_120.write_block("this\nis\nmany\nlines")
    
    assert writer_content(writer_4space_120) == "this\nis\nmany\nlines\n"


def test_write_block_prefixed(writer_4space_120):
    writer_4space_120.write_block("this\nis\nmany\nlines", '# ')
    
    assert writer_content(writer_4space_120) == "# this\n# is\n# many\n# lines\n"


def test_write_block_indented(writer_4space_120):
    writer_4space_120.indent()
    writer_4space_120.write_block("this\nis\nmany\nlines")
    
    assert writer_content(writer_4space_120) == "    this\n    is\n    many\n    lines\n"


def test_write_block_indented_prefixed(writer_4space_120):
    writer_4space_120.indent()
    writer_4space_120.write_block("this\nis\nmany\nlines", "# ")
    
    assert writer_content(writer_4space_120) == "    # this\n    # is\n    # many\n    # lines\n"


def test_write_reindented_block(writer_4space_120):
    writer_4space_120.write_reindented_block("    this\n    is\n    many\n    lines")
    
    assert writer_content(writer_4space_120) == "this\nis\nmany\nlines\n"


def test_write_wrapped_block(writer_4space_60):
    writer_4space_60.write_wrapped_block("This is long enough to get broken into two lines when it wraps.")
    
    assert writer_content(writer_4space_60) == "This is long enough to get broken into two lines when it\nwraps.\n"


def test_write_wrapped_block_prefixed(writer_4space_60):
    writer_4space_60.write_wrapped_block("This is long enough to get broken into two lines when it wraps.", '# ')
    
    assert writer_content(writer_4space_60) == "# This is long enough to get broken into two lines when it\n# wraps.\n"


def test_write_wrapped_block_indented(writer_4space_60):
    writer_4space_60.indent()
    writer_4space_60.indent()
    writer_4space_60.write_wrapped_block("This is long enough to get broken into two lines when it wraps.")
    
    assert writer_content(writer_4space_60) == "        This is long enough to get broken into two lines\n        when it wraps.\n"


def test_write_wrapped_block_indented_prefixed(writer_4space_60):
    writer_4space_60.indent()
    writer_4space_60.indent()
    writer_4space_60.write_wrapped_block("This is long enough to get broken into two lines when it wraps.", '# ')
    
    assert writer_content(writer_4space_60) == "        # This is long enough to get broken into two lines\n        # when it wraps.\n"


def test_write_rewrapped_block(writer_4space_60):
    writer_4space_60.write_rewrapped_block("""
        This one is already wrapped, but we want to re-do that wrapping.
        This line is short.
        But this line is not quite so short. Shall they merge?

        And this line is always a new paragraph.
        """
    )

    assert writer_content(writer_4space_60) == "This one is already wrapped, but we want to re-do that\nwrapping. This line is short. But this line is not quite so\nshort. Shall they merge?\n\nAnd this line is always a new paragraph.\n"


def test_write_rewrapped_block_prefixed(writer_4space_60):
    writer_4space_60.write_rewrapped_block("""
        This one is already wrapped, but we want to re-do that wrapping.
        This line is short.
        But this line is not quite so short. Shall they merge?

        And this line is always a new paragraph.
        """,
        '# '
    )

    assert writer_content(writer_4space_60) == "# This one is already wrapped, but we want to re-do that\n# wrapping. This line is short. But this line is not quite\n# so short. Shall they merge?\n# \n# And this line is always a new paragraph.\n"


def test_write_rewrapped_block_indented(writer_4space_60):
    writer_4space_60.indent()
    writer_4space_60.write_rewrapped_block("""
        This one is already wrapped, but we want to re-do that wrapping.
        This line is short.
        But this line is not quite so short. Shall they merge?

        And this line is always a new paragraph.
        """
    )

    assert writer_content(writer_4space_60) == "    This one is already wrapped, but we want to re-do that\n    wrapping. This line is short. But this line is not quite\n    so short. Shall they merge?\n\n    And this line is always a new paragraph.\n"


def test_write_rewrapped_block_indented_prefixed(writer_4space_60):
    writer_4space_60.indent()
    writer_4space_60.write_rewrapped_block("""
        This one is already wrapped, but we want to re-do that wrapping.
        This line is short.
        But this line is not quite so short. Shall they merge?

        And this line is always a new paragraph.
        """,
        '# '
    )

    assert writer_content(writer_4space_60) == "    # This one is already wrapped, but we want to re-do that\n    # wrapping. This line is short. But this line is not\n    # quite so short. Shall they merge?\n    # \n    # And this line is always a new paragraph.\n"


def test_line_context_manager(writer_4space_120):
    with writer_4space_120.line() as line:
        line.write('2')
        line.write('+')
        line.write('2')
    
    assert writer_content(writer_4space_120) == "2+2\n"


def test_line_context_manager_indented(writer_4space_120):
    writer_4space_120.indent()
    with writer_4space_120.line() as line:
        line.write('2')
        line.write('+')
        line.write('2')
    
    assert writer_content(writer_4space_120) == "    2+2\n"


def test_generic_block_context_manager(writer_4space_120):
    with writer_4space_120.generic_block():
        writer_4space_120.write_line('Line 1')
        writer_4space_120.write_line('Line 2')
    
    assert writer_content(writer_4space_120) == "    Line 1\n    Line 2\n"


def test_generic_block_context_manager_with_header(writer_4space_120):
    with writer_4space_120.generic_block("Stuff:"):
        writer_4space_120.write_line('Line 1')
        writer_4space_120.write_line('Line 2')
    
    assert writer_content(writer_4space_120) == "Stuff:\n    Line 1\n    Line 2\n"


def test_generic_block_context_manager_with_header_and_footer(writer_4space_120):
    with writer_4space_120.generic_block("Stuff:", "^-- These are things"):
        writer_4space_120.write_line('Line 1')
        writer_4space_120.write_line('Line 2')
    
    assert writer_content(writer_4space_120) == "Stuff:\n    Line 1\n    Line 2\n^-- These are things\n"


def test_generic_block_context_manager_with_multiline_header_and_footer(writer_4space_120):
    with writer_4space_120.generic_block("Stuff\n{", "}"):
        writer_4space_120.write_line('Line 1')
        writer_4space_120.write_line('Line 2')
    
    assert writer_content(writer_4space_120) == "Stuff\n{\n    Line 1\n    Line 2\n}\n"


def test_generic_block_context_manager_with_header_and_footer_custom_indentation(writer_4space_120):
    with writer_4space_120.generic_block('/*', ' */', ' * '):
        writer_4space_120.write_line('Line 1')
        writer_4space_120.write_line('Line 2')
    
    assert writer_content(writer_4space_120) == "/*\n * Line 1\n * Line 2\n */\n"


def test_brace_block(writer_4space_120):
    with writer_4space_120.brace_block("Stuff"):
        writer_4space_120.write_line('Line 1')
        writer_4space_120.write_line('Line 2')
    
    assert writer_content(writer_4space_120) == "Stuff{\n    Line 1\n    Line 2\n}\n"