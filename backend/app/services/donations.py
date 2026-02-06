import uuid


def create_payment_intent(amount: float, currency: str) -> str:
    return f"pi_{uuid.uuid4().hex}"


def create_subscription(amount: float, currency: str) -> str:
    return f"sub_{uuid.uuid4().hex}"
