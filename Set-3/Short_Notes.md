# Attendance Report Generator – Short Notes

## Run

```bash
python Attendance_Report_Generator.py
```

No external packages are required. Python 3.10 or later is recommended.

## Task coverage

1. `Learner` and `Course` implement `__eq__()` and `__hash__()`. Their objects are used as dictionary keys. Equal objects use the same identifying value and therefore have matching hashes.
2. The report uses `center()`, `ljust()`-style alignment through f-string format widths, and percentage formatting with `.2f`.
3. `split()` parses pipe-separated records. Each line is validated; malformed lines are reported and skipped.
4. `AttendanceRecord` uses `@dataclass(frozen=True)`. Attempting to change a field raises an error because the object is immutable.
5. `Learner.valid_learner_id()` is a static validation method. `Learner.from_dict()` is a class method that creates a learner from dictionary data.

## Sample input format

```text
L101|Asha|2024-03-01|P
L102|Bala|2024-03-01|A
```

The fields are learner ID, learner name, date in `YYYY-MM-DD` format, and attendance status (`P` or `A`).

## String immutability and dunder methods

Python strings are immutable. Methods such as `strip()` and `upper()` return new strings; they do not modify the original string.

- `__eq__()` defines how two objects are compared.
- `__hash__()` provides a hash value so objects can be dictionary keys.
- `__repr__()` provides a developer-friendly representation of an object.

For reliable dictionary keys, objects that compare equal must return the same hash. The identifying fields used for hashing should not be changed while the objects are keys.
