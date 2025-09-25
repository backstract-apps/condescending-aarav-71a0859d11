from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class CrmUsers(BaseModel):
    crm_id: Optional[uuid.UUID]=None
    name: str
    email: str
    password: str
    recovery_number: Optional[str]=None
    designation: Optional[str]=None
    department: Optional[str]=None
    role: str
    created_at: datetime.time
    updated_at: datetime.time
    is_blocked: bool


class ReadCrmUsers(BaseModel):
    crm_id: Optional[uuid.UUID]=None
    name: str
    email: str
    password: str
    recovery_number: Optional[str]=None
    designation: Optional[str]=None
    department: Optional[str]=None
    role: str
    created_at: datetime.time
    updated_at: datetime.time
    is_blocked: bool
    class Config:
        from_attributes = True


class Image(BaseModel):
    ratio: str
    width: int
    height: int
    fallback: bool
    event_id: uuid.UUID


class ReadImage(BaseModel):
    ratio: str
    width: int
    height: int
    fallback: bool
    event_id: uuid.UUID
    class Config:
        from_attributes = True


class Event(BaseModel):
    name: str
    type: str
    url: str
    locale: str
    segment: str
    genre: str
    sub_genre: str
    event_type: str
    sub_type: str
    min_price: Optional[str]=None
    max_price: Optional[str]=None
    currency_type: Optional[str]=None
    seatmap_url: Optional[str]=None
    safe_tix: Optional[bool]=None
    min_age: Optional[int]=None
    ticket_limit: Optional[str]=None
    accessibility_limit: Optional[str]=None
    all_inclusive_pricing: Optional[bool]=None
    created_at: datetime.time
    updated_at: datetime.time
    date_id: Optional[int]=None
    venue_id: int
    event_id: Optional[uuid.UUID]=None
    is_trending: Optional[bool]=None
    is_active: bool


class ReadEvent(BaseModel):
    name: str
    type: str
    url: str
    locale: str
    segment: str
    genre: str
    sub_genre: str
    event_type: str
    sub_type: str
    min_price: Optional[str]=None
    max_price: Optional[str]=None
    currency_type: Optional[str]=None
    seatmap_url: Optional[str]=None
    safe_tix: Optional[bool]=None
    min_age: Optional[int]=None
    ticket_limit: Optional[str]=None
    accessibility_limit: Optional[str]=None
    all_inclusive_pricing: Optional[bool]=None
    created_at: datetime.time
    updated_at: datetime.time
    date_id: Optional[int]=None
    venue_id: int
    event_id: Optional[uuid.UUID]=None
    is_trending: Optional[bool]=None
    is_active: bool
    class Config:
        from_attributes = True


class Date(BaseModel):
    timezone: str
    status: str
    span_multiple_days: bool
    local_date: str
    local_time: str
    datetime: datetime.time
    date_tbd: bool
    date_tba: bool
    time_tba: bool
    no_specific_time: bool


class ReadDate(BaseModel):
    timezone: str
    status: str
    span_multiple_days: bool
    local_date: str
    local_time: str
    datetime: datetime.time
    date_tbd: bool
    date_tba: bool
    time_tba: bool
    no_specific_time: bool
    class Config:
        from_attributes = True


class Venue(BaseModel):
    name: str
    type: str
    url: str
    locale: str
    postal_code: str
    timezone: str
    city: str
    state: str
    country: str
    country_code: Optional[str]=None
    address_line1: str
    longitude: Optional[float]=None
    latitude: Optional[float]=None
    phone_number_detail: str
    open_hours_detail: str
    accepted_payment_detail: str
    will_call_detail: str
    created_at: datetime.time
    updated_at: datetime.time


class ReadVenue(BaseModel):
    name: str
    type: str
    url: str
    locale: str
    postal_code: str
    timezone: str
    city: str
    state: str
    country: str
    country_code: Optional[str]=None
    address_line1: str
    longitude: Optional[float]=None
    latitude: Optional[float]=None
    phone_number_detail: str
    open_hours_detail: str
    accepted_payment_detail: str
    will_call_detail: str
    created_at: datetime.time
    updated_at: datetime.time
    class Config:
        from_attributes = True


class Posts(BaseModel):
    post_id: Optional[uuid.UUID]=None
    community_id: uuid.UUID
    user_id: uuid.UUID
    caption: str
    image: Optional[str]=None
    status_alias: Optional[str]=None
    created_at: datetime.time
    updated_at: datetime.time
    post_type: Optional[str]=None
    ref_event_id: Optional[str]=None


class ReadPosts(BaseModel):
    post_id: Optional[uuid.UUID]=None
    community_id: uuid.UUID
    user_id: uuid.UUID
    caption: str
    image: Optional[str]=None
    status_alias: Optional[str]=None
    created_at: datetime.time
    updated_at: datetime.time
    post_type: Optional[str]=None
    ref_event_id: Optional[str]=None
    class Config:
        from_attributes = True


class Communities(BaseModel):
    community_id: Optional[uuid.UUID]=None
    name: str
    description: Optional[str]=None
    image: Optional[str]=None
    category: str
    type: Optional[str]=None
    admin_id: uuid.UUID
    status_alias: Optional[str]=None
    created_at: datetime.time
    updated_at: datetime.time
    is_active: bool


class ReadCommunities(BaseModel):
    community_id: Optional[uuid.UUID]=None
    name: str
    description: Optional[str]=None
    image: Optional[str]=None
    category: str
    type: Optional[str]=None
    admin_id: uuid.UUID
    status_alias: Optional[str]=None
    created_at: datetime.time
    updated_at: datetime.time
    is_active: bool
    class Config:
        from_attributes = True


class User(BaseModel):
    user_id: uuid.UUID
    name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    country_code: Optional[str]=None
    google_id: Optional[str]=None
    apple_id: Optional[str]=None
    created_at: str
    updated_at: str
    gender: Optional[str]=None
    last_login: Optional[datetime.time]=None
    user_avatar: Optional[str]=None
    is_blocked: bool
    password: Optional[str]=None
    password_reset_token: Optional[str]=None
    password_reset_expires: Optional[datetime.time]=None
    email_verified: Optional[bool]=None
    last_password_change: Optional[datetime.time]=None
    id: Optional[int]=None
    streak: Optional[int]=None


class ReadUser(BaseModel):
    user_id: uuid.UUID
    name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    country_code: Optional[str]=None
    google_id: Optional[str]=None
    apple_id: Optional[str]=None
    created_at: str
    updated_at: str
    gender: Optional[str]=None
    last_login: Optional[datetime.time]=None
    user_avatar: Optional[str]=None
    is_blocked: bool
    password: Optional[str]=None
    password_reset_token: Optional[str]=None
    password_reset_expires: Optional[datetime.time]=None
    email_verified: Optional[bool]=None
    last_password_change: Optional[datetime.time]=None
    id: Optional[int]=None
    streak: Optional[int]=None
    class Config:
        from_attributes = True


class Attraction(BaseModel):
    name: str
    url: str
    event_id: uuid.UUID


class ReadAttraction(BaseModel):
    name: str
    url: str
    event_id: uuid.UUID
    class Config:
        from_attributes = True


class UserBucketlist(BaseModel):
    user_id: Optional[uuid.UUID]=None
    event_id: Optional[uuid.UUID]=None
    has_booked: Optional[bool]=None
    booked_time: Optional[datetime.time]=None
    created_at: datetime.time


class ReadUserBucketlist(BaseModel):
    user_id: Optional[uuid.UUID]=None
    event_id: Optional[uuid.UUID]=None
    has_booked: Optional[bool]=None
    booked_time: Optional[datetime.time]=None
    created_at: datetime.time
    class Config:
        from_attributes = True


class UserReward(BaseModel):
    user_id: uuid.UUID
    reward_id: uuid.UUID
    reward_value: int
    creted_at: datetime.time
    updated_at: datetime.time
    is_visible: bool


class ReadUserReward(BaseModel):
    user_id: uuid.UUID
    reward_id: uuid.UUID
    reward_value: int
    creted_at: datetime.time
    updated_at: datetime.time
    is_visible: bool
    class Config:
        from_attributes = True


class Reward(BaseModel):
    reward_id: Optional[uuid.UUID]=None
    name: str
    alias: str
    reward_on: str
    value: str
    frequency: int
    img_url: str
    creted_at: datetime.time
    updated_at: datetime.time
    reward_type: Optional[str]=None
    earn_bonus: Optional[str]=None
    sub_description: Optional[str]=None
    is_active: bool


class ReadReward(BaseModel):
    reward_id: Optional[uuid.UUID]=None
    name: str
    alias: str
    reward_on: str
    value: str
    frequency: int
    img_url: str
    creted_at: datetime.time
    updated_at: datetime.time
    reward_type: Optional[str]=None
    earn_bonus: Optional[str]=None
    sub_description: Optional[str]=None
    is_active: bool
    class Config:
        from_attributes = True


class QuestionMaster(BaseModel):
    type: str
    question: str
    status: str
    created_at: datetime.time
    updated_at: datetime.time
    created_by: Optional[str]=None
    updated_by: Optional[str]=None
    is_active: bool
    min_range: Optional[int]=None
    max_range: Optional[int]=None


class ReadQuestionMaster(BaseModel):
    type: str
    question: str
    status: str
    created_at: datetime.time
    updated_at: datetime.time
    created_by: Optional[str]=None
    updated_by: Optional[str]=None
    is_active: bool
    min_range: Optional[int]=None
    max_range: Optional[int]=None
    class Config:
        from_attributes = True


class UserSessions(BaseModel):
    session_id: str
    user_id: Optional[uuid.UUID]=None
    device_type: str
    device_id: Optional[str]=None
    app_version: Optional[str]=None
    os_version: Optional[str]=None
    access_token: Optional[str]=None
    refresh_token: Optional[str]=None
    ip_address: Optional[str]=None
    user_agent: Optional[str]=None
    location: Optional[str]=None
    login_time: datetime.time
    last_activity: datetime.time
    expiration_time: Optional[datetime.time]=None
    status: str
    created_at: datetime.time
    updated_at: datetime.time


class ReadUserSessions(BaseModel):
    session_id: str
    user_id: Optional[uuid.UUID]=None
    device_type: str
    device_id: Optional[str]=None
    app_version: Optional[str]=None
    os_version: Optional[str]=None
    access_token: Optional[str]=None
    refresh_token: Optional[str]=None
    ip_address: Optional[str]=None
    user_agent: Optional[str]=None
    location: Optional[str]=None
    login_time: datetime.time
    last_activity: datetime.time
    expiration_time: Optional[datetime.time]=None
    status: str
    created_at: datetime.time
    updated_at: datetime.time
    class Config:
        from_attributes = True


class CommunityUsers(BaseModel):
    community_id: uuid.UUID
    user_id: uuid.UUID
    created_at: datetime.time
    updated_at: datetime.time
    blocked: Optional[bool]=None


class ReadCommunityUsers(BaseModel):
    community_id: uuid.UUID
    user_id: uuid.UUID
    created_at: datetime.time
    updated_at: datetime.time
    blocked: Optional[bool]=None
    class Config:
        from_attributes = True


class PostComments(BaseModel):
    comment_id: Optional[uuid.UUID]=None
    post_id: uuid.UUID
    user_id: uuid.UUID
    comment: str
    status_alias: str
    created_at: datetime.time
    updated_at: datetime.time


class ReadPostComments(BaseModel):
    comment_id: Optional[uuid.UUID]=None
    post_id: uuid.UUID
    user_id: uuid.UUID
    comment: str
    status_alias: str
    created_at: datetime.time
    updated_at: datetime.time
    class Config:
        from_attributes = True


class PostsLike(BaseModel):
    user_id: uuid.UUID
    post_id: uuid.UUID
    reaction_alias: Optional[str]=None


class ReadPostsLike(BaseModel):
    user_id: uuid.UUID
    post_id: uuid.UUID
    reaction_alias: Optional[str]=None
    class Config:
        from_attributes = True


class UserEvents(BaseModel):
    user_id: uuid.UUID
    event_id: uuid.UUID
    created_at: datetime.time
    updated_at: datetime.time


class ReadUserEvents(BaseModel):
    user_id: uuid.UUID
    event_id: uuid.UUID
    created_at: datetime.time
    updated_at: datetime.time
    class Config:
        from_attributes = True


class UserSurvey(BaseModel):
    created_at: datetime.time
    updated_at: datetime.time
    user_id: uuid.UUID
    question_id: int
    answer_id: Optional[int]=None


class ReadUserSurvey(BaseModel):
    created_at: datetime.time
    updated_at: datetime.time
    user_id: uuid.UUID
    question_id: int
    answer_id: Optional[int]=None
    class Config:
        from_attributes = True




class PostUser(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    country_code: Optional[str]=None
    google_id: Optional[str]=None
    apple_id: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    gender: Optional[str]=None
    last_login: Optional[str]=None
    user_avatar: Optional[str]=None
    is_blocked: Optional[bool]=None
    password: Optional[str]=None
    password_reset_token: Optional[str]=None
    password_reset_expires: Optional[str]=None
    email_verified: Optional[bool]=None
    last_password_change: Optional[str]=None
    id: Optional[int]=None
    streak: Optional[int]=None

    class Config:
        from_attributes = True



class PostCrmUsers(BaseModel):
    crm_id: Optional[Any]=None
    name: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    recovery_number: Optional[str]=None
    designation: Optional[str]=None
    department: Optional[str]=None
    role: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_blocked: Optional[bool]=None

    class Config:
        from_attributes = True



class PutCrmUsersId(BaseModel):
    id: Optional[int]=None
    crm_id: Optional[Any]=None
    name: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    recovery_number: Optional[str]=None
    designation: Optional[str]=None
    department: Optional[str]=None
    role: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_blocked: Optional[bool]=None

    class Config:
        from_attributes = True

