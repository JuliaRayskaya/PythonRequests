def test_get_users_correct_status(get_employees):
    response = get_employees()
    print(response.json())
    assert response.status == 200


def test_get_users_content(get_employees):
    response = get_employees()
    employees = response.json()
    assert isinstance(employees, list)
    for employee in employees:
        assert "id" in employee
        assert "firstName" in employee
        assert "lastName" in employee
        assert "email" in employee
        assert "dob" in employee