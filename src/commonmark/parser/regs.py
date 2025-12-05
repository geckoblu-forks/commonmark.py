import re

from commonmark import common

reHtmlBlockOpen = [
    re.compile(r"."),  # dummy for 0
    re.compile(r"^<(?:script|pre|style)(?:\s|>|$)", re.IGNORECASE),
    re.compile(r"^<!--"),
    re.compile(r"^<[?]"),
    re.compile(r"^<![A-Z]"),
    re.compile(r"^<!\[CDATA\["),
    re.compile(
        r"^<[/]?(?:address|article|aside|base|basefont|blockquote|body|"
        r"caption|center|col|colgroup|dd|details|dialog|dir|div|dl|dt|"
        r"fieldset|figcaption|figure|footer|form|frame|frameset|h1|head|"
        r"header|hr|html|iframe|legend|li|link|main|menu|menuitem|"
        r"nav|noframes|ol|optgroup|option|p|param|section|source|title|"
        r"summary|table|tbody|td|tfoot|th|thead|title|tr|track|ul)"
        r"(?:\s|[/]?[>]|$)",
        re.IGNORECASE,
    ),
    re.compile("^(?:" + common.OPENTAG + "|" + common.CLOSETAG + ")\\s*$", re.IGNORECASE),
]
reHtmlBlockClose = [
    re.compile(r"."),  # dummy for 0
    re.compile(r"<\/(?:script|pre|style)>", re.IGNORECASE),
    re.compile(r"-->"),
    re.compile(r"\?>"),
    re.compile(r">"),
    re.compile(r"\]\]>"),
]
reThematicBreak = re.compile(r"^(?:(?:\*[ \t]*){3,}|(?:_[ \t]*){3,}|(?:-[ \t]*){3,})[ \t]*$")
reMaybeSpecial = re.compile(r"^[#`~*+_=<>0-9-]")
reNonSpace = re.compile(r"[^ \t\f\v\r\n]")
reBulletListMarker = re.compile(r"^[*+-]")
reOrderedListMarker = re.compile(r"^(\d{1,9})([.)])")
reATXHeadingMarker = re.compile(r"^#{1,6}(?:[ \t]+|$)")
reCodeFence = re.compile(r"^`{3,}(?!.*`)|^~{3,}")
reClosingCodeFence = re.compile(r"^(?:`{3,}|~{3,})(?= *$)")
reSetextHeadingLine = re.compile(r"^(?:=+|-+)[ \t]*$")
reLineEnding = re.compile(r"\r\n|\n|\r")
