from core.models import RawData
from collectors.base import BaseCollector


class SourceACollector(BaseCollector):
    def collect(self):
        return [
            RawData(
                source="A",
                payload={"value": 10}
            )
        ]
