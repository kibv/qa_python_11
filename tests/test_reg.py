from api.auth_module import UserAPI
from data.data import ResponseMessage as RM, ResponseStatus as RS


class TestRegistration:

    def test_registration_fields_registered_successfully(self, generate_user_data):
        response = UserAPI.registration(generate_user_data['email'], generate_user_data['password'])
        assert response.status_code == RS.CREATED and response.json()['user']['id'] > 0

    def test_registration_existing_user_data_not_registered(self, generate_user_data, signup_user):
        response = UserAPI.registration(generate_user_data['email'], generate_user_data['password'])
        assert response.status_code == RS.BAD_REQUEST and response.json()['message'] == RM.EXISTING_USER_SIGNUP
