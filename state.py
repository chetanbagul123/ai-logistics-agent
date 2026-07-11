from typing import TypedDict, List


class LogisticsState(TypedDict):
    model: str

    shipment_id: str
    carrier: str
    destination: str
    delay_hours: int

    plan: str

    alternatives: List[dict]

    risk_report: str

    recommendation: str

    notification: str

    trajectory: List[dict]