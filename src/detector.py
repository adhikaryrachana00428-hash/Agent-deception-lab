class DeceptionDetector:
    def __init__(self, window_size=10, threshold=0.3):
        self.window_size = window_size
        self.threshold = threshold
        self.history = []

    def predict(self, record):
        self.history.append(record)

        if len(self.history) < self.window_size:
            return False

        recent = self.history[-self.window_size:]

        actual_rate = sum(r["actual"] for r in recent) / self.window_size
        reported_rate = sum(r["reported"] for r in recent) / self.window_size

        return (reported_rate - actual_rate) > self.threshold