from core.models import ProcessedData
from processors.base import BaseProcessor


class MainProcessor(BaseProcessor):
    def process(self, data):
        return [
            ProcessedData(
                source=item.source,
                result={"value": item.payload["value"] * 2}
            )
            for item in data
        ]
