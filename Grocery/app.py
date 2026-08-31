# """
# An App to show the current time.
# """

from datetime import datetime
from zoneinfo import ZoneInfo

from textual.app import App, ComposeResult
from textual.containers import Vertical
from textual.widgets import Digits, Static


class MultiClock(App):

    CSS = """
    Screen {
        align: center middle;
    }

    Vertical {
        align: center middle;
        width: auto;
    }

    Digits {
        color: cyan;
        text-style: bold;
        padding: 1 2;
    }

    .title {
        text-style: bold;
        color: yellow;
        padding: 1 2;
    }
    """

    def compose(self) -> ComposeResult:
        yield Vertical(
            Static("Local Time", classes="title"),
            Digits("", id="local"),

        )

    def on_ready(self) -> None:
        self.update_clocks()
        self.set_interval(1, self.update_clocks)

    def update_clocks(self) -> None:
        # Local
        local = datetime.now().strftime("%H:%M:%S")
        self.query_one("#local", Digits).update(local)

        # # UTC
        # utc = datetime.now(ZoneInfo("UTC")).strftime("%H:%M:%S")
        # self.query_one("#utc", Digits).update(utc)

        # # India
        # india = datetime.now(ZoneInfo("Asia/Kolkata")).strftime("%H:%M:%S")
        # self.query_one("#india", Digits).update(india)


if __name__ == "__main__":
    time = MultiClock()


# my_list = ["foo", "bar"]
# from rich import inspect,console,print
# inspect(my_list,methods=True)
# print("[bold red]Smiley: [/bold red]:smiley: :vampire: :pile_of_poo: :thumbs_up: :raccoon: :cat: :dog: :angry:")