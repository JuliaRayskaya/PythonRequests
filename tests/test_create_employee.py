def test_create_employee(create_employee, get_employees, new_employee):
    response = create_employee(data=new_employee)
    assert response.status in [200, 201]

    get_response = get_employees()
    emp_list = get_response.json()
    emails = [emp["email"] for emp in emp_list]
    assert "john.doe@test.com" in emails


def test_empty_body(create_employee):
    response = create_employee(data={})
    assert response.status == 400


def test_create_not_json_body(create_employee):
    response = create_employee(
        data="text",
        headers={"Content-Type": "text/plain"}
    )
    assert response.status == 415


def test_incorrect_body(create_employee):
    response = create_employee(
        data={
            "firstName": "John",
            "lastName": "Doe",
            "email": "john.doe@test.com",
            "dob": "text"
        }
    )
    assert response.status == 400