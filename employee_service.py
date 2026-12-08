import re
from decimal import Decimal, InvalidOperation
from database import execute


def clean(value, label, limit=100):
    value = value.strip()
    if not value or len(value) > limit:
        raise ValueError(f'{label} must contain 1–{limit} characters.')
    return value


def money(value, positive=False):
    try:
        amount = Decimal(value.strip())
        if not amount.is_finite() or amount < 0 or amount > Decimal('9999999999.99') or (positive and amount == 0):
            raise ValueError('Enter a valid positive increment or non-negative salary within the allowed range.')
        if amount != amount.quantize(Decimal('0.01')):
            raise ValueError('Use at most two decimal places.')
        return amount
    except InvalidOperation:
        raise ValueError('Enter a valid monetary amount.') from None


def add_employee(name, email, department, designation, salary):
    name = clean(name, 'Name')
    email = clean(email, 'Email', 150).lower()
    if not re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+', email):
        raise ValueError('Enter a valid email address.')
    execute('INSERT INTO employees (name,email,department,designation,salary) VALUES (%s,%s,%s,%s,%s)', (name,email,clean(department,'Department'),clean(designation,'Designation'),money(salary)))


def remove_employee(employee_id):
    if not execute('DELETE FROM employees WHERE id=%s', (employee_id,)):
        raise ValueError('Employee no longer exists.')


def promote_employee(employee_id, designation, increment):
    if not execute('UPDATE employees SET designation=%s, salary=salary+%s WHERE id=%s', (clean(designation,'Designation'),money(increment,True),employee_id)):
        raise ValueError('Employee no longer exists.')


def display_employees(search=''):
    term = '%' + search.strip() + '%'
    return execute('SELECT id,name,email,department,designation,salary FROM employees WHERE name LIKE %s OR email LIKE %s OR department LIKE %s OR designation LIKE %s ORDER BY id', (term,)*4, fetch=True)
