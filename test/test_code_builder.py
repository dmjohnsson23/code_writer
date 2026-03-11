from code_writer import CodeSection, CodeBlock, Line, TextBlock
from .util import *

def test_basic_line(writer_4space_120):
    Line('test').build(writer_4space_120)

    assert writer_content(writer_4space_120) == "test\n"

def test_compound_line(writer_4space_120):
    Line(['this ','is',' a test']).build(writer_4space_120)

    assert writer_content(writer_4space_120) == "this is a test\n"


def test_text_block(writer_4space_120):
    TextBlock("this\nis\nmany\nlines").build(writer_4space_120)
    
    assert writer_content(writer_4space_120) == "this\nis\nmany\nlines\n"


def test_text_block_prefixed(writer_4space_120):
    TextBlock("this\nis\nmany\nlines", prefix='# ').build(writer_4space_120)
    
    assert writer_content(writer_4space_120) == "# this\n# is\n# many\n# lines\n"

def test_reindented_text_block(writer_4space_120):
    TextBlock("    this\n    is\n    many\n    lines", reindent=True).build(writer_4space_120)
    
    assert writer_content(writer_4space_120) == "this\nis\nmany\nlines\n"


def test_wrapped_text_block(writer_4space_60):
    TextBlock("This is long enough to get broken into two lines when it wraps.", word_wrap=True).build(writer_4space_60)
    
    assert writer_content(writer_4space_60) == "This is long enough to get broken into two lines when it\nwraps.\n"


def test_wrapped_prefixed_text_block(writer_4space_60):
    TextBlock("This is long enough to get broken into two lines when it wraps.", word_wrap=True, prefix='# ').build(writer_4space_60)
    
    assert writer_content(writer_4space_60) == "# This is long enough to get broken into two lines when it\n# wraps.\n"


def test_rewrapped_text_block(writer_4space_60):
    TextBlock("""
        This one is already wrapped, but we want to re-do that wrapping.
        This line is short.
        But this line is not quite so short. Shall they merge?

        And this line is always a new paragraph.
        """,
        word_wrap=True,
        reindent=True,
    ).build(writer_4space_60)

    assert writer_content(writer_4space_60) == "This one is already wrapped, but we want to re-do that\nwrapping. This line is short. But this line is not quite so\nshort. Shall they merge?\n\nAnd this line is always a new paragraph.\n"


def test_rewrapped_prefixed_text_block(writer_4space_60):
    TextBlock("""
        This one is already wrapped, but we want to re-do that wrapping.
        This line is short.
        But this line is not quite so short. Shall they merge?

        And this line is always a new paragraph.
        """,
        word_wrap=True,
        reindent=True,
        prefix='# '
    ).build(writer_4space_60)

    assert writer_content(writer_4space_60) == "# This one is already wrapped, but we want to re-do that\n# wrapping. This line is short. But this line is not quite\n# so short. Shall they merge?\n# \n# And this line is always a new paragraph.\n"
