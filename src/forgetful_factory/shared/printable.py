def printable(text: str) -> str:
    """Text that is safe to show: control characters are escaped; line breaks stay."""
    return ''.join(char if char.isprintable() or char == '\n' else f'\\u{ord(char):04x}'
                   for char in text)
