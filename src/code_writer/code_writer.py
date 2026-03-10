from io import TextIOBase
from typing import Optional, Union, List, Literal, Tuple
import textwrap
from .braces import Braces

__all__ = ('CodeWriter',)

class CodeWriter:
    file:TextIOBase
    """The File that output will be written to."""
    default_indent: str
    """The default string that will be used for an indent."""
    max_line_width: int
    """The maximum allowed line width, for methods which are able to perform wrapping."""

    _indentation_stack: List[str]
    _default_braces: Braces

    def __init__(self, file:TextIOBase, *, default_indent="    ", max_line_width=120, default_braces="{}"):
        self.file = file
        self.default_indent = default_indent
        self.max_line_width = max_line_width
        self.default_braces = default_braces
        self._indentation_stack = []
    
    @property
    def default_braces(self):
        return self._default_braces
    
    @default_braces.setter
    def default_braces(self, value):
        self._default_braces = Braces.of(value)

    def indent(self, levels:int=1, indent:Optional[str]=None):
        """
        Indent all future output.
        """
        for _ in range(levels):
            self._indentation_stack.append(self.default_indent if indent is None else indent)
    
    def unindent(self, levels:int=1):
        """
        Unindent all future output.
        """
        for _ in range(levels):
            self._indentation_stack.pop()

    @property
    def current_indentation(self)->str:
        return ''.join(self._indentation_stack)
    
    def write_line(self, line:str=''):
        """
        Write a line, respecting the current indentation.
        """
        if line:
            self.file.write(self.current_indentation)
            self.file.write(line)
        self.file.write("\n")
    
    def write_block(self, block:str, line_prefix:str=''):
        """
        Write an entire block of text, indenting it to the current indentation level.

        This is useful for multi-line comments and similar.

        :param block: The text of the block to write.
        :param line_prefix: An optional prefix to apply to each line.
        """
        self.file.write(textwrap.indent(block.strip("\n"), self.current_indentation + line_prefix))
        self.file.write("\n")
    
    def write_reindented_block(self, block:str, line_prefix:str=''):
        """
        Write an already-indented text block, and replace the block's existing indentation with the 
        writer's current indentation level.

        This is useful for multi-line comments and similar.

        :param block: The text of the block to write.
        :param line_prefix: An optional prefix to apply to each line.
        """
        self.file.write(textwrap.indent(textwrap.dedent(block.strip("\n")), self.current_indentation + line_prefix))
        self.file.write("\n")
    
    def write_wrapped_block(self, block:str, line_prefix:str=''):
        """
        Write a long piece of text, wrapping as needed.

        This is useful for multi-line comments and similar.

        :param block: The text of the block to write.
        :param line_prefix: An optional prefix to apply to each line.

        Example::

            writer.write_line("/*")
            writer.write_wrapped(long_text, line_prefix=" *")
            writer.write_line(" */")
        """
        indentation = self.current_indentation + line_prefix
        for i, paragraph in enumerate(block.splitlines()):
            if i > 0:
                # Write a blank line between paragraphs
                self.write_line(line_prefix)
            self.file.write(textwrap.fill(
                paragraph,
                self.max_line_width, 
                initial_indent=indentation,
                subsequent_indent=indentation,
                break_long_words=False,
                replace_whitespace=False,
                drop_whitespace=True,
            ))
            self.file.write("\n")
    
    def write_rewrapped_block(self, block:str, line_prefix:str=''):
        """
        Write an already-indented and already-wrapped text block, removing the block's existing
        indentation and wrapping and then re-indenting and re-wrapping.

        This is useful for multi-line comments and similar, and allows them to be entered as Python 
        triple-quoted strings.

        :param block: The text of the block to write.
        :param line_prefix: An optional prefix to apply to each line.
        """
        block = textwrap.dedent(block).strip()
        indentation = self.current_indentation + line_prefix
        for i, paragraph in enumerate(block.split("\n\n")):
            if i > 0:
                # Write a blank line between paragraphs
                self.write_line(line_prefix)
            self.file.write(textwrap.fill(
                paragraph, 
                self.max_line_width,
                initial_indent=indentation,
                subsequent_indent=indentation,
                break_long_words=False,
                replace_whitespace=True,
                drop_whitespace=True,
            ))
            self.file.write("\n")
    
    def line(self):
        """
        Context manager for writing a single line composed over multiple statements.

        Example::

            with writer.line() as line:
                line.write("return ")
                line.write(first_thing)
                line.write(" + ")
                line.write(second_thing)
        """
        return _Line(self)
    
    def generic_block(self, header:Optional[str]=None, footer:Optional[str]=None, indented:Union[bool,str]=True):
        """
        Context manager that enables writing an indented code block with an optional header and footer.

        Header and footer both accept multiline statements, allowing indentation styles where the brace appears on a 
        subsequent line.

        :param header: An optional header line that will be written before the block, before indenting.
        :param footer: An optional footer line that will be written after the block, after unindenting.
        :param indented: True to indent the block contents, or a string to specify a custom string to be used for 
            indentation.

        Example::

            with writer.generic_block("def some_func():"):
                writer.write_line("return 2+2")
        """
        return _GenericBlock(self, header, footer, indented)
    
    def indented(self, indented:Union[Literal[True],str]=True):
        """
        Context manager that enables writing an indented code block.

        This is an alias for `generic_block` with no header or footer, but maintaining the option for custom 
        indentation.

        :param indented: True to indent the block contents, or a string to specify a custom string to be used for 
            indentation.

        Example::

            writer.write_line("def some_func():")
            with writer.indented():
                writer.write_line("return 2+2")
        """
        return _GenericBlock(self, None, None, indented)
    
    def brace_block(self, header:Optional[str]=None, footer:Optional[str]=None, braces=None, indented:Union[bool,str]=True):
        """
        Context manager that enables writing an indented code block surrounded by braces.

        This is the same as `generic_block`, but with the automatic addition of braces to the header and footer

        :param header: An optional header line that will be written before the block, before indenting.
        :param footer: An optional footer line that will be written after the block, after unindenting.
        :param indented: True to indent the block contents, or a string to specify a custom string to be used for 
            indentation.
        :param braces: The strings to use for opening and closing braces. May be either a `Braces` object, or anything 
            suitable to pass to `Braces.of`.

        Example::

            with writer.brace_block("public int some_func()"):
                writer.write_line("return 2+2;")
        """
        if braces is None:
            braces = self.default_braces
        else:
            braces = Braces.of(braces)
        return _GenericBlock(self, braces.make_header(header), braces.make_footer(footer), indented)


class _Line:
    writer:CodeWriter

    def __init__(self, writer:CodeWriter):
        self.writer = writer

    def __enter__(self):
        self.writer.file.write(self.writer.current_indentation)
        return self
    
    def __exit__(self, exc_type, exc, tb):
        self.writer.file.write("\n")
    
    def write(self, raw_text:str):
        self.writer.file.write(raw_text)


class _GenericBlock:
    writer:CodeWriter
    header:Optional[str]
    footer:Optional[str]
    indented:Union[bool,str]

    def __init__(self, writer:CodeWriter, header:Optional[str]=None, footer:Optional[str]=None, indented:Union[bool,str]=True):
        self.writer = writer
        self.header = header
        self.footer = footer
        self.indented = indented
    
    def __enter__(self):
        if self.header is not None:
            self.writer.write_block(self.header)
        if self.indented:
            self.writer.indent(indent=None if self.indented is True else self.indented)
    
    def __exit__(self, exc_type, exc, tb):
        if self.indented:
            self.writer.unindent()
        if self.footer is not None:
            self.writer.write_block(self.footer)
