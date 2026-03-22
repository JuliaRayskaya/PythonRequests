import pytest


def test_update_employee_status(update_employee):
    response = update_employee(
        employee_id=1,
        data={
            "firstName": "Updated",
            "lastName": "Name",
            "email": "updated@test.com",
            "dob": "1990-01-15"
        }
    )
    assert response.status == 204


def test_update_employee_verify_by_get(update_employee, get_employee_by_id):
    update_employee(
        employee_id=1,
        data={
            "firstName": "Verified",
            "lastName": "Update",
            "email": "verified@test.com",
            "dob": "1985-05-20"
        }
    )

    response = get_employee_by_id(employee_id=1)
    employee = response.json()

    assert employee["firstName"] == "Verified"
    assert employee["lastName"] == "Update"
    assert employee["email"] == "verified@test.com"


@pytest.mark.skip(reason="Returns 500 instead of 400")
def test_update_invalid_email(update_employee):
    response = update_employee(
        employee_id=1,
        data={
            "firstName": "John",
            "lastName": "Doe",
            "email": "not-an-email",
            "dob": "1990-01-15"
        }
    )
    print(response.text)
    assert response.status == 400


def test_update_invalid_dob(update_employee):
    response = update_employee(
        employee_id=1,
        data={
            "firstName": "John",
            "lastName": "Doe",
            "email": "john@test.com",
            "dob": "invalid-date"
        }
    )
    assert response.status == 400


def test_update_not_json(update_employee):
    response = update_employee(
        employee_id=1,
        data="plain text",
        headers={"Content-Type": "text/plain"}
    )
    assert response.status in [400, 415]


@pytest.mark.parametrize("employee_id", [99999, -1, 0])
def test_update_invalid_ids_404(update_employee, employee_id):
    response = update_employee(
        employee_id=employee_id,
        data={
            "firstName": "John",
            "lastName": "Doe",
            "email": "john@test.com",
            "dob": "1990-01-15"
        }
    )
    assert response.status == 404


@pytest.mark.skip(reason="Returns 500 instead of 400")
@pytest.mark.parametrize("data, description", [
    ({}, "empty body"),
    ({"firstName": "John"}, "missing fields"),
    ({"firstName": "", "lastName": "", "email": "", "dob": ""}, "empty strings"),
    ({"firstName": 123, "lastName": True, "email": None, "dob": []}, "wrong types"),
])
def test_update_invalid_data_400(update_employee, data, description):
    response = update_employee(employee_id=1, data=data)
    assert response.status == 400, f"Failed for: {description}"