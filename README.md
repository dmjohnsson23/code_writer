# Code Writer

This is a library used to build code generation tools. (Not the AI kind.)

The library is language-agnostic, operating on generic principles such as lines, blocks, indentation, and so forth 
rather than trying to build a full syntax tree in the target language. However, it would be possible to build more
language-aware features on top of what already exists.

There are two main options for building code: `CodeWriter` and `CodeBuilder`. `CodeWriter` is used for sequential code 
generation--that is, cases where your programs logic flow mirrors the structure of the generated code, building it 
line-by-line.

If you find yourself needing to construct the program "out of order" in memory though, that's where `CodeBuilder` comes 
into play. It allows dividing code into named sections which can be expanded gradually, and the entire code builder 
tree or individual sections can be passed around though different code paths to gradually build up the complete tree.
This is useful for more advanced use cases.