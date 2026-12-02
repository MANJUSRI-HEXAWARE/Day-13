from dataclasses import dataclass
from datetime import date


# Task 1
class Learner:
    def __init__(self, learner_id: str, name: str):
        if not self.valid_learner_id(learner_id):
            raise ValueError("Invalid learner ID.")
        self.learner_id = learner_id
        self.name = name.strip()

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Learner):
            return NotImplemented
        return self.learner_id == other.learner_id

    def __hash__(self) -> int:
        return hash(self.learner_id)

    def __repr__(self) -> str:
        return f"Learner({self.learner_id!r}, {self.name!r})"

    @staticmethod
    def valid_learner_id(learner_id: str) -> bool:
        return learner_id.startswith("L") and learner_id[1:].isdigit()

    @classmethod
    def from_dict(cls, data: dict[str, str]) -> "Learner":
        return cls(data["learner_id"], data["name"])


class Course:
    def __init__(self, course_code: str, title: str):
        self.course_code = course_code.strip().upper()
        self.title = title.strip()

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Course):
            return NotImplemented
        return self.course_code == other.course_code

    def __hash__(self) -> int:
        return hash(self.course_code)

    def __repr__(self) -> str:
        return f"Course({self.course_code!r}, {self.title!r})"


# Task 4
@dataclass(frozen=True)
class AttendanceRecord:
    learner_id: str
    learner_name: str
    attendance_date: date
    status: str


# Task 3
def parse_attendance_line(line: str) -> AttendanceRecord:
    parts: list[str] = line.strip().split("|")
    if len(parts) != 4:
        raise ValueError("Expected 4 fields: learner_id|name|date|P/A.")

    learner_id: str = parts[0].strip()
    name: str = parts[1].strip()
    attendance_date: date = date.fromisoformat(parts[2].strip())
    status: str = parts[3].strip().upper()

    if not Learner.valid_learner_id(learner_id):
        raise ValueError("Invalid learner ID.")
    if not name:
        raise ValueError("Learner name cannot be empty.")
    if status not in ("P", "A"):
        raise ValueError("Status must be P or A.")

    return AttendanceRecord(learner_id, name, attendance_date, status)


def main() -> None:
    print("ATTENDANCE REPORT GENERATOR")
    print("=" * 64)

    # Task 1
    learner_one: Learner = Learner("L101", "Asha")
    learner_two: Learner = Learner("L101", "Asha Kumar")
    course_one: Course = Course("py101", "Python Basics")
    course_two: Course = Course("PY101", "Python Programming")

    learner_dict: dict[Learner, str] = {learner_one: "Present"}
    course_dict: dict[Course, int] = {course_one: 30}

    print("\nDICTIONARY KEY DEMONSTRATION")
    print(f"Same learner ID means equal: {learner_one == learner_two}")
    print(f"Learner dictionary lookup: {learner_dict[learner_two]}")
    print(f"Same course code means equal: {course_one == course_two}")
    print(f"Course dictionary lookup: {course_dict[course_two]}")

    # Task 3
    raw_lines: list[str] = [
        "L101|Asha|2024-03-01|P",
        "L102|Bala|2024-03-01|A",
        "L103|Charan|2024-03-01|P",
        "wrong-line",
        "L104|Divya|2024-03-01|X",
        "L105|Ezhil|2024-03-01|P"
    ]
    records: list[AttendanceRecord] = []
    malformed: list[str] = []

    for line in raw_lines:
        try:
            records.append(parse_attendance_line(line))
        except ValueError as error:
            malformed.append(line)
            print(f"Malformed line: {line} ({error})")

    # Task 2
    present_count: int = sum(record.status == "P" for record in records)
    total_count: int = len(records)
    percentage: float = (present_count / total_count * 100) if total_count else 0.0

    print("\nATTENDANCE REPORT")
    print("=" * 64)
    print("TRAINING DEPARTMENT".center(64))
    print("DAILY ATTENDANCE".center(64))
    print("-" * 64)
    print(f"{'Learner ID':<14}{'Learner Name':<22}{'Date':<16}{'Status':>10}")
    print("-" * 64)

    for record in records:
        print(
            f"{record.learner_id:<14}"
            f"{record.learner_name:<22}"
            f"{record.attendance_date.isoformat():<16}"
            f"{record.status:>10}"
        )

    print("-" * 64)
    print(f"{'Present':<20}: {present_count}")
    print(f"{'Total valid records':<20}: {total_count}")
    print(f"{'Attendance percentage':<20}: {percentage:>6.2f}%")
    print(f"{'Malformed lines':<20}: {len(malformed)}")

    # Task 4
    print("\nIMMUTABLE RECORD DEMONSTRATION")
    if records:
        try:
            records[0].status = "A"
        except (AttributeError, TypeError):
            print("Modification blocked: AttendanceRecord is frozen.")

    # Task 5
    print("\nLEARNER VALIDATION AND CLASS METHOD")
    print(f"L101 is valid: {Learner.valid_learner_id('L101')}")
    learner_from_dict: Learner = Learner.from_dict(
        {"learner_id": "L106", "name": "Farah"}
    )
    print(f"Created from dictionary: {learner_from_dict!r}")


if __name__ == "__main__":
    main()
