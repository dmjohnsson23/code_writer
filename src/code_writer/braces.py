from dataclasses import dataclass
from typing import Optional

@dataclass(frozen=True)
class Braces:
    opening: str = '{'
    closing: str = '}'
    clause_separator: str = ''
    alt_closing_clause_separator: Optional[str] = None

    @staticmethod
    def of(*args)->'Braces':
        """
        Create a new Braces object from a variety of arguments.

        Accepts:
            * Nothing: return default `Braces()`
            * `None`: return default `Braces()`
            * An existing `Braces` object: return that same object unchanged
            * Two to four strings: calls the main constructor
            * A list or tuple of two to four strings: unpacks and calls the main constructor
            * One string with two to four characters: unpacks into individual characters and calls the main constructor

        """
        # TODO we could probably refactor this method to use functools.singledispatchmethod and it would be cleaner
        if not args:
            return Braces()
        if len(args) == 1:
            if isinstance(args[0], Braces):
                return args[0]
            elif args[0] is None:
                return Braces()
            elif isinstance(args[0], (tuple,list)):
                args = args[0]
            elif isinstance(args[0], str) and 1 < len(args[0]) <= 4:
                args = tuple(args[0])
        return Braces(*args)
    
    def make_header(self, header:Optional[str]):
        if header:
            return f"{header}{self.clause_separator}{self.opening}"
        else:
            return self.opening
    
    def make_footer(self, footer:Optional[str]):
        if footer:
            if self.alt_closing_clause_separator is None:
                return f"{self.closing}{self.clause_separator}{footer}"
            else:
                return f"{self.closing}{self.alt_closing_clause_separator}{footer}"
        else:
            return self.closing
        
