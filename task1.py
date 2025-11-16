"""
Address Book Management System

This module implements an object-oriented address book system with the following entities:
- Field: Base class for record fields
- Name: Contact name field (required)
- Phone: Phone number field with validation (10 digits)
- Record: Contact record containing name and phones
- AddressBook: Collection of contact records

The system provides full CRUD functionality for managing contacts and their phone numbers.
"""

from collections import UserDict
import re
from typing import List, Optional


class Field:
    """Base class for record fields."""
    
    def __init__(self, value: str):
        """Initialize field with value."""
        self.value = value

    def __str__(self) -> str:
        """Return string representation of field value."""
        return str(self.value)


class Name(Field):
    """Class for storing contact name. Required field."""
    
    def __init__(self, value: str):
        """Initialize name field with validation."""
        if not value or not value.strip():
            raise ValueError("Name cannot be empty")
        super().__init__(value.strip())


class Phone(Field):
    """Class for storing phone number with format validation (10 digits)."""
    
    def __init__(self, value: str):
        """Initialize phone field with validation."""
        if not self._is_valid_phone(value):
            raise ValueError("Phone number must contain exactly 10 digits")
        super().__init__(value)
    
    @staticmethod
    def _is_valid_phone(phone: str) -> bool:
        """Validate phone number format (exactly 10 digits)."""
        # Remove all non-digit characters and check if exactly 10 digits
        digits_only = re.sub(r'\D', '', phone)
        return len(digits_only) == 10 and digits_only.isdigit()


class Record:
    """Class for storing contact information including name and phone list."""
    
    def __init__(self, name: str):
        """Initialize record with name and empty phone list."""
        self.name = Name(name)
        self.phones: List[Phone] = []

    def add_phone(self, phone: str) -> None:
        """Add phone number to the record."""
        phone_obj = Phone(phone)
        # Check if phone already exists
        if any(p.value == phone_obj.value for p in self.phones):
            raise ValueError(f"Phone number {phone} already exists for this contact")
        self.phones.append(phone_obj)

    def remove_phone(self, phone: str) -> None:
        """Remove phone number from the record."""
        # Find and remove the phone
        for i, p in enumerate(self.phones):
            if p.value == phone:
                self.phones.pop(i)
                return
        raise ValueError(f"Phone number {phone} not found")

    def edit_phone(self, old_phone: str, new_phone: str) -> None:
        """Edit existing phone number."""
        # Validate new phone first
        new_phone_obj = Phone(new_phone)
        
        # Find and replace the phone
        for p in self.phones:
            if p.value == old_phone:
                p.value = new_phone_obj.value
                return
        raise ValueError(f"Phone number {old_phone} not found")

    def find_phone(self, phone: str) -> Optional[str]:
        """Find phone number in the record."""
        for p in self.phones:
            if p.value == phone:
                return p.value
        return None

    def __str__(self) -> str:
        """Return string representation of the record."""
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"


class AddressBook(UserDict):
    """Class for storing and managing contact records."""
    
    def add_record(self, record: Record) -> None:
        """Add record to address book."""
        if record.name.value in self.data:
            raise ValueError(f"Contact {record.name.value} already exists")
        self.data[record.name.value] = record

    def find(self, name: str) -> Optional[Record]:
        """Find record by name."""
        return self.data.get(name)

    def delete(self, name: str) -> None:
        """Delete record by name."""
        if name not in self.data:
            raise ValueError(f"Contact {name} not found")
        del self.data[name]

    def __str__(self) -> str:
        """Return string representation of address book."""
        if not self.data:
            return "Address book is empty"
        return "\n".join(str(record) for record in self.data.values())


def demo():
    """Demonstration of the address book functionality."""
    print("=== Address Book Demo ===")
    
    # Створення нової адресної книги
    book = AddressBook()

    # Створення запису для John
    john_record = Record("John")
    john_record.add_phone("1234567890")
    john_record.add_phone("5555555555")

    # Додавання запису John до адресної книги
    book.add_record(john_record)

    # Створення та додавання нового запису для Jane
    jane_record = Record("Jane")
    jane_record.add_phone("9876543210")
    book.add_record(jane_record)

    # Виведення всіх записів у книзі
    print("\nAll records in the address book:")
    for name, record in book.data.items():
        print(record)

    # Знаходження та редагування телефону для John
    john = book.find("John")
    if john:
        john.edit_phone("1234567890", "1112223333")
        print(f"\nAfter editing John's phone: {john}")

    # Пошук конкретного телефону в записі John
    if john:
        found_phone = john.find_phone("5555555555")
        print(f"{john.name}: {found_phone}")

    # Видалення запису Jane
    book.delete("Jane")
    
    print(f"\nAfter deleting Jane:")
    for name, record in book.data.items():
        print(record)


if __name__ == "__main__":
    demo()