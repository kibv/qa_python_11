import random
import string


class Helper:
    @staticmethod
    def generate(param):
        if param == 'email':
            length = 6
            random_part = ''.join(random.choices(string.ascii_lowercase + string.digits, k=length))
            email_for_registration = 'test' + random_part + '@' + 'test.com'
            return email_for_registration
        else:
            length = 6
            password_for_registration = ''.join(random.choices(string.ascii_letters + string.digits, k=length))
            return password_for_registration


