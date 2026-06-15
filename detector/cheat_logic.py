class CheatLogic:
    def __init__(self):
        self.counter = 0

    def check(self, yolo_results, direction):
        if direction in ["LEFT", "RIGHT"]:
            self.counter += 1
        else:
            self.counter = max(0, self.counter - 1)

        return self.counter > 20
