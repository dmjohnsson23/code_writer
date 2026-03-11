from typing import List, Dict, Union, Optional, Tuple
from .braces import Braces
from .code_writer import CodeWriter
from abc import abstractmethod, ABC

class CodeBuilder(ABC):
    """
    Generic interface for anything that can be used to generate code.
    """

    default_namespace:str = 'default'

    @abstractmethod
    def build(self, writer:CodeWriter):
        """
        Write the code represented by this builder to the writer.
        """
        ...


class CodeSection(CodeBuilder):
    """
    The most generic Code Builder. Used for entire files, or non-structural sections within a file.

    May contain named members.
    """
    _code: List[CodeBuilder]
    _members: Dict[Tuple[str,str],CodeBuilder]

    def __init__(self):
        self._code = []
        self._members = {}
    
    def append(self, member:CodeBuilder, name:Optional[Union[Tuple[str,str],str]]=None, namespace:Optional[str]=None):
        """
        Add a member (a sub-builder) to the code builder. May optionally be named for programmatic access later.
        """
        self._code.append(member)
        if name is not None:
            if isinstance(name, str):
                name = (namespace or self.default_namespace, name)
            self._members[name] = member
        return self

    def append_line(self, contents:Optional[Union[str,List[str]]]=None, name:Optional[Union[Tuple[str,str],str]]=None, namespace:Optional[str]=None):
        """
        Shorthand for `append(Line(...))`.
        """
        return self.append(Line(contents), name, namespace)
    
    def append_text_block(self, text:str, name:Optional[Union[Tuple[str,str],str]]=None, namespace:Optional[str]=None, word_wrap:bool=False, reindent:bool=True, prefix:Optional[str]=None):
        """
        Shorthand for `append(TextBlock(...))`.
        """
        return self.append(TextBlock(text, word_wrap, reindent, prefix), name, namespace)
    
    def make_code_block(self, name:Optional[Union[Tuple[str,str],str]]=None, namespace:Optional[str]=None, header:Optional[str]=None, footer:Optional[str]=None, braces=None, indented:Union[bool,str]=True):
        """
        Make a new empty code block with the given options, returning it.
        """
        block = CodeBlock(header, footer, braces, indented)
        self.append(block, name, namespace)
        return block
    
    def make_code_section(self, name:Optional[Union[Tuple[str,str],str]]=None, namespace:Optional[str]=None):
        """
        Make a new empty code section, returning it.
        """
        section = CodeSection()
        self.append(section, name, namespace)
        return section
    
    def get(self, name:Union[Tuple[str,str],str], namespace:Optional[str]=None)->CodeBuilder:
        """
        Retrieve a previously-added named member.
        """
        if name is not None:
            if isinstance(name, str):
                name = (namespace or self.default_namespace, name)
        return self._members[name]

    def build(self, writer:CodeWriter):
        for item in self._code:
            if isinstance(item, str):
                writer.write_line(item)
            else: item.build(writer)


class CodeBlock(CodeSection):
    """
    A nested block of code, such as a class or function body. 
    
    Usually bracketed, and the contents are usually indented.

    May contain named members.
    """
    header: Optional[str]
    footer: Optional[str]
    braces: Optional[Braces]
    indented: Union[bool,str]

    def __init__(self, header:Optional[str]=None, footer:Optional[str]=None, braces=None, indented:Union[bool,str]=True):
        self.header = header
        self.footer = footer
        self.braces = None if braces is None else Braces.of(braces)
        self.indented = indented

    def build(self, writer:CodeWriter):
        if self.braces is None:
            block_man = writer.generic_block(self.header, self.footer, self.indented)
        else:
            block_man = writer.brace_block(self.header, self.footer, self.braces, self.indented)
        with block_man:
            super().build(writer)


class TextBlock(CodeBuilder):
    """
    A block of text all indented at the same level, such as the body of a comment or docstring.
    
    Optionally wrapped, prefixed, and/or reindented.

    May not contain members.
    """
    text: str
    word_wrap: bool
    reindent: bool
    prefix: Optional[str]

    def __init__(self, text:str, word_wrap:bool=False, reindent:bool=True, prefix:Optional[str]=None):
        self.text = text
        self.word_wrap = word_wrap
        self.reindent = reindent
        self.prefix = prefix
    
    def build(self, writer: CodeWriter):
        if self.word_wrap and self.reindent:
            writer.write_rewrapped_block(self.text, self.prefix or '')
        elif self.word_wrap:
            writer.write_wrapped_block(self.text, self.prefix or '')
        elif self.reindent:
            writer.write_reindented_block(self.text, self.prefix or '')
        else:
            writer.write_block(self.text, self.prefix or '')


class Line(CodeBuilder):
    """
    A line which contains multiple sub-parts
    """
    _parts: List[str]

    def __init__(self, contents:Optional[Union[str,List[str]]]=None):
        if contents is None:
            self._parts = []
        elif isinstance(contents, str):
            self._parts = [contents]
        else:
            self._parts = contents
    
    def append(self, part:str):
        self._parts.append(part)
    
    def build(self, writer: CodeWriter):
        with writer.line() as line:
            for part in self._parts:
                line.write(part)
