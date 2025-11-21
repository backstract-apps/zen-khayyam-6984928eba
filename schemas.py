from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Accounts(BaseModel):
    owner_id: Optional[int]=None
    name: Optional[str]=None
    industry: Optional[str]=None
    phone: Optional[str]=None
    website: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadAccounts(BaseModel):
    owner_id: Optional[int]=None
    name: Optional[str]=None
    industry: Optional[str]=None
    phone: Optional[str]=None
    website: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Contacts(BaseModel):
    owner_id: Optional[int]=None
    account_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    title: Optional[str]=None
    created_at: Optional[Any]=None


class ReadContacts(BaseModel):
    owner_id: Optional[int]=None
    account_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    title: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Activities(BaseModel):
    owner_id: Optional[int]=None
    contact_id: Optional[int]=None
    account_id: Optional[int]=None
    activity_type: Optional[str]=None
    subject: Optional[str]=None
    notes: Optional[str]=None
    due_date: Optional[Any]=None
    is_completed: Optional[int]=None
    created_at: Optional[Any]=None


class ReadActivities(BaseModel):
    owner_id: Optional[int]=None
    contact_id: Optional[int]=None
    account_id: Optional[int]=None
    activity_type: Optional[str]=None
    subject: Optional[str]=None
    notes: Optional[str]=None
    due_date: Optional[Any]=None
    is_completed: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostActivities(BaseModel):
    owner_id: Optional[int]=None
    contact_id: Optional[int]=None
    account_id: Optional[int]=None
    activity_type: Optional[str]=None
    subject: Optional[str]=None
    notes: Optional[str]=None
    due_date: Optional[str]=None
    is_completed: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutActivitiesId(BaseModel):
    id: Optional[int]=None
    owner_id: Optional[int]=None
    contact_id: Optional[int]=None
    account_id: Optional[int]=None
    activity_type: Optional[str]=None
    subject: Optional[str]=None
    notes: Optional[str]=None
    due_date: Optional[str]=None
    is_completed: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutAccountsId(BaseModel):
    id: Optional[int]=None
    owner_id: Optional[int]=None
    name: Optional[str]=None
    industry: Optional[str]=None
    phone: Optional[str]=None
    website: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostAccounts(BaseModel):
    owner_id: Optional[int]=None
    name: Optional[str]=None
    industry: Optional[str]=None
    phone: Optional[str]=None
    website: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostContacts(BaseModel):
    owner_id: Optional[int]=None
    account_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    title: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutContactsId(BaseModel):
    id: Optional[int]=None
    owner_id: Optional[int]=None
    account_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    title: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetActivitiesIdQueryParams(BaseModel):
    """Query parameter validation for get_activities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetContactsIdQueryParams(BaseModel):
    """Query parameter validation for get_contacts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAccountsIdQueryParams(BaseModel):
    """Query parameter validation for delete_accounts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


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


class DeleteActivitiesIdQueryParams(BaseModel):
    """Query parameter validation for delete_activities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteContactsIdQueryParams(BaseModel):
    """Query parameter validation for delete_contacts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAccountsIdQueryParams(BaseModel):
    """Query parameter validation for get_accounts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
