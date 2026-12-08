# from dataclasses import dataclass
# from enum import Enum

# class PaymentKind(Enum):
#     CASH = "cash"
#     CARD = "card"
#     WALLET = "wallet"

# @dataclass
# class PaymentMethod:
#     kind: PaymentKind
#     number: str | None = None
#     expiry: str | None = None
#     provider: str | None = None

# def describe(pm: PaymentMethod) -> str:
#     if pm.kind == PaymentKind.CASH:
#         return "Cash"
#     elif pm.kind == PaymentKind.CARD:
#         # Type checker forces you to guard against None—or crash at runtime!
#         return f"Card ending {pm.number[-4:]}"  # Bug if number is None!
#     else:
#         return f"Wallet: {pm.provider}"

# If i add another paymentKind(Bank = "bank") 
# the describe fuction will treat it as wallet every time



from dataclasses import dataclass
from typing import Literal, assert_never

@dataclass(frozen=True)
class Cash:
    kind: Literal["cash"] = "cash"

@dataclass(frozen=True)
class Card:
    number: str
    expiry: str
    kind: Literal["card"] = "card"

@dataclass(frozen=True)
class Wallet:
    provider: str
    kind: Literal["wallet"] = "wallet"

@dataclass(frozen=True)
class Bank:
    ifsc: str
    kind: Literal["bank"] = "bank"

PaymentMethod = Cash | Card | Wallet | Bank

def describe_payment(pm: PaymentMethod) -> str:
    match pm:
        case Cash():
            return "Cash"
        case Card(number=n, expiry=e):
            return f"Card ending {n[-4:]} (exp {e})"
        case Wallet(provider=p):
            return f"Wallet: {p}"
        case _ as unreachable:
            assert_never(unreachable)

#Here if i add a class bank: ifsc : str kind: Literal["bank"] = "bank"
#and it to paymentprovider and run the asserNever will through an error and wont let me run the
#code untill i add it in the Switch
#this is Going to Happen because of The Pyright strict
