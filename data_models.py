from pydantic import BaseModel
from typing import Optional
import re

class PersonalData(BaseModel):
    full_name: Optional[str] = None
    email_address: Optional[str] = None
    mobile_number: Optional[str] = None
    aadhaar_number: Optional[str] = None
    address: Optional[str] = None
    date_of_birth: Optional[str] = None
    occupation: Optional[str] = None

class MaskedPersonalData(BaseModel):
    full_name: Optional[str] = None
    email_address: Optional[str] = None
    mobile_number: Optional[str] = None
    aadhaar_number: Optional[str] = None
    address: Optional[str] = None
    date_of_birth: Optional[str] = None
    occupation: Optional[str] = None

    

    @classmethod
    def from_personal_data(cls, data: PersonalData):
        """Create Masked version of personal Data"""
        return cls(
            full_name = data.full_name,
            email_address=cls._mask_email(data.email_address) if data.email_address else None,
            mobile_number = cls._mask_phone(data.mobile_number) if data.mobile_number else None,
            aadhaar_number = cls._mask_aadhaar(data.aadhaar_number) if data.aadhaar_number else None,
            address = cls._mask_address(data.address) if data.address else None,
            date_of_birth = data.date_of_birth,
            occupation=data.occupation
        )
    
    @staticmethod
    def _mask_email(email: str) -> str:
        """Mask Email"""
        if '@' in email:
            username, domain = email.split('@', 1)
            masked_username = username[:2] + "*" * (len(username) - 2)
            return f"{masked_username}@{domain}"
        return email
    
    @staticmethod
    def _mask_phone(phone: str) -> str:
        "mask phone"
        # Remove any NON digit characters fro processing
        digits_only = re.sub(r'[^\d]', '', phone)
        if len(digits_only) >= 6:
            # keep first 3 and last 4 digits
            masked = phone[:6] + "*" * 3 + phone[-4:]
            return masked
        return phone
    
    @staticmethod
    def _mask_aadhaar(aadhaar: str) -> str:
        """Mask Aadhaar: 1234-****-9012"""
        return re.sub(r'(\d{4})[- ]?(\d{4})[- ]?(\d{4})', r'\1-****-\3', aadhaar)
    
    @staticmethod
    def _mask_address(address: str) -> str:
        """Mask sensitive parts of address"""
        # Split by commas and mask middle parts
        parts = address.split(',')
        if len(parts) > 2:
            masked_parts = [parts[0]] + ['***' for _ in parts[1:-1]] + [parts[-1]]
            return ', '.join(masked_parts)
        return address