import mistune
from mistune.plugins.math import math as math_plugin
from mistune.renderers.html import HTMLRenderer
from mistune.util import escape


# Notes saved by Anki store quotes as a plain `"`, so writing `&quot;` makes
# those notes look changed and get rewritten on the next sync.
def _escape(text: str) -> str:
    return escape(text, quote=False)


class AnkiRenderer(HTMLRenderer):
    def text(self, text: str) -> str:
        return _escape(text)

    def codespan(self, text: str) -> str:
        return "<code>" + _escape(text) + "</code>"

    def block_code(self, code: str, info: str | None = None) -> str:
        empty_block = super().block_code("", info)
        return empty_block.replace("</code>", _escape(code) + "</code>", 1)

    def math(self, text: str) -> str:
        return rf"\({text}\)"

    def block_math(self, text: str) -> str:
        return rf"\[{text}\]"


_markdown = mistune.Markdown(renderer=AnkiRenderer(), plugins=[math_plugin])


def render_markdown(text: str) -> str:
    return _markdown(text)
