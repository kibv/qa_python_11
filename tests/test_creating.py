from api.ad_module import ListingAPI
from data.data import ResponseStatus as RS, ListingData


class TestCreate:

    def test_create_created_successfully(self, token, image_file):
        response = ListingAPI.create(token, ListingData.LISTING_DATA, image_file)
        assert response.status_code == RS.CREATED and response.json()['id'] > 0
