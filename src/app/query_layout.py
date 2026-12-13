"""Lays a gold query over indented lines for reading. Used by the questions page and the static web build."""
import re

SQL_BREAKS = r"select|from|(?:(?:left|right|full|inner|cross) )?join|where|group by|having|order by|limit|union(?: all)?"
SPARQL_BREAKS = r"select|where|filter|bind|optional|values|minus|group by|having|order by|limit|union"


def layout(query, breaks):
    """The same query over indented lines, for reading: only spaces and line breaks change."""
    tokens = re.findall(rf"""'[^']*'|"[^"]*"|\b(?:{breaks})\b|[(){{}};]|\s+|[^\s'"(){{}};]+""", query, re.I)
    text, blocks = "", []  # one entry per open bracket: does it indent? ({ and sub-select brackets do)

    def newline():
        nonlocal text
        text = text.rstrip(" ")
        if text and not text.endswith("\n"):
            text += "\n"
        text += "  " * sum(blocks)

    for i, token in enumerate(tokens):
        if token.isspace():
            if "\n" in token:
                newline()
            elif not text.endswith((" ", "\n")):
                text += " "
        elif token in "({":
            following = next((t for t in tokens[i + 1:] if not t.isspace()), "")
            blocks.append(token == "{" or following.lower() == "select")
            text += token
            if blocks[-1]:
                newline()
        elif token in ")}":
            if blocks.pop():
                newline()
            text += token
        else:
            if re.fullmatch(breaks, token, re.I) and (not blocks or blocks[-1]):
                newline()
            text += token
            if token in (".", ";"):
                newline()
    return text
