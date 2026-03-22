def test_get_employee(get_employee_by_id):
    employee = get_employee_by_id(employee_id=1).json()
    print(employee)
    assert "id" in employee
    assert "firstName" in employee
    assert "lastName" in employee
    assert "email" in employee
    assert "dob" in employee


def test_get_incorrect_employee(get_employee_by_id):
    response = get_employee_by_id(employee_id=0)
    print(response.text())
    assert response.status == 404
    assert "Employee not found with ID 0" in response.text()