from pydantic import BaseModel, Field
from  decimal import Decimal
from typing import Literal

class AccountCreate(BaseModel):
    name: str = Field(min_length=3)
    email: str = Field(min_length=3)
    mobile: str = Field(pattern=r"^[0-9]{10}$")
    account_type: Literal['saving', 'current']
    balance: Decimal = Field(ge=0 , max_digits=12)

class Transaction(BaseModel):
    amount: Decimal = Field(gt=0 , max_digits=12)

class Account_patch(BaseModel):
    name: str = Field(min_length=3)
    email: str = None
    mobile: str | None =Field(pattern=r"^[0-9]{10}$")
