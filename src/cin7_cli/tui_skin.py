"""Terminal palette and skippable public wordmark."""

from textual import events
from textual.app import ComposeResult
from textual.screen import ModalScreen
from textual.theme import Theme
from textual.widgets import Static

CORE = Theme(name="cin7-core", primary="#2f7ff0", secondary="#18b0a8",
             accent="#2f7ff0", foreground="#1d2633", background="#f3f5f8",
             panel="#1c2b41", surface="#e7edf4", error="#e5484d",
             success="#2fa36b", dark=False)

WORDMARK = """   ┌─┐┬┌┐┌ ══╗   ┌─┐┌─┐┬─┐┌─┐
   │  ││││   ║   │  │ │├┬┘├┤
   └─┘┴┘└┘   ╩   └─┘└─┘┴└─└─┘   cli · tui · mcp"""


class WordmarkSplash(ModalScreen):
    """Fade the public wordmark in and return focus to the operation browser."""

    DEFAULT_CSS = """
    WordmarkSplash { align: center middle; background: $background; }
    #wordmark { width: auto; height: auto; color: $primary; }
    """

    def compose(self) -> ComposeResult:
        yield Static(WORDMARK, id="wordmark")

    def on_mount(self) -> None:
        logo = self.query_one("#wordmark")
        logo.styles.opacity = 0
        logo.styles.animate("opacity", 1, duration=0.75)
        self.set_timer(0.75, self.finish)

    def finish(self) -> None:
        self.dismiss()

    def on_key(self, event: events.Key) -> None:
        event.stop()
        event.prevent_default()
        self.dismiss()
