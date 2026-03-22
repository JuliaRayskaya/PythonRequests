import pytest


def test_get_with_valid_token(get_employees_auth, post_token):
    response = get_employees_auth(token=post_token)
    assert response.status == 200


def test_get_with_valid_token_returns_list(get_employees_auth, post_token):
    response = get_employees_auth(token=post_token)
    data = response.json()
    assert isinstance(data, list)


def test_get_with_valid_token_has_fields(get_employees_auth, post_token):
    response = get_employees_auth(post_token)
    data = response.json()

    for employee in data:
        assert "id" in employee
        assert "firstName" in employee
        assert "lastName" in employee
        assert "email" in employee
        assert "dob" in employee


def test_get_with_valid_token_correct_types(get_employees_auth, post_token):
    response = get_employees_auth(post_token)
    employee = response.json()[0]

    assert isinstance(employee["id"], int)
    assert isinstance(employee["firstName"], str)
    assert isinstance(employee["lastName"], str)
    assert isinstance(employee["email"], str)
    assert isinstance(employee["dob"], str)


@pytest.mark.parametrize("token, expected_status", [
    ("", 401),
    ("invalid_token", 401)
])
def test_wrong_token(get_employees_auth, token, expected_status):
    response = get_employees_auth(token=token)
    assert response.status == expected_status


