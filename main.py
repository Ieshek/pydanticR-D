from pydantic import BaseModel, Field, field_validator
from typing import Optional, List
from datetime import date

# address model
class Address(BaseModel):
    street: str 
    city: str 
    pincode: int  


# main user model
class User(BaseModel):
    first_name: str  
    last_name: str
    full_name: str = Field(alias="fullName")  
    email: str
    phone: Optional[str] = None  
    age: int
    registered_at: date
    skills: List[str]
    address: Address    # nested model

    @field_validator("age")
    def validate_age(cls, value):
        if value < 18:
            raise ValueError("User must be at least 18 years old")
        return value

    @field_validator("skills")
    def validate_skills(cls, value):
        if not value:
            raise ValueError("Must contain at least 1 skill")
        return value


# example input data
input_data = {
    "first_name": "Sachin",
    "last_name": "Kharat",
    "fullName": "Sachin Kharat",
    "email": "sachin@example.com",
    "age": "20",
    "phone": "4597895955",
    "registered_at": "2024-12-01",
    "skills": ["python"],
    "address": {
        "street": "Palm Avenue",
        "city": "Mumbai",
        "pincode": 400001
    }
}

# 1️⃣ Address alag se validate
address_obj = Address.model_validate(input_data["address"])

# 2️⃣ User model create using validated address
input_data["address"] = address_obj
user = User.model_validate(input_data)

print(user.model_dump(by_alias=True))
