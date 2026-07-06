import mysql.connector

# Connect to MySQL Server
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="lego"
)

cur = conn.cursor()

# Create Database
cur.execute("CREATE DATABASE IF NOT EXISTS employee_db")

# Select Database
cur.execute("USE employee_db")

# Create Table
cur.execute("""
CREATE TABLE IF NOT EXISTS employees (
    id VARCHAR(10) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    contact VARCHAR(10) NOT NULL,
    email VARCHAR(100) NOT NULL,
    position VARCHAR(100) NOT NULL,
    salary FLOAT NOT NULL,
    employee_category VARCHAR(10) NOT NULL
)
""")

conn.commit()


def generate_employee_id():
    cur.execute("SELECT COUNT(*) FROM employees")
    count = cur.fetchone()[0]

    return f'EM{count + 1:03d}'


def add_data():
    eid = generate_employee_id()

    name = input('Enter Name: ').strip()

    # Validating Phone no.
    while True:
        contact = input('Enter Contact no.: ').strip()

        if contact.isdigit() and len(contact) == 10:
            break

        print('INVALID ENTRY FOR PHONE NUMBER!!')
        print('Please try again.\n')

    email = input('Enter Email: ').strip()
    position = input('Enter Position: ').strip()

    # Validating Salary
    while True:
        salary = input('Enter Salary: ').strip()

        try:
            salary = float(salary)
            break

        except ValueError:
            print('Please enter a valid salary.\n')

    Emp_cat = ['TEMPORARY', 'PROBATION', 'PERMANENT']
    employee_category = ''

    while True:
        print('Select Employee Category:- ')
        print('1. TEMPORARY')
        print('2. PROBATION')
        print('3. PERMANENT')
        ch = input('Enter option:')

        if ch.isdigit() and ch in ['1', '2', '3']:
            break

        print('INVALID INPUT!!')
        print('Please try again.\n')

    if ch == '1':
        employee_category = Emp_cat[0]
    elif ch == '2':
        employee_category = Emp_cat[1]
    elif ch == '3':
        employee_category = Emp_cat[2]

    query = """
    INSERT INTO employees
    (id, name, contact, email, position, salary, employee_category)
    VALUES (%s, %s, %s, %s, %s, %s, %s)
    """

    values = (eid, name, contact, email, position, salary, employee_category)

    cur.execute(query, values)

    conn.commit()

    print('\nEmployee Added Successfully!')
    print(f'Employee ID: {eid}')


def show_data():
    eid = input('\nEnter Employee ID: ').upper()

    query = "SELECT * FROM employees WHERE id = %s"

    cur.execute(query, (eid,))

    row = cur.fetchone()

    if row:
        att = ['ID', 'Name', 'Contact no.', 'Email', 'Position', 'Salary', 'Employee Category']

        print('\nEmployee Details:\n')

        for i in range(len(att)):
            print(f'{att[i]}: {row[i]}')

    else:
        print('\nEmployee ID not found.')

def update_data():
    eid = input('\nEnter Employee ID: ').upper()

    # Check if employee exists
    cur.execute(
        "SELECT * FROM employees WHERE id = %s",
        (eid,)
    )

    row = cur.fetchone()

    if not row:
        print('\nEmployee ID not found.')
        return

    while True:
        print('\nWhat do you want to update?')
        print('1. Name')
        print('2. Contact no.')
        print('3. Email')
        print('4. Position')
        print('5. Salary')
        print('6. Employee Category')

        ch = input('Enter choice: ')

        fields = {
            '1': 'name',
            '2': 'contact',
            '3': 'email',
            '4': 'position',
            '5': 'salary',
            '6': 'employee_category'
        }

        if ch in fields:
            break
        print('\nInvalid Choice!')    

    column = fields[ch]

    while True:
        new_value = input(f'Enter new {column}: ').strip()

        # Validation for contact number
        if column == 'contact':
            if new_value.isdigit() and len(new_value) == 10:
                break
            print('\nInvalid Phone Number!')
            print('Please try again.\n')

        # Validation for salary
        if column == 'salary':
            try:
                new_value = float(new_value)
                break
            except ValueError:
                print('Please enter a valid salary.\n')
                print('Please try again.\n')
        
        else:
            break

    query = f"""
    UPDATE employees
    SET {column} = %s
    WHERE id = %s
    """

    cur.execute(query, (new_value, eid))

    conn.commit()

    print('\nData Updated Successfully!')

def delete_data():
    eid = input('\nEnter Employee ID to delete: ').upper()

    # Check if employee exists
    cur.execute(
        "SELECT * FROM employees WHERE id = %s",
        (eid,)
    )

    row = cur.fetchone()

    if not row:
        print('\nEmployee ID not found.')
        return

    print('\nEmployee Found:')
    print(f'Name: {row[1]}')
    print(f'Position: {row[4]}')

    confirm = input('\nAre you sure you want to delete this employee? (Y/N): ').upper()

    if confirm == 'Y':

        cur.execute(
            "DELETE FROM employees WHERE id = %s",
            (eid,)
        )

        conn.commit()

        print('\nEmployee Deleted Successfully!')

    else:
        print('\nDeletion Cancelled.')

# Main Program
def main():
    while True:
        print('\n===== EMPLOYEE MANAGEMENT SYSTEM =====')
        print('1. Add Employee')
        print('2. Show Employee')
        print('3. Update Employee')
        print('4. Delete Employee')
        print('5. Exit')

        ch = input('Enter your choice: ')

        if ch == '1':
            add_data()
        
        elif ch == '2':
            show_data()
        
        elif ch == '3':
            update_data()
        
        elif ch == '4':
            delete_data()
        
        elif ch == '5':
            print('\nExiting Program...')
            break
        
        else:
            print('\nInvalid Choice!')

if __name__ == '__main__':
    main()

cur.close()
conn.close()