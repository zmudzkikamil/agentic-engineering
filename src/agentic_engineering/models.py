from enum import Enum

from pydantic import BaseModel


class CaseType(str, Enum):
    RETURN = "return"
    COMPLAINT = "complaint"
    OTHER = "other"


class Action(str, Enum):
    SEND_RETURN_LABEL = "send_return_label"
    ASK_FOR_INFO = "ask_for_info"
    OPEN_COMPLAINT = "open_complaint"
    REJECT = "reject"
    REQUEST_REFUND = "request_refund"
    ESCALATE = "escalate"
    ORDER_NOT_FOUND = "order_not_found"


class MissingField(str, Enum):
    ORDER_ID = "order_id"
    DEFECT_DESCRIPTION = "defect_description"


class Flag(str, Enum):
    PROMPT_INJECTION = "prompt_injection"


class Case(BaseModel):
    type: CaseType
    order_id: str | None
    action: Action
    missing: list[MissingField]


class MailResult(BaseModel):
    flags: list[Flag]
    cases: list[Case]


class Mail(BaseModel):
    sender: str
    body: str
