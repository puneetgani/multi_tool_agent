from pydantic import BaseModel, Field, EmailStr
from typing import Optional, List
from enum import Enum
from datetime import date


class Gender(str, Enum):
    MALE = "male"
    FEMALE = "female"
    OTHER = "other"
    PREFER_NOT_TO_SAY = "prefer_not_to_say"


class InsuranceType(str, Enum):
    PRIVATE = "private"
    MEDICARE = "medicare"
    MEDICAID = "medicaid"
    SELF_PAY = "self_pay"
    OTHER = "other"


class EmergencyContact(BaseModel):
    name: str = Field(..., description="Full name of emergency contact")
    relationship: str = Field(..., description="Relationship to patient")
    phone: str = Field(..., description="Phone number of emergency contact")


class Insurance(BaseModel):
    insurance_type: InsuranceType = Field(..., description="Type of insurance")
    provider_name: Optional[str] = Field(None, description="Name of insurance provider")
    policy_number: Optional[str] = Field(None, description="Insurance policy number")
    group_number: Optional[str] = Field(None, description="Insurance group number")
    subscriber_name: Optional[str] = Field(None, description="Name of the insurance subscriber")
    subscriber_relationship: Optional[str] = Field(None, description="Relationship to the subscriber")


class MedicalHistory(BaseModel):
    allergies: List[str] = Field(default_factory=list, description="List of allergies")
    current_medications: List[str] = Field(default_factory=list, description="List of current medications")
    chronic_conditions: List[str] = Field(default_factory=list, description="List of chronic conditions")
    previous_surgeries: List[str] = Field(default_factory=list, description="List of previous surgeries")
    family_history: Optional[str] = Field(None, description="Relevant family medical history")


class PatientInformation(BaseModel):
    first_name: str = Field(..., description="Patient's first name")
    last_name: str = Field(..., description="Patient's last name")
    date_of_birth: date = Field(..., description="Patient's date of birth")
    gender: Gender = Field(..., description="Patient's gender")
    address: str = Field(..., description="Patient's address")
    city: str = Field(..., description="Patient's city")
    state: str = Field(..., description="Patient's state")
    zip_code: str = Field(..., description="Patient's ZIP code")
    phone: str = Field(..., description="Patient's phone number")
    email: Optional[str] = Field(None, description="Patient's email address")
    emergency_contact: EmergencyContact = Field(..., description="Patient's emergency contact")
    insurance: Insurance = Field(..., description="Patient's insurance information")
    medical_history: MedicalHistory = Field(default_factory=MedicalHistory, description="Patient's medical history")
    reason_for_visit: str = Field(..., description="Reason for the patient's visit")
    
    class Config:
        schema_extra = {
            "example": {
                "first_name": "John",
                "last_name": "Doe",
                "date_of_birth": "1980-01-01",
                "gender": "male",
                "address": "123 Main St",
                "city": "Anytown",
                "state": "CA",
                "zip_code": "12345",
                "phone": "555-123-4567",
                "email": "john.doe@example.com",
                "emergency_contact": {
                    "name": "Jane Doe",
                    "relationship": "Spouse",
                    "phone": "555-987-6543"
                },
                "insurance": {
                    "insurance_type": "private",
                    "provider_name": "Blue Cross",
                    "policy_number": "BC12345678",
                    "group_number": "GRP987654",
                    "subscriber_name": "John Doe",
                    "subscriber_relationship": "Self"
                },
                "medical_history": {
                    "allergies": ["Penicillin", "Peanuts"],
                    "current_medications": ["Lisinopril", "Metformin"],
                    "chronic_conditions": ["Hypertension", "Type 2 Diabetes"],
                    "previous_surgeries": ["Appendectomy (2010)"],
                    "family_history": "Father had heart disease, Mother had breast cancer"
                },
                "reason_for_visit": "Annual physical examination"
            }
        }


class PatientOnboardingState(BaseModel):
    """State object to track the patient onboarding process."""
    current_step: str = Field("introduction", description="Current step in the onboarding process")
    patient_info: Optional[PatientInformation] = Field(None, description="Collected patient information")
    completed_sections: List[str] = Field(default_factory=list, description="List of completed sections")
    partial_info: dict = Field(default_factory=dict, description="Partially collected information")
