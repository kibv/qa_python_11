from api.ad_module import ListingAPI
from data.data import ResponseStatus as RS, ResponseMessage as RM


class TestDelete:

    def test_delete_successfully_deleted(self, token, listing_id):
        response = ListingAPI.delete(token, listing_id)
        assert response.status_code == RS.OK and response.json()['message'] == RM.LISTING_DELETED_SUCCESSFULLY
