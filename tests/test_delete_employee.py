import pytest


def test_delete_employee_status(get_employees, create_employee, delete_employee, new_employee):
    create_employee(data=new_employee)
    response = get_employees().json()
    emp_id = 0
    for employee in response:
        if employee["email"] == new_employee["email"]:
            emp_id = employee["id"]
            print(emp_id)
    response = delete_employee(emp_id)
    print(response.text)
    assert response.status in [200, 204]


@pytest.mark.parametrize("employee_id", [99999, -1, 0])
def test_delete_wrong_employee(delete_employee, employee_id):
    response = delete_employee(employee_id)
    print(response.text)
    assert response.status == 404







