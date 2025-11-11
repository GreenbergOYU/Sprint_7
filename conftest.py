import pytest
import helpers
import api_methods
import data

@pytest.fixture
def courier_data():
    courier_data = helpers.generate_courier_data()
    yield courier_data
    helpers.delete_courier(courier_data)

@pytest.fixture
def courier_login_data():
    courier_login_data = helpers.generate_courier_data(create_courier=True)
    yield courier_login_data
    helpers.delete_courier(courier_login_data)