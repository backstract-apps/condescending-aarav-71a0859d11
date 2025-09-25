from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_posts(db: Session):

    query = db.query(models.Posts)

    posts_all = query.all()
    posts_all = (
        [new_data.to_dict() for new_data in posts_all] if posts_all else posts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"posts_all": posts_all},
    }
    return res


async def post_user(db: Session, raw_data: schemas.PostUser):
    name: str = raw_data.name
    email: str = raw_data.email
    phone: str = raw_data.phone
    country_code: str = raw_data.country_code
    google_id: str = raw_data.google_id
    apple_id: str = raw_data.apple_id
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    gender: str = raw_data.gender
    last_login: str = raw_data.last_login
    user_avatar: str = raw_data.user_avatar
    is_blocked: bool = raw_data.is_blocked
    password: str = raw_data.password
    password_reset_token: str = raw_data.password_reset_token
    password_reset_expires: str = raw_data.password_reset_expires
    email_verified: bool = raw_data.email_verified
    last_password_change: str = raw_data.last_password_change
    id: int = raw_data.id
    streak: int = raw_data.streak

    record_to_be_added = {
        "id": id,
        "name": name,
        "email": email,
        "phone": phone,
        "gender": gender,
        "streak": streak,
        "apple_id": apple_id,
        "password": password,
        "google_id": google_id,
        "created_at": created_at,
        "is_blocked": is_blocked,
        "last_login": last_login,
        "updated_at": updated_at,
        "user_avatar": user_avatar,
        "country_code": country_code,
        "email_verified": email_verified,
        "last_password_change": last_password_change,
        "password_reset_token": password_reset_token,
        "password_reset_expires": password_reset_expires,
    }
    new_user = models.User(**record_to_be_added)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    user_inserted_record = new_user.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_inserted_record": user_inserted_record},
    }
    return res


async def post_crm_users(db: Session, raw_data: schemas.PostCrmUsers):
    crm_id: uuid.UUID = raw_data.crm_id
    name: str = raw_data.name
    email: str = raw_data.email
    password: str = raw_data.password
    recovery_number: str = raw_data.recovery_number
    designation: str = raw_data.designation
    department: str = raw_data.department
    role: str = raw_data.role
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at
    is_blocked: bool = raw_data.is_blocked

    record_to_be_added = {
        "name": name,
        "role": role,
        "email": email,
        "crm_id": crm_id,
        "password": password,
        "created_at": created_at,
        "department": department,
        "is_blocked": is_blocked,
        "updated_at": updated_at,
        "designation": designation,
        "recovery_number": recovery_number,
    }
    new_crm_users = models.CrmUsers(**record_to_be_added)
    db.add(new_crm_users)
    db.commit()
    db.refresh(new_crm_users)
    crm_users_inserted_record = new_crm_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"crm_users_inserted_record": crm_users_inserted_record},
    }
    return res


async def put_crm_users_id(db: Session, raw_data: schemas.PutCrmUsersId):
    id: int = raw_data.id
    crm_id: uuid.UUID = raw_data.crm_id
    name: str = raw_data.name
    email: str = raw_data.email
    password: str = raw_data.password
    recovery_number: str = raw_data.recovery_number
    designation: str = raw_data.designation
    department: str = raw_data.department
    role: str = raw_data.role
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at
    is_blocked: bool = raw_data.is_blocked

    query = db.query(models.CrmUsers)
    query = query.filter(and_(models.CrmUsers.id == id))
    crm_users_edited_record = query.first()

    if crm_users_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "role": role,
            "email": email,
            "crm_id": crm_id,
            "password": password,
            "created_at": created_at,
            "department": department,
            "is_blocked": is_blocked,
            "updated_at": updated_at,
            "designation": designation,
            "recovery_number": recovery_number,
        }.items():
            setattr(crm_users_edited_record, key, value)

        db.commit()
        db.refresh(crm_users_edited_record)

        crm_users_edited_record = (
            crm_users_edited_record.to_dict()
            if hasattr(crm_users_edited_record, "to_dict")
            else vars(crm_users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"crm_users_edited_record": crm_users_edited_record},
    }
    return res


async def get_user(db: Session):

    query = db.query(models.User)

    user_all = query.all()
    user_all = [new_data.to_dict() for new_data in user_all] if user_all else user_all

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_all": user_all},
    }
    return res


async def get_crm_users(db: Session):

    query = db.query(models.CrmUsers)

    crm_users_all = query.all()
    crm_users_all = (
        [new_data.to_dict() for new_data in crm_users_all]
        if crm_users_all
        else crm_users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"crm_users_all": crm_users_all},
    }
    return res


async def get_crm_users_id(db: Session, id: int):

    query = db.query(models.CrmUsers)
    query = query.filter(and_(models.CrmUsers.id == id))

    crm_users_one = query.first()

    crm_users_one = (
        (
            crm_users_one.to_dict()
            if hasattr(crm_users_one, "to_dict")
            else vars(crm_users_one)
        )
        if crm_users_one
        else crm_users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"crm_users_one": crm_users_one},
    }
    return res


async def get_posts_id(db: Session, id: int):

    query = db.query(models.Posts)
    query = query.filter(and_(models.Posts.id == id))

    posts_one = query.first()

    posts_one = (
        (posts_one.to_dict() if hasattr(posts_one, "to_dict") else vars(posts_one))
        if posts_one
        else posts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"posts_one": posts_one},
    }
    return res


async def get_user_user_id(db: Session, user_id: int):

    query = db.query(models.User)
    query = query.filter(and_(models.User.user_id == user_id))

    user_one = query.first()

    user_one = (
        (user_one.to_dict() if hasattr(user_one, "to_dict") else vars(user_one))
        if user_one
        else user_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_one": user_one},
    }
    return res


async def delete_crm_users_id(db: Session, id: int):

    query = db.query(models.CrmUsers)
    query = query.filter(and_(models.CrmUsers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        crm_users_deleted = record_to_delete.to_dict()
    else:
        crm_users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"crm_users_deleted": crm_users_deleted},
    }
    return res
