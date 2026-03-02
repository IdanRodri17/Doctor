from db import get_session
from models import Department
from utils import get_valid_int, get_non_empty, print_table, get_optional_int


def create_department():
    """Create a new department"""
    name = get_non_empty("  Name: ")
    floor = get_valid_int("  Floor number: ", min_val=0, max_val=20)
    head = input("  Head doctor name (or Enter to skip): ").strip() or None
    phone = input("  Phone extension (or Enter to skip): ").strip() or None

    with get_session() as session:
        dept = Department(
            name=name, floor_number=floor, head_doctor_name=head, phone_ext=phone
        )
        session.add(dept)

    print(f"  ✅ Department '{name}' created successfully.")


def list_departments():
    """List all departments"""
    print("\n── All Departments ──")
    with get_session() as session:
        depts = session.query(Department).all()
        rows = [
            (
                d.id,
                d.name,
                d.floor_number,
                d.head_doctor_name or "-",
                d.phone_ext or "-",
            )
            for d in depts
        ]
    print_table(["ID", "Name", "Floor", "Head Doctor", "Phone"], rows)


def get_department_by_id():
    """get a department by ID"""
    dept_id = get_valid_int("  Department ID: ", min_val=1)
    with get_session() as session:
        dept = session.get(Department, dept_id)
        if not dept:
            print(f"  ⚠ No department found with ID {dept_id}")
            return
        print(f"\n  Department #{dept.id}")
        print(f"  Name:        {dept.name}")
        print(f"  Floor:       {dept.floor_number}")
        print(f"  Head Doctor: {dept.head_doctor_name or '—'}")
        print(f"  Phone Ext:   {dept.phone_ext or '—'}")
        print(f"  Doctors:     {len(dept.doctors)}")


def update_department():
    """Update an existing department"""
    dept_id = get_valid_int("  Department ID to update: ", min_val=1)
    with get_session() as session:
        dept = session.get(Department, dept_id)
        if not dept:
            print(f"  ⚠ No department found with ID {dept_id}")
            return

        print(f"  Current: {dept.name} (Floor {dept.floor_number})")
        print("  (Press Enter to keep current value)\n")

        name = input(f"  Name [{dept.name}]: ").strip()
        floor = get_optional_int(
            f"  Floor [{dept.floor_number}]: ", min_val=0, max_val=20
        )

        if floor is not None:
            dept.floor_number = floor

        if name:
            dept.name = name

    print("  ✅ Department updated!")


def delete_department():
    """Delete a department by ID"""
    dept_id = get_valid_int("  Department ID to delete: ", min_val=1)
    with get_session() as session:
        dept = session.get(Department, dept_id)
        if not dept:
            print(f"  ⚠ Department #{dept_id} not found")
            return

        if dept.doctors:
            print(f"  ⚠ Cannot delete — {len(dept.doctors)} doctors")
            print(f"    are assigned to {dept.name}")
            return

        confirm = (
            input(f"  Are you sure you want to delete '{dept.name}'? (y/N): ")
            .strip()
            .lower()
        )
        if confirm == "y":
            session.delete(dept)
            print("  ✅ Department deleted.")
        else:
            print("  ❌ Deletion cancelled.")
