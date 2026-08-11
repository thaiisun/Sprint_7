import requests
import allure
import pytest
from data import ResponseMessages
from urls import Urls


class TestCourierLogin:

    @allure.title('Проверка успешной аутентификации курьера при вводе валидных данных')
    @allure.description('Happy path. Проверяются код и тело ответа.')
    def test_courier_login_success(self, created_courier):
        login_payload = {
            'login': created_courier['login'],
            'password': created_courier['password']
        }
        response = requests.post(Urls.COURIER_LOGIN, json=login_payload)

        assert response.status_code == 200
        assert 'id' in response.json()

    @allure.title('Проверка ошибки аутентификации курьера с неверным паролем')
    @allure.description('Курьер создаётся перед тестом. Проверяются код и тело ответа при неверном пароле.')
    def test_courier_login_with_wrong_password_not_found(self, created_courier):
        payload = {
            'login': created_courier['login'],
            'password': f'{created_courier["password"]}_wrong'
        }
        response = requests.post(Urls.COURIER_LOGIN, json=payload)

        assert response.status_code == 404
        assert response.json()['message'] == ResponseMessages.COURIER_ACCOUNT_NOT_FOUND

    @allure.title('Проверка ошибки аутентификации несуществующего курьера')
    @allure.description('Проверяются код и тело ответа при вводе несуществующей пары логин-пароль.')
    def test_courier_login_nonexistent_courier_not_found(self, created_courier):
        payload = {
            'login': f'{created_courier["login"]}_wrong',
            'password': created_courier['password']
        }
        response = requests.post(Urls.COURIER_LOGIN, json=payload)

        assert response.status_code == 404
        assert response.json()['message'] == ResponseMessages.COURIER_ACCOUNT_NOT_FOUND

    @allure.title('Проверка ошибки аутентификации курьера с пустым обязательным полем')
    @allure.description('Курьер создаётся перед тестом. В запросе по очереди передаётся пустой логин или пароль. '
                        'Проверяются код и тело ответа.')
    @pytest.mark.parametrize('empty_field', ['login', 'password'])
    def test_courier_login_with_empty_required_field_bad_request(self, created_courier, empty_field):
        payload = {
            'login': created_courier['login'],
            'password': created_courier['password']
        }
        payload[empty_field] = ''
        response = requests.post(Urls.COURIER_LOGIN, json=payload)

        assert response.status_code == 400
        assert response.json()['message'] == ResponseMessages.NOT_ENOUGH_DATA_TO_LOGIN
