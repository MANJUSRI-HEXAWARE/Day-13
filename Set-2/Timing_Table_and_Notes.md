# Invoice Text Formatter – Timing Table and Notes

## Run

```bash
python Invoice_Text_Formatter.py
```

The program uses only the Python standard library.

## Timing table

When the program runs, it measures the time taken by `+=`, `''.join()` and `io.StringIO` to build text for 1,000 line items. It prints the measured time in seconds and the resulting character count.

| Method | How it builds the text |
|---|---|
| `+=` | Repeatedly appends each line to a string |
| `join()` | Builds a list of lines and joins them once |
| `StringIO` | Writes each line to an in-memory text stream |

The actual timings depend on the computer and Python version. `join()` and `StringIO` are generally better choices for building larger text outputs than repeated concatenation.

## Sample invoice output

The program prints an aligned invoice containing:

- Invoice number and customer
- Item description, quantity, unit price and line amount
- Subtotal, 18% tax and grand total
- Currency symbol `₹` and comma-separated amounts

The sample rates and items are demonstration values.

## `__str__` and `__repr__`

- `__str__` gives a readable, user-friendly description, used by `print(invoice)`.
- `__repr__` gives a developer-oriented representation, shown by `repr(invoice)` and `!r`.

## `typing.Final`

`TAX_RATE` is declared as `Final[float]`. Python does not stop reassignment while the program runs; `Final` is checked by static type checkers.

To see the expected type-checker error, run:

```bash
python -m pip install mypy
mypy final_type_check_demo.py
```

Expected diagnostic: `Cannot assign to final name "TAX_RATE"`. The reassignment is deliberately placed in a separate demonstration file so the main invoice program still runs successfully.

## Protocol

`Printable` requires a `to_text()` method. `InvoicePrinter` and `ReportPrinter` both provide that method without inheriting from `Printable`, demonstrating structural typing.
