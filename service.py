from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path
from resources import ResourceManager

import httpx
from pathlib import Path
from jinja2 import Template, Environment, FileSystemLoader, select_autoescape
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_users(request: Request, db: Session, resources: ResourceManager):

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


async def get_users_id(
    request: Request, db: Session, resources: ResourceManager, id: Union[int, float]
):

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


async def post_users(
    request: Request,
    db: Session,
    resources: ResourceManager,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    resources: ResourceManager,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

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


async def delete_users_id(
    request: Request, db: Session, resources: ResourceManager, id: Union[int, float]
):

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


async def get_wallets(request: Request, db: Session, resources: ResourceManager):

    query = db.query(models.Wallets)

    wallets_all = query.all()
    wallets_all = (
        [new_data.to_dict() for new_data in wallets_all] if wallets_all else wallets_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wallets_all": wallets_all},
    }
    return res


async def get_wallets_id(
    request: Request, db: Session, resources: ResourceManager, id: Union[int, float]
):

    query = db.query(models.Wallets)
    query = query.filter(and_(models.Wallets.id == id))

    wallets_one = query.first()

    wallets_one = (
        (
            wallets_one.to_dict()
            if hasattr(wallets_one, "to_dict")
            else vars(wallets_one)
        )
        if wallets_one
        else wallets_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wallets_one": wallets_one},
    }
    return res


async def post_wallets(
    request: Request,
    db: Session,
    resources: ResourceManager,
    raw_data: schemas.PostWallets,
):
    user_id: Union[int, float] = raw_data.user_id
    balance: float = raw_data.balance
    currency: str = raw_data.currency

    record_to_be_added = {"balance": balance, "user_id": user_id, "currency": currency}
    new_wallets = models.Wallets(**record_to_be_added)
    db.add(new_wallets)
    db.commit()
    # db.refresh(new_wallets)
    wallets_inserted_record = new_wallets.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wallets_inserted_record": wallets_inserted_record},
    }
    return res


async def put_wallets_id(
    request: Request,
    db: Session,
    resources: ResourceManager,
    raw_data: schemas.PutWalletsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    balance: float = raw_data.balance
    currency: str = raw_data.currency

    query = db.query(models.Wallets)
    query = query.filter(and_(models.Wallets.id == id))
    wallets_edited_record = query.first()

    if wallets_edited_record:
        for key, value in {
            "id": id,
            "balance": balance,
            "user_id": user_id,
            "currency": currency,
        }.items():
            setattr(wallets_edited_record, key, value)

        db.commit()

        # db.refresh(wallets_edited_record)

        wallets_edited_record = (
            wallets_edited_record.to_dict()
            if hasattr(wallets_edited_record, "to_dict")
            else vars(wallets_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wallets_edited_record": wallets_edited_record},
    }
    return res


async def delete_wallets_id(
    request: Request, db: Session, resources: ResourceManager, id: Union[int, float]
):

    query = db.query(models.Wallets)
    query = query.filter(and_(models.Wallets.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        wallets_deleted = record_to_delete.to_dict()
    else:
        wallets_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wallets_deleted": wallets_deleted},
    }
    return res


async def get_profiles(request: Request, db: Session, resources: ResourceManager):

    query = db.query(models.Profiles)

    profiles_all = query.all()
    profiles_all = (
        [new_data.to_dict() for new_data in profiles_all]
        if profiles_all
        else profiles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_all": profiles_all},
    }
    return res


async def get_profiles_id(
    request: Request, db: Session, resources: ResourceManager, id: Union[int, float]
):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    profiles_one = query.first()

    profiles_one = (
        (
            profiles_one.to_dict()
            if hasattr(profiles_one, "to_dict")
            else vars(profiles_one)
        )
        if profiles_one
        else profiles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_one": profiles_one},
    }
    return res


async def post_profiles(
    request: Request,
    db: Session,
    resources: ResourceManager,
    raw_data: schemas.PostProfiles,
):
    user_id: Union[int, float] = raw_data.user_id
    full_name: str = raw_data.full_name
    phone_number: str = raw_data.phone_number
    kyc_status: str = raw_data.kyc_status

    record_to_be_added = {
        "user_id": user_id,
        "full_name": full_name,
        "kyc_status": kyc_status,
        "phone_number": phone_number,
    }
    new_profiles = models.Profiles(**record_to_be_added)
    db.add(new_profiles)
    db.commit()
    # db.refresh(new_profiles)
    profiles_inserted_record = new_profiles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_inserted_record": profiles_inserted_record},
    }
    return res


async def put_profiles_id(
    request: Request,
    db: Session,
    resources: ResourceManager,
    raw_data: schemas.PutProfilesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    full_name: str = raw_data.full_name
    phone_number: str = raw_data.phone_number
    kyc_status: str = raw_data.kyc_status

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))
    profiles_edited_record = query.first()

    if profiles_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "full_name": full_name,
            "kyc_status": kyc_status,
            "phone_number": phone_number,
        }.items():
            setattr(profiles_edited_record, key, value)

        db.commit()

        # db.refresh(profiles_edited_record)

        profiles_edited_record = (
            profiles_edited_record.to_dict()
            if hasattr(profiles_edited_record, "to_dict")
            else vars(profiles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_edited_record": profiles_edited_record},
    }
    return res


async def delete_profiles_id(
    request: Request, db: Session, resources: ResourceManager, id: Union[int, float]
):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        profiles_deleted = record_to_delete.to_dict()
    else:
        profiles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_deleted": profiles_deleted},
    }
    return res


async def get_transactions(request: Request, db: Session, resources: ResourceManager):

    query = db.query(models.Transactions)

    transactions_all = query.all()
    transactions_all = (
        [new_data.to_dict() for new_data in transactions_all]
        if transactions_all
        else transactions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_all": transactions_all},
    }
    return res


async def get_transactions_id(
    request: Request, db: Session, resources: ResourceManager, id: Union[int, float]
):

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))

    transactions_one = query.first()

    transactions_one = (
        (
            transactions_one.to_dict()
            if hasattr(transactions_one, "to_dict")
            else vars(transactions_one)
        )
        if transactions_one
        else transactions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_one": transactions_one},
    }
    return res


async def post_transactions(
    request: Request,
    db: Session,
    resources: ResourceManager,
    raw_data: schemas.PostTransactions,
):
    sender_id: Union[int, float] = raw_data.sender_id
    receiver_id: Union[int, float] = raw_data.receiver_id
    amount: float = raw_data.amount
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "amount": amount,
        "status": status,
        "sender_id": sender_id,
        "receiver_id": receiver_id,
        "created_at_dt": created_at_dt,
    }
    new_transactions = models.Transactions(**record_to_be_added)
    db.add(new_transactions)
    db.commit()
    # db.refresh(new_transactions)
    transactions_inserted_record = new_transactions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_inserted_record": transactions_inserted_record},
    }
    return res


async def put_transactions_id(
    request: Request,
    db: Session,
    resources: ResourceManager,
    raw_data: schemas.PutTransactionsId,
):
    id: Union[int, float] = raw_data.id
    sender_id: Union[int, float] = raw_data.sender_id
    receiver_id: Union[int, float] = raw_data.receiver_id
    amount: float = raw_data.amount
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))
    transactions_edited_record = query.first()

    if transactions_edited_record:
        for key, value in {
            "id": id,
            "amount": amount,
            "status": status,
            "sender_id": sender_id,
            "receiver_id": receiver_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(transactions_edited_record, key, value)

        db.commit()

        # db.refresh(transactions_edited_record)

        transactions_edited_record = (
            transactions_edited_record.to_dict()
            if hasattr(transactions_edited_record, "to_dict")
            else vars(transactions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_edited_record": transactions_edited_record},
    }
    return res


async def delete_transactions_id(
    request: Request, db: Session, resources: ResourceManager, id: Union[int, float]
):

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        transactions_deleted = record_to_delete.to_dict()
    else:
        transactions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_deleted": transactions_deleted},
    }
    return res


async def get_bank_accounts(request: Request, db: Session, resources: ResourceManager):

    query = db.query(models.BankAccounts)

    bank_accounts_all = query.all()
    bank_accounts_all = (
        [new_data.to_dict() for new_data in bank_accounts_all]
        if bank_accounts_all
        else bank_accounts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bank_accounts_all": bank_accounts_all},
    }
    return res


async def get_bank_accounts_id(
    request: Request, db: Session, resources: ResourceManager, id: Union[int, float]
):

    query = db.query(models.BankAccounts)
    query = query.filter(and_(models.BankAccounts.id == id))

    bank_accounts_one = query.first()

    bank_accounts_one = (
        (
            bank_accounts_one.to_dict()
            if hasattr(bank_accounts_one, "to_dict")
            else vars(bank_accounts_one)
        )
        if bank_accounts_one
        else bank_accounts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bank_accounts_one": bank_accounts_one},
    }
    return res


async def post_bank_accounts(
    request: Request,
    db: Session,
    resources: ResourceManager,
    raw_data: schemas.PostBankAccounts,
):
    user_id: Union[int, float] = raw_data.user_id
    bank_name: str = raw_data.bank_name
    upi_id: str = raw_data.upi_id
    is_primary: Union[int, float] = raw_data.is_primary

    record_to_be_added = {
        "upi_id": upi_id,
        "user_id": user_id,
        "bank_name": bank_name,
        "is_primary": is_primary,
    }
    new_bank_accounts = models.BankAccounts(**record_to_be_added)
    db.add(new_bank_accounts)
    db.commit()
    # db.refresh(new_bank_accounts)
    bank_accounts_inserted_record = new_bank_accounts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bank_accounts_inserted_record": bank_accounts_inserted_record},
    }
    return res


async def put_bank_accounts_id(
    request: Request,
    db: Session,
    resources: ResourceManager,
    raw_data: schemas.PutBankAccountsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    bank_name: str = raw_data.bank_name
    upi_id: str = raw_data.upi_id
    is_primary: Union[int, float] = raw_data.is_primary

    query = db.query(models.BankAccounts)
    query = query.filter(and_(models.BankAccounts.id == id))
    bank_accounts_edited_record = query.first()

    if bank_accounts_edited_record:
        for key, value in {
            "id": id,
            "upi_id": upi_id,
            "user_id": user_id,
            "bank_name": bank_name,
            "is_primary": is_primary,
        }.items():
            setattr(bank_accounts_edited_record, key, value)

        db.commit()

        # db.refresh(bank_accounts_edited_record)

        bank_accounts_edited_record = (
            bank_accounts_edited_record.to_dict()
            if hasattr(bank_accounts_edited_record, "to_dict")
            else vars(bank_accounts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bank_accounts_edited_record": bank_accounts_edited_record},
    }
    return res


async def delete_bank_accounts_id(
    request: Request, db: Session, resources: ResourceManager, id: Union[int, float]
):

    query = db.query(models.BankAccounts)
    query = query.filter(and_(models.BankAccounts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        bank_accounts_deleted = record_to_delete.to_dict()
    else:
        bank_accounts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bank_accounts_deleted": bank_accounts_deleted},
    }
    return res


async def post_loop(
    request: Request,
    db: Session,
    resources: ResourceManager,
    i: Union[int, float],
    i1: Union[int, float],
):

    for hi in range(i, i1):

        arithmetic = i + i1

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {},
    }
    return res


async def post_upload(
    request: Request, db: Session, resources: ResourceManager, form: UploadFile
):

    # S3 Upload Operation - Platform Provisioned
    resource_id, resource_type = resources.get_resource_info(
        "resource_storage_ba305f04a68b4a59907798804df0ab8a"
    )
    api_base_path = resources.get_api_base_path(resource_type)

    # Stream file without loading into memory
    await form.seek(0)  # Reset file pointer
    async with httpx.AsyncClient() as client:
        upload_params = {}
        upload_params["object_key"] = form.filename

        upload_response = await client.post(
            f"{resources.platform_base_url}{api_base_path}/{resource_id}/files",
            headers=await resources.get_platform_auth_headers(),
            files={
                "file": (
                    upload_params.get("object_key", form.filename),
                    form.file,
                    form.content_type,
                )
            },
            params=upload_params,
        )
        response_data = upload_response.json()
    uploadfile = response_data.get("value", response_data)

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"uploaded": uploadfile},
    }
    return res


async def post_platform_auth_package_mayson_auth_otp_email_login(
    request: Request,
    db: Session,
    resources: ResourceManager,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthOtpEmailLogin,
):
    email: str = raw_data.email

    login_status: str = "Login initiated"

    random_otp = random.randint(int(100000), int(999999))

    record_to_be_added = {"otp": random_otp, "email": email}
    new_mayson_platform_auth_otp = models.MaysonPlatformAuthOtp(**record_to_be_added)
    db.add(new_mayson_platform_auth_otp)
    db.commit()
    # db.refresh(new_mayson_platform_auth_otp)
    post_user_otp = new_mayson_platform_auth_otp.to_dict()

    random_string = str(random_otp)

    email_body = "dear_user_code" + " " + random_string + " " + "end_user_code"

    msg = MIMEMultipart()
    msg["From"] = "abhigyan.pal@backstract.io"
    msg["To"] = raw_data.email
    msg["Subject"] = "Mayson User Registeration"
    jinja_env = Environment(
        loader=FileSystemLoader("templates"),
        autoescape=select_autoescape(["html", "xml"]),
    )
    template = jinja_env.get_template("otp.html")
    body = template.render(otp=random_string)
    msg.attach(MIMEText(body, "html"))
    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login("abhigyan.pal@backstract.io", "oxwdkgqzafxcxmuw")
    server.sendmail("abhigyan.pal@backstract.io", raw_data.email, msg.as_string())
    server.quit()

    login_status = "OTP sent to email. Please verify login by going to /verify"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"login_status": login_status},
    }
    return res


async def post_platform_auth_package_mayson_auth_otp_email_verify(
    request: Request,
    db: Session,
    resources: ResourceManager,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthOtpEmailVerify,
):
    email: str = raw_data.email
    otp: str = raw_data.otp

    query = db.query(models.MaysonPlatformAuth)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    latest_user = {}  # Creating new dict

    # update latest user

    try:
        latest_user = (
            db.query(models.MaysonPlatformAuthOtp)
            .order_by(models.MaysonPlatformAuthOtp.created_at.desc())
            .limit(1)
            .first()
        )

        latest_user = latest_user.to_dict() if latest_user else None
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    # http exception if otp not match

    try:
        if latest_user["otp"] != otp:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail=f"Unauthorized. OTP Verification failed for user.",
            )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    query = db.query(models.MaysonPlatformAuth)
    query = query.filter(and_(models.MaysonPlatformAuth.email == email))

    user_otp = query.first()

    user_otp = (
        (user_otp.to_dict() if hasattr(user_otp, "to_dict") else vars(user_otp))
        if user_otp
        else user_otp
    )

    import jwt
    from datetime import timezone

    secret_key = """crtxytfuitycyuvyxrtuct"""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 10080),
        "data": latest_user,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    res = {"status": 200, "message": "Login successful", "data": {"jwt": generated_jwt}}
    return res
