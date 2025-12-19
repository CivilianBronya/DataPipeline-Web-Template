from dataclasses import dataclass
from typing import Any, Dict


@dataclass
class RawData:
    source: str
    payload: Dict[str, Any]


@dataclass
class ProcessedData:
    source: str
    result: Dict[str, Any]
