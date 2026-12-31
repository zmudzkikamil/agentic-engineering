from agentic_engineering.models import Action, Case, CaseType, MissingField

ORDERS = {
    "1042": "jan@example.com",
    "1077": "jan@example.com",
}


def verify_order(case: Case, sender: str) -> Case:
    if case.action in (Action.REJECT, Action.ESCALATE):
        return case

    if case.order_id is None:
        case.action = Action.ASK_FOR_INFO
        if MissingField.ORDER_ID not in case.missing:
            case.missing.append(MissingField.ORDER_ID)
    elif ORDERS.get(case.order_id) != sender:
        case.action = Action.ORDER_NOT_FOUND

    return case
