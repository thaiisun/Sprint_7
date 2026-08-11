import requests
import allure
import pytest
from data import ResponseMessages
from urls import Urls
from helpers import create_random_courier_data


class TestCourierCreate:

    @allure.title('Проверка успешного создания аккаунта курьера с валидными данными')
    @allure.description('Happy path. Проверяются код и тело ответа.')
    def test_create_courier_account_success(self, courier_data):
        response = requests.post(Urls.COURIER_CREATE, json=courier_data)

        assert response.status_code == 201
        assert response.json() == {'ok': True}

    @allure.title('Проверка получения ошибки при повторном использовании логина для создания курьера')
    @allure.description('Проверяются код и тело ответа.')
    def test_create_courier_account_login_taken_conflict(self, created_courier):
        response = requests.post(Urls.COURIER_CREATE, json=created_courier)

        assert response.status_code == 409
        assert response.json()['message'] == ResponseMessages.COURIER_LOGIN_ALREADY_EXISTS

    @allure.title('Проверка получения ошибки при создании курьера с пустым обязательным полем')
    @allure.description('В тест по очереди передаются наборы данных с пустым логином или паролем. '
                        'Проверяются код и тело ответа.')
    @pytest.mark.parametrize('empty_field', ['login', 'password'])
    def test_create_courier_account_with_empty_required_field(self, empty_field):
        payload = create_random_courier_data()
        payload[empty_field] = ''
        response = requests.post(Urls.COURIER_CREATE, json=payload)

        assert response.status_code == 400
        assert response.json()['message'] == ResponseMessages.NOT_ENOUGH_DATA_TO_CREATE_COURIER
