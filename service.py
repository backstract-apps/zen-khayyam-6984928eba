from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_activities_id(db: Session, id: int):

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.id == id))

    activities_one = query.first()

    activities_one = (
        (
            activities_one.to_dict()
            if hasattr(activities_one, "to_dict")
            else vars(activities_one)
        )
        if activities_one
        else activities_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_one": activities_one},
    }
    return res


async def post_activities(db: Session, raw_data: schemas.PostActivities):
    owner_id: int = raw_data.owner_id
    contact_id: int = raw_data.contact_id
    account_id: int = raw_data.account_id
    activity_type: str = raw_data.activity_type
    subject: str = raw_data.subject
    notes: str = raw_data.notes
    due_date: str = convert_to_datetime(raw_data.due_date)
    is_completed: int = raw_data.is_completed
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "notes": notes,
        "subject": subject,
        "due_date": due_date,
        "owner_id": owner_id,
        "account_id": account_id,
        "contact_id": contact_id,
        "created_at": created_at,
        "is_completed": is_completed,
        "activity_type": activity_type,
    }
    new_activities = models.Activities(**record_to_be_added)
    db.add(new_activities)
    db.commit()
    db.refresh(new_activities)
    activities_inserted_record = new_activities.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_inserted_record": activities_inserted_record},
    }
    return res


async def put_activities_id(db: Session, raw_data: schemas.PutActivitiesId):
    id: int = raw_data.id
    owner_id: int = raw_data.owner_id
    contact_id: int = raw_data.contact_id
    account_id: int = raw_data.account_id
    activity_type: str = raw_data.activity_type
    subject: str = raw_data.subject
    notes: str = raw_data.notes
    due_date: str = convert_to_datetime(raw_data.due_date)
    is_completed: int = raw_data.is_completed
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.id == id))
    activities_edited_record = query.first()

    if activities_edited_record:
        for key, value in {
            "id": id,
            "notes": notes,
            "subject": subject,
            "due_date": due_date,
            "owner_id": owner_id,
            "account_id": account_id,
            "contact_id": contact_id,
            "created_at": created_at,
            "is_completed": is_completed,
            "activity_type": activity_type,
        }.items():
            setattr(activities_edited_record, key, value)

        db.commit()
        db.refresh(activities_edited_record)

        activities_edited_record = (
            activities_edited_record.to_dict()
            if hasattr(activities_edited_record, "to_dict")
            else vars(activities_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_edited_record": activities_edited_record},
    }
    return res


async def get_contacts_id(db: Session, id: int):

    query = db.query(models.Contacts)
    query = query.filter(and_(models.Contacts.id == id))

    contacts_one = query.first()

    contacts_one = (
        (
            contacts_one.to_dict()
            if hasattr(contacts_one, "to_dict")
            else vars(contacts_one)
        )
        if contacts_one
        else contacts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contacts_one": contacts_one},
    }
    return res


async def get_accounts(db: Session):

    query = db.query(models.Accounts)

    accounts_all = query.all()
    accounts_all = (
        [new_data.to_dict() for new_data in accounts_all]
        if accounts_all
        else accounts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"accounts_all": accounts_all},
    }
    return res


async def put_accounts_id(db: Session, raw_data: schemas.PutAccountsId):
    id: int = raw_data.id
    owner_id: int = raw_data.owner_id
    name: str = raw_data.name
    industry: str = raw_data.industry
    phone: str = raw_data.phone
    website: str = raw_data.website
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Accounts)
    query = query.filter(and_(models.Accounts.id == id))
    accounts_edited_record = query.first()

    if accounts_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "phone": phone,
            "status": status,
            "website": website,
            "industry": industry,
            "owner_id": owner_id,
            "created_at": created_at,
        }.items():
            setattr(accounts_edited_record, key, value)

        db.commit()
        db.refresh(accounts_edited_record)

        accounts_edited_record = (
            accounts_edited_record.to_dict()
            if hasattr(accounts_edited_record, "to_dict")
            else vars(accounts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"accounts_edited_record": accounts_edited_record},
    }
    return res


async def delete_accounts_id(db: Session, id: int):

    query = db.query(models.Accounts)
    query = query.filter(and_(models.Accounts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        accounts_deleted = record_to_delete.to_dict()
    else:
        accounts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"accounts_deleted": accounts_deleted},
    }
    return res


async def post_accounts(db: Session, raw_data: schemas.PostAccounts):
    owner_id: int = raw_data.owner_id
    name: str = raw_data.name
    industry: str = raw_data.industry
    phone: str = raw_data.phone
    website: str = raw_data.website
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "phone": phone,
        "status": status,
        "website": website,
        "industry": industry,
        "owner_id": owner_id,
        "created_at": created_at,
    }
    new_accounts = models.Accounts(**record_to_be_added)
    db.add(new_accounts)
    db.commit()
    db.refresh(new_accounts)
    accounts_inserted_record = new_accounts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"accounts_inserted_record": accounts_inserted_record},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "last_name": last_name,
            "created_at": created_at,
            "first_name": first_name,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "email": email,
        "last_name": last_name,
        "created_at": created_at,
        "first_name": first_name,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def delete_activities_id(db: Session, id: int):

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        activities_deleted = record_to_delete.to_dict()
    else:
        activities_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_deleted": activities_deleted},
    }
    return res


async def post_contacts(db: Session, raw_data: schemas.PostContacts):
    owner_id: int = raw_data.owner_id
    account_id: int = raw_data.account_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    email: str = raw_data.email
    phone: str = raw_data.phone
    title: str = raw_data.title
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "email": email,
        "phone": phone,
        "title": title,
        "owner_id": owner_id,
        "last_name": last_name,
        "account_id": account_id,
        "created_at": created_at,
        "first_name": first_name,
    }
    new_contacts = models.Contacts(**record_to_be_added)
    db.add(new_contacts)
    db.commit()
    db.refresh(new_contacts)
    contacts_inserted_record = new_contacts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contacts_inserted_record": contacts_inserted_record},
    }
    return res


async def put_contacts_id(db: Session, raw_data: schemas.PutContactsId):
    id: int = raw_data.id
    owner_id: int = raw_data.owner_id
    account_id: int = raw_data.account_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    email: str = raw_data.email
    phone: str = raw_data.phone
    title: str = raw_data.title
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Contacts)
    query = query.filter(and_(models.Contacts.id == id))
    contacts_edited_record = query.first()

    if contacts_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "phone": phone,
            "title": title,
            "owner_id": owner_id,
            "last_name": last_name,
            "account_id": account_id,
            "created_at": created_at,
            "first_name": first_name,
        }.items():
            setattr(contacts_edited_record, key, value)

        db.commit()
        db.refresh(contacts_edited_record)

        contacts_edited_record = (
            contacts_edited_record.to_dict()
            if hasattr(contacts_edited_record, "to_dict")
            else vars(contacts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contacts_edited_record": contacts_edited_record},
    }
    return res


async def delete_contacts_id(db: Session, id: int):

    query = db.query(models.Contacts)
    query = query.filter(and_(models.Contacts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        contacts_deleted = record_to_delete.to_dict()
    else:
        contacts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contacts_deleted": contacts_deleted},
    }
    return res


async def get_activities(db: Session):

    query = db.query(models.Activities)

    activities_all = query.all()
    activities_all = (
        [new_data.to_dict() for new_data in activities_all]
        if activities_all
        else activities_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_all": activities_all},
    }
    return res


async def get_accounts_id(db: Session, id: int):

    query = db.query(models.Accounts)
    query = query.filter(and_(models.Accounts.id == id))

    accounts_one = query.first()

    accounts_one = (
        (
            accounts_one.to_dict()
            if hasattr(accounts_one, "to_dict")
            else vars(accounts_one)
        )
        if accounts_one
        else accounts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"accounts_one": accounts_one},
    }
    return res


async def get_contacts(db: Session):

    query = db.query(models.Contacts)

    contacts_all = query.all()
    contacts_all = (
        [new_data.to_dict() for new_data in contacts_all]
        if contacts_all
        else contacts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contacts_all": contacts_all},
    }
    return res
