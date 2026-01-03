class EventRegistry:
    def __init__(self):
        self.clicks = {}

    def register_click(self, btn_id, func):
        self.clicks[btn_id] = func

    def get(self, btn_id):
        return self.clicks.get(btn_id)
