from libs.bar_ui import BarUI
from runtime.formatter import format_text

class Executor:
    def __init__(self):
        self.ui = BarUI()
        self.pending_buttons = {}

    def run(self, instructions):
        for ins in instructions:
            t = ins["type"]

            if t == "print":
                print(format_text(ins["text"], ins["format"]))

            elif t == "create_app":
                self.ui.create_app(ins["name"], 400, 300)

            elif t == "edit_app":
                self.ui.root.geometry(f"{ins['w']}x{ins['h']}")
                self.ui.root.title(ins["title"])

            elif t == "button":
                self.pending_buttons[ins["id"]] = ins["name"]

            elif t == "on_click":
                name = self.pending_buttons.get(ins["id"])
                self.ui.add_button(
                    ins["id"],
                    name,
                    lambda t=ins["text"]: print(f"[BAR UI] {t}")
                )

        self.ui.show()
