# COMP 340 - Lexer
# Student: [Ryan McGonagle]

TOKENS = {
    '+': 'PLUS',
    '-': 'MINUS',
    '*': 'MULTI',
    '/': 'DIVISION',
    '(': 'LPAREN',
    ')': 'RPAREN',
}


def tokenize(srcCode):
    """Convert source text into (value, token_type) pairs."""
    tokSeq = []
    i = 0

    while i < len(srcCode):
        ch = srcCode[i]

        if ch.isspace():
            i += 1
        elif ch.isdigit():
            start = i
            while i < len(srcCode) and srcCode[i].isdigit():
                i += 1
            tokSeq.append((srcCode[start:i], 'NUMBER'))
        elif ch in TOKENS:
            tokSeq.append((ch, TOKENS[ch]))
            i += 1
        else:
            raise ValueError(f"Unexpected character: {ch!r}")

    return tokSeq
