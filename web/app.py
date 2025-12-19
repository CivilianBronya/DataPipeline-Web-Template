from fastapi import FastAPI
from dispatcher.dispatcher import DataDispatcher
from collectors.source_a import SourceACollector
from collectors.source_b import SourceBCollector
from processors.processor_main import MainProcessor
from core.models import ProcessedData

app = FastAPI(title="D212Template")

# 组件初始化
dispatcher = DataDispatcher([
    SourceACollector(),
    SourceBCollector()
])
processor = MainProcessor()


@app.get("/")
def health():
    return {"status": "ok"}


@app.get("/data")
def get_data():
    raw_data = dispatcher.dispatch()
    processed = processor.process(raw_data)

    # 显式序列化
    return [
        {
            "source": item.source,
            "result": item.result
        }
        for item in processed
    ]
