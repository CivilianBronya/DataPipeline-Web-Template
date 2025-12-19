from core.models import RawData
from collectors.base import BaseCollector


class SourceBCollector(BaseCollector):
    def collect(self):
        return [
            RawData(
                source="B",
                payload={"value": 20}
            )
        ]
