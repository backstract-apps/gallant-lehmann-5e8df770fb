from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Leads(BaseModel):
    assigned_user_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    company: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    source: Optional[str]=None
    status: Optional[str]=None
    notes: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadLeads(BaseModel):
    assigned_user_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    company: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    source: Optional[str]=None
    status: Optional[str]=None
    notes: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Activities(BaseModel):
    lead_id: Optional[int]=None
    user_id: Optional[int]=None
    activity_type: Optional[str]=None
    notes: Optional[str]=None
    activity_date: Optional[Any]=None
    created_at: Optional[Any]=None


class ReadActivities(BaseModel):
    lead_id: Optional[int]=None
    user_id: Optional[int]=None
    activity_type: Optional[str]=None
    notes: Optional[str]=None
    activity_date: Optional[Any]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostActivities(BaseModel):
    lead_id: Optional[int]=None
    user_id: Optional[int]=None
    activity_type: Optional[str]=None
    notes: Optional[str]=None
    activity_date: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutActivitiesId(BaseModel):
    id: Optional[int]=None
    lead_id: Optional[int]=None
    user_id: Optional[int]=None
    activity_type: Optional[str]=None
    notes: Optional[str]=None
    activity_date: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostLeads(BaseModel):
    assigned_user_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    company: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    source: Optional[str]=None
    status: Optional[str]=None
    notes: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutLeadsId(BaseModel):
    id: Optional[int]=None
    assigned_user_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    company: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    source: Optional[str]=None
    status: Optional[str]=None
    notes: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetActivitiesIdQueryParams(BaseModel):
    """Query parameter validation for get_activities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteActivitiesIdQueryParams(BaseModel):
    """Query parameter validation for delete_activities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLeadsIdQueryParams(BaseModel):
    """Query parameter validation for delete_leads_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLeadsIdQueryParams(BaseModel):
    """Query parameter validation for get_leads_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
