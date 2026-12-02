from dataclasses import dataclass
from typing import NamedTuple, Protocol
import sys


# Task 1 and 5
class Customer:
    def __init__(self, name: str, email: str, phone: str):
        self.name = name.strip()
        self.email = email.strip().casefold()
        self.phone = phone.strip()

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Customer):
            return NotImplemented
        return self.email == other.email

    def __hash__(self) -> int:
        return hash(self.email)

    def __repr__(self) -> str:
        return f"Customer(name={self.name!r}, email={self.email!r})"

    def __str__(self) -> str:
        return f"{self.name} <{self.email}>"

    @classmethod
    def from_csv_line(cls, line: str) -> "Customer":
        parts: list[str] = [part.strip() for part in line.split(",")]
        if len(parts) != 3 or not cls.valid_email(parts[1]):
            raise ValueError("Expected: name,email,phone with a valid email.")
        return cls(parts[0], parts[1], parts[2])

    @staticmethod
    def valid_email(email: str) -> bool:
        cleaned: str = email.strip()
        return "@" in cleaned and "." in cleaned.rsplit("@", 1)[-1]


# Task 2
@dataclass(frozen=True)
class CustomerData:
    name: str
    email: str
    phone: str = "Not provided"


class CustomerTuple(NamedTuple):
    name: str
    email: str
    phone: str = "Not provided"


# Task 3
def clean_name(full_name: str) -> tuple[str, str]:
    parts: list[str] = full_name.strip().split()
    first_name: str = parts[0].title() if parts else ""
    last_name: str = " ".join(parts[1:]).title() if len(parts) > 1 else ""
    return first_name, last_name


def mask_phone(phone: str) -> str:
    cleaned: str = phone.strip()
    if len(cleaned) <= 4:
        return "*" * len(cleaned)
    return "*" * (len(cleaned) - 4) + cleaned[-4:]


# Task 4
class Notifier(Protocol):
    def send(self, message: str) -> str:
        ...


class EmailNotifier:
    def send(self, message: str) -> str:
        return f"Email sent: {message}"


class SmsNotifier:
    def send(self, message: str) -> str:
        return f"SMS sent: {message}"


def notify_user(notifier: Notifier, message: str) -> None:
    print(f"{notifier.send(message)}")




def main() -> None:
    print("CUSTOMER MASTER DE-DUPLICATION")
    print("-" * 55)

    customers: list[Customer] = [
        Customer("Asha", "ASHA@example.com", "9876543210"),
        Customer("Bala", "bala@example.com", "9123456780"),
        Customer("Asha Kumar", "asha@example.com", "9000011111"),
        Customer("Charan", "charan@example.com", "9988776655")
    ]

    unique_customers: set[Customer] = set(customers)
    print(f"Records received: {len(customers)}")
    print(f"Unique customers: {len(unique_customers)}")
    for customer in sorted(unique_customers, key=lambda item: item.email):
        print(f"{customer}")

    print("\nVALUE OBJECT COMPARISON")
    frozen_customer: CustomerData = CustomerData("Asha", "asha@example.com")
    tuple_customer: CustomerTuple = CustomerTuple("Asha", "asha@example.com")
    print(f"Frozen dataclass: {frozen_customer}")
    print(f"NamedTuple: {tuple_customer}")
    print(f"Dataclass size: {sys.getsizeof(frozen_customer)} bytes")
    print(f"NamedTuple size: {sys.getsizeof(tuple_customer)} bytes")
    try:
        frozen_customer.name = "New Name"
    except (AttributeError, TypeError):
        print("Frozen dataclass: modification blocked")
    try:
        tuple_customer.name = "New Name"
    except AttributeError:
        print("NamedTuple: modification blocked")
    print(f"Default phone: {frozen_customer.phone}")

    print("\nSTRING CLEANING")
    first_name, last_name = clean_name("  aSHA   kumar  ")
    original: str = "  Hello  "
    cleaned: str = original.strip()
    print(f"Cleaned name: {first_name} {last_name}")
    print(f"Masked phone: {mask_phone(' 9876543210 ')}")
    print(f"Original string: '{original}'")
    print(f"After strip: '{cleaned}'")
    print(f"Original unchanged: {original != cleaned}")
    text_one: str = sys.intern("customer")
    text_two: str = sys.intern("customer")
    print(f"Interned strings share identity: {text_one is text_two}")

    print("\nPROTOCOL NOTIFIERS")
    notify_user(EmailNotifier(), "Your profile was updated.")
    notify_user(SmsNotifier(), "Your OTP is 1234.")

    print("\nALTERNATIVE CONSTRUCTOR AND VALIDATION")
    new_customer: Customer = Customer.from_csv_line(
        " Divya , DIVYA@example.com , 9000090000 "
    )
    print(f"Created from CSV: {new_customer}")
    print(f"Email valid: {Customer.valid_email(new_customer.email)}")


if __name__ == "__main__":
    main()
