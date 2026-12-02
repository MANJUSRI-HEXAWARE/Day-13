# Customer Master De-duplication – Demonstration and Notes

## Run

```bash
python Customer_Master_Deduplication.py
```

Python 3.10 or later is recommended. No external packages are needed.

## Demonstration

The program creates four customer records. Two records use the same email with different letter casing, so the `set` treats them as one customer.

Expected key results:

- Records received: **4**
- Unique customers: **3**
- The duplicate `asha@example.com` is removed.
- Both `CustomerData` (frozen dataclass) and `CustomerTuple` (NamedTuple) reject field changes.
- String cleaning shows the original string remains unchanged.
- Interned strings created with `sys.intern()` share identity.
- Email and SMS notifiers work through the same `Notifier` protocol without inheriting from it.
- `from_csv_line()` creates a customer and `valid_email()` checks the email format.

## Notes

### `__eq__` and `__hash__`

The customer email is stripped and case-normalised with `casefold()` when the object is created. Equality compares this normalised email. Hashing uses the same email value.

**Consistency rule:** if two objects are equal, they must have the same hash. Therefore, `__eq__` and `__hash__` must use the same normalised field. This allows a set to remove duplicate customers reliably. Do not change the email after inserting a customer into a set, because changing a hashed field can make set lookup unreliable.

### Frozen dataclass versus NamedTuple

| Feature | Frozen dataclass | NamedTuple |
|---|---|---|
| Mutable? | No | No |
| Fields | Named attributes | Named tuple fields |
| Default value | `phone="Not provided"` | `phone="Not provided"` |
| Typical use | Immutable data object | Lightweight tuple-like record |
| Memory | Includes normal instance storage unless slots are used | Tuple-based, often compact |

The program prints shallow `sys.getsizeof()` values for the current Python runtime. These are implementation-dependent and do not include all referenced objects, so they are not a universal memory benchmark.

### String cleaning and interning

Strings are immutable. `strip()` returns a cleaned string and does not change the original. `split()` separates a full name, `casefold()` normalises email case, and `mask_phone()` hides all but the last four digits. `sys.intern()` places equal strings in the intern table; the demonstration uses `is` to show the shared object identity.

### Protocol

`Notifier` describes the required `send()` method. `EmailNotifier` and `SmsNotifier` satisfy that structure without inheriting from `Notifier`. This is structural typing (duck typing).

### Alternative constructors

`Customer.from_csv_line()` is a class method that builds a customer from one CSV-style line. `Customer.valid_email()` is a static method because it validates an email without needing a customer object.

