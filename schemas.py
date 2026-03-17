from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    phone_number: Optional[str]=None
    kyc_status: Optional[str]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    phone_number: Optional[str]=None
    kyc_status: Optional[str]=None
    class Config:
        from_attributes = True


class BankAccounts(BaseModel):
    user_id: Optional[Union[int, float]]=None
    bank_name: Optional[str]=None
    upi_id: Optional[str]=None
    is_primary: Optional[Union[int, float]]=None


class ReadBankAccounts(BaseModel):
    user_id: Optional[Union[int, float]]=None
    bank_name: Optional[str]=None
    upi_id: Optional[str]=None
    is_primary: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class Wallets(BaseModel):
    user_id: Optional[Union[int, float]]=None
    balance: Optional[float]=None
    currency: Optional[str]=None


class ReadWallets(BaseModel):
    user_id: Optional[Union[int, float]]=None
    balance: Optional[float]=None
    currency: Optional[str]=None
    class Config:
        from_attributes = True


class Transactions(BaseModel):
    sender_id: Optional[Union[int, float]]=None
    receiver_id: Optional[Union[int, float]]=None
    amount: Optional[float]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadTransactions(BaseModel):
    sender_id: Optional[Union[int, float]]=None
    receiver_id: Optional[Union[int, float]]=None
    amount: Optional[float]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostWallets(BaseModel):
    user_id: Optional[Union[int, float]]=None
    balance: Optional[Any]=None
    currency: Optional[str]=None

    class Config:
        from_attributes = True



class PutWalletsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    balance: Optional[Any]=None
    currency: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    phone_number: Optional[str]=None
    kyc_status: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    phone_number: Optional[str]=None
    kyc_status: Optional[str]=None

    class Config:
        from_attributes = True



class PostTransactions(BaseModel):
    sender_id: Optional[Union[int, float]]=None
    receiver_id: Optional[Union[int, float]]=None
    amount: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTransactionsId(BaseModel):
    id: Union[int, float] = Field(...)
    sender_id: Optional[Union[int, float]]=None
    receiver_id: Optional[Union[int, float]]=None
    amount: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostBankAccounts(BaseModel):
    user_id: Optional[Union[int, float]]=None
    bank_name: Optional[str]=None
    upi_id: Optional[str]=None
    is_primary: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PutBankAccountsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    bank_name: Optional[str]=None
    upi_id: Optional[str]=None
    is_primary: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthOtpEmailLogin(BaseModel):
    email: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthOtpEmailVerify(BaseModel):
    email: str = Field(..., max_length=100)
    otp: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetWalletsIdQueryParams(BaseModel):
    """Query parameter validation for get_wallets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteWalletsIdQueryParams(BaseModel):
    """Query parameter validation for delete_wallets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for get_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBankAccountsIdQueryParams(BaseModel):
    """Query parameter validation for get_bank_accounts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBankAccountsIdQueryParams(BaseModel):
    """Query parameter validation for delete_bank_accounts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class PostLoopQueryParams(BaseModel):
    """Query parameter validation for post_loop"""
    i: Optional[Union[int, float]] = Field(None)
    i1: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True
