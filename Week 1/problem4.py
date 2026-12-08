# pyright: strict
from dataclasses import dataclass
from decimal import Decimal
from typing import Generic, TypeVar

T = TypeVar("T")
E = TypeVar("E")

@dataclass(frozen=True)
class Ok(Generic[T]):
    value: T

@dataclass(frozen=True)
class Err(Generic[E]):
    error: E

Result = Ok[T] | Err[E]

_SECRET_TOKEN = object()  # Private to this module

@dataclass(frozen=True)
class NonEmptyStr:
    value: str
    _token: object

    def __post_init__(self) -> None:
        if self._token is not _SECRET_TOKEN:
            raise TypeError("Use NonEmptyStr.create() instead of NonEmptyStr()")

    @classmethod
    def create(cls, raw: str) -> Result["NonEmptyStr", str]:
        cleaned = raw.strip()
        if not cleaned:
            return Err("String cannot be empty or whitespace")
        return Ok(cls(value=cleaned, _token=_SECRET_TOKEN))


@dataclass(frozen=True)
class Money:
    currency: NonEmptyStr
    amount: Decimal
    _token: object

    def __post_init__(self) -> None:
        if self._token is not _SECRET_TOKEN:
            raise TypeError("Use Money.create() instead of Money()")

    @classmethod
    def create(cls, currency: str, amount: Decimal | float | str) -> Result["Money", str]:
        cur = NonEmptyStr.create(currency)
        if isinstance(cur, Err):
            return Err(f"Invalid currency: {cur.error}")
        dec = Decimal(str(amount))
        if dec < 0:
            return Err(f"Money amount cannot be negative: {dec}")
        return Ok(cls(currency=cur.value, amount=dec, _token=_SECRET_TOKEN))


@dataclass(frozen=True)
class Rate:
    value: float
    _token: object

    def __post_init__(self) -> None:
        if self._token is not _SECRET_TOKEN:
            raise TypeError("Use Rate.create() instead of Rate()")

    @classmethod
    def create(cls, raw: float) -> Result["Rate", str]:
        if not (0.0 <= raw <= 1.0):
            return Err(f"Rate must be between 0 and 1, got {raw}")
        return Ok(cls(value=raw, _token=_SECRET_TOKEN))