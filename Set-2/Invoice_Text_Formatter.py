from dataclasses import dataclass
from typing import Final, Protocol
from io import StringIO
from time import perf_counter


TAX_RATE: Final[float] = 0.18


class Printable(Protocol):
    def to_text(self) -> str:
        ...


@dataclass
class InvoiceLine:
    description: str
    quantity: int
    unit_price: float

    @property
    def amount(self) -> float:
        return self.quantity * self.unit_price

    def __str__(self) -> str:
        return f"{self.description} x {self.quantity}"

    def __repr__(self) -> str:
        return (f"InvoiceLine(description={self.description!r}, "
                f"quantity={self.quantity!r}, unit_price={self.unit_price!r})")


class Invoice:
    def __init__(self, invoice_number: str, customer: str, lines: list[InvoiceLine]):
        self.invoice_number = invoice_number
        self.customer = customer
        self.lines = lines

    @property
    def subtotal(self) -> float:
        return sum(line.amount for line in self.lines)

    @property
    def tax(self) -> float:
        return self.subtotal * TAX_RATE

    @property
    def total(self) -> float:
        return self.subtotal + self.tax

    def to_text(self) -> str:
        template: str = f"""
==============================================================
                         ABC COMPANY
                         SALES INVOICE
==============================================================
Invoice No : {self.invoice_number}
Customer   : {self.customer}
--------------------------------------------------------------
{'ITEM':<30}{'QTY':>6}{'UNIT PRICE':>15}{'AMOUNT':>15}
--------------------------------------------------------------
"""
        rows: list[str] = [
            f"{line.description:<30}{line.quantity:>6}"
            f"{line.unit_price:>15,.2f}{line.amount:>15,.2f}"
            for line in self.lines
        ]
        return (
            template
            + "\n".join(rows)
            + f"""

--------------------------------------------------------------
{'Subtotal':>51} ₹{self.subtotal:>12,.2f}
{'Tax (18%)':>51} ₹{self.tax:>12,.2f}
{'GRAND TOTAL':>51} ₹{self.total:>12,.2f}
==============================================================
"""
        )

    def __str__(self) -> str:
        return f"Invoice {self.invoice_number} for {self.customer}: ₹{self.total:,.2f}"

    def __repr__(self) -> str:
        return (f"Invoice(invoice_number={self.invoice_number!r}, "
                f"customer={self.customer!r}, lines={self.lines!r})")


# Task 5
class InvoicePrinter:
    def to_text(self) -> str:
        return "Invoice printer is ready."


class ReportPrinter:
    def to_text(self) -> str:
        return "Monthly report printer is ready."


def build_with_plus(lines: list[InvoiceLine]) -> str:
    result: str = ""
    for line in lines:
        result += f"{line.description},{line.quantity},{line.unit_price:.2f}\n"
    return result


def build_with_join(lines: list[InvoiceLine]) -> str:
    parts: list[str] = [
        f"{line.description},{line.quantity},{line.unit_price:.2f}\n"
        for line in lines
    ]
    return "".join(parts)


def build_with_stringio(lines: list[InvoiceLine]) -> str:
    output: StringIO = StringIO()
    for line in lines:
        output.write(f"{line.description},{line.quantity},{line.unit_price:.2f}\n")
    return output.getvalue()


def measure(function, lines: list[InvoiceLine]) -> tuple[str, float]:
    start: float = perf_counter()
    result: str = function(lines)
    elapsed: float = perf_counter() - start
    return result, elapsed


def main() -> None:
    print("INVOICE TEXT FORMATTER")
    print("=" * 62)

    invoice_lines: list[InvoiceLine] = [
        InvoiceLine("Laptop", 2, 55000.00),
        InvoiceLine("Wireless Mouse", 3, 850.00),
        InvoiceLine("Keyboard", 1, 2200.00),
        InvoiceLine("USB-C Adapter", 4, 650.00)
    ]

    invoice: Invoice = Invoice("INV-1001", "Manju Stores", invoice_lines)

    # Task 1
    large_data: list[InvoiceLine] = [
        InvoiceLine(f"Item {number}", 1, 10.0 + number)
        for number in range(1, 1001)
    ]
    plus_text, plus_time = measure(build_with_plus, large_data)
    join_text, join_time = measure(build_with_join, large_data)
    io_text, io_time = measure(build_with_stringio, large_data)

    print("\nBUILD TIME FOR 1,000 LINE ITEMS")
    print(f"{'Method':<18}{'Time (seconds)':>18}{'Characters':>16}")
    print("-" * 52)
    print(f"{'+=':<18}{plus_time:>18.6f}{len(plus_text):>16}")
    print(f"{'join()':<18}{join_time:>18.6f}{len(join_text):>16}")
    print(f"{'StringIO':<18}{io_time:>18.6f}{len(io_text):>16}")

    # Task 2
    print("\nSAMPLE INVOICE")
    print(invoice.to_text())

    # Task 3
    print("OBJECT STRING REPRESENTATIONS")
    print(f"str(invoice): {invoice}")
    print(f"repr(invoice): {invoice!r}")
    print(f"str(line): {invoice_lines[0]}")
    print(f"repr(line): {invoice_lines[0]!r}")

    # Task 4
    print("\nTAX RATE")
    print(f"Tax rate: {TAX_RATE:.0%}")
    print("TAX_RATE is declared Final; a static type checker flags reassignment.")

    # Task 5
    print("\nPROTOCOL EXAMPLES")
    printers: list[Printable] = [InvoicePrinter(), ReportPrinter()]
    for printer in printers:
        print(f"{printer.to_text()}")


if __name__ == "__main__":
    main()
