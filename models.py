from datetime import datetime, date
from pydantic import BaseModel, Field


class StockData(BaseModel):
    symbol: str
    date: date
    open: float = Field(gt=0)
    high: float = Field(gt=0)
    low: float = Field(gt=0)
    close: float = Field(gt=0)
    volume: int = Field(ge=0)
    daily_change_percentage: float
    extraction_timestamp: datetime