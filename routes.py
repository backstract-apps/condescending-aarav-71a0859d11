from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine
models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get('/posts/')
async def get_posts(db: Session = Depends(get_db)):
    try:
        return await service.get_posts(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/user/')
async def post_user(raw_data: schemas.PostUser, db: Session = Depends(get_db)):
    try:
        return await service.post_user(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/crm_users/')
async def post_crm_users(raw_data: schemas.PostCrmUsers, db: Session = Depends(get_db)):
    try:
        return await service.post_crm_users(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/crm_users/id/')
async def put_crm_users_id(raw_data: schemas.PutCrmUsersId, db: Session = Depends(get_db)):
    try:
        return await service.put_crm_users_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/user/')
async def get_user(db: Session = Depends(get_db)):
    try:
        return await service.get_user(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/crm_users/')
async def get_crm_users(db: Session = Depends(get_db)):
    try:
        return await service.get_crm_users(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/crm_users/id/')
async def get_crm_users_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_crm_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/posts/id/')
async def get_posts_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_posts_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/user/user_id/')
async def get_user_user_id(user_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_user_user_id(db, user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/crm_users/id/')
async def delete_crm_users_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_crm_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

