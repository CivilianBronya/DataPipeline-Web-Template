class DataDispatcher:
    def __init__(self, collectors: list):
        self.collectors = collectors

    def dispatch(self) -> list:
        data = []
        for collector in self.collectors:
            data.extend(collector.collect())
        return data
