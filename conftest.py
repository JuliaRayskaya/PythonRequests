import pytest
from playwright.sync_api import sync_playwright
import config


@pytest.fixture(scope="session")
def api_context():
    with (sync_playwright() as p):
        context = p.request.new_context(base_url=config.BASE_URL)
        yield context
        context.dispose()


@pytest.fixture
def get_employees(api_context):
    def _get_employees(**kwargs):
        response = api_context.get(
            "/api/v1/employees",
            **kwargs
        )
        return response
    return _get_employees


@pytest.fixture
def get_employee_by_id(api_context):
    def _get_employee_by_id(employee_id, **kwargs):
        response = api_context.get(
            f"/api/v1/employees/{employee_id}",
            **kwargs
        )
        return response
    return _get_employee_by_id


@pytest.fixture
def create_employee(api_context):
    def _create_employee(**kwargs):
        response = api_context.post(
            "/api/v1/employees",
            **kwargs
        )
        return response
    return _create_employee


@pytest.fixture
def new_employee():
    return {
        "firstName": "John",
        "lastName": "Doe",
        "email": "john.doe@test.com",
        "dob": "1990-01-15"
    }


@pytest.fixture
def update_employee(api_context):
    def _update_employee(employee_id, **kwargs):
        response = api_context.put(
            f"/api/v1/employees/{employee_id}",
            **kwargs
        )
        return response
    return _update_employee


@pytest.fixture
def delete_employee(api_context):
    def _delete_employee(employee_id, **kwargs):
        response = api_context.delete(
            f"/api/v1/employees/{employee_id}",
            **kwargs
        )
        return response
    return _delete_employee


@pytest.fixture
def get_employees_auth(api_context):
    def _get_employees_auth(token=None, **kwargs):
        headers = {}
        if token is not None:
            headers["Authorization"] = f"Bearer {token}"

        if "headers" in kwargs:
            headers.update(kwargs.pop("headers"))

        response = api_context.get(
            "/api/v1/simulate/get/employees",
            headers=headers,
            **kwargs
        )
        return response
    return _get_employees_auth


@pytest.fixture
def post_token(api_context):
    response = api_context.post("/api/v1/simulate/token", data=config.SET_TOKEN)
    return response.json()["token"]

