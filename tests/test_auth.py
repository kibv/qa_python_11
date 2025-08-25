from api.auth_module import UserAPI
from data.data import ResponseStatus as RS


class TestAuthentication:

    def test_authentication_all_fields_registered_successfully(self, generate_user_data, signup_user):
        response = UserAPI.authentication(generate_user_data['email'], generate_user_data['password'])
        assert response.status_code == RS.CREATED and response.json()['user']['id'] > 0
