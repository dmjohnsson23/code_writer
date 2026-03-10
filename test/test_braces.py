from code_writer import Braces

def test_from_braces():
    arg = Braces()
    braces = Braces.of(arg)

    assert arg is braces


def test_from_none():
    braces = Braces.of(None)

    assert braces.opening == '{'
    assert braces.closing == '}'
    assert braces.clause_separator == ''
    assert braces.alt_closing_clause_separator is None


def test_from_string_2():
    braces = Braces.of('()')

    assert braces.opening == '('
    assert braces.closing == ')'
    assert braces.clause_separator == ''
    assert braces.alt_closing_clause_separator is None


def test_from_string_3():
    braces = Braces.of('()\n')

    assert braces.opening == '('
    assert braces.closing == ')'
    assert braces.clause_separator == '\n'
    assert braces.alt_closing_clause_separator is None


def test_from_string_4():
    braces = Braces.of('()\n ')

    assert braces.opening == '('
    assert braces.closing == ')'
    assert braces.clause_separator == '\n'
    assert braces.alt_closing_clause_separator == ' '


def test_from_args_2():
    braces = Braces.of('(',')')

    assert braces.opening == '('
    assert braces.closing == ')'
    assert braces.clause_separator == ''
    assert braces.alt_closing_clause_separator is None


def test_from_args_3():
    braces = Braces.of('(',')','\n')

    assert braces.opening == '('
    assert braces.closing == ')'
    assert braces.clause_separator == '\n'
    assert braces.alt_closing_clause_separator is None


def test_from_args_4():
    braces = Braces.of('(',')','\n',' ')

    assert braces.opening == '('
    assert braces.closing == ')'
    assert braces.clause_separator == '\n'
    assert braces.alt_closing_clause_separator == ' '


def test_from_tuple_2():
    braces = Braces.of(('(',')'))

    assert braces.opening == '('
    assert braces.closing == ')'
    assert braces.clause_separator == ''
    assert braces.alt_closing_clause_separator is None


def test_from_tuple_3():
    braces = Braces.of(('(',')','\n'))

    assert braces.opening == '('
    assert braces.closing == ')'
    assert braces.clause_separator == '\n'
    assert braces.alt_closing_clause_separator is None