# personal_budget_tool/code/helpers/plaid_api.py

from plaid.api_client import ApiClient
from plaid.api import plaid_api
from plaid.configuration import Configuration

plaidConfig = Configuration(
    host = "https://sandbox.plaid.com/",
    api_key = {
        "cliendId": sandbox_client_id,
        "secret": sandbox_client_secret
   }
)

api_client = ApiClient(configuration=plaidConfig)
client = plaid_api.PlaidApi(api_client)
BASE_URL = "https://sandbox.plaid.com/"


def create_link_token():
    """Wrapper for calling Plaid API /link/token/create endpoint."""
    response = client.link_token_create.create(
        {
            "user": {"client_user_id": "user-id"},
        "products": ["auth"],
        "country_codes": ["US"],
        "language": "en-US",
        "client_name": "Personal Budget Tool",
    }
    )
    return response.json()

def get_auth_data(access_token):
    """Wrapper for calling Plaid API /auth/get endpoint."""
    response = plaid_client.Auth.get(access_token)
    return response.json()

def get_financial_transactions(access_token, institution_code):
    """Wrapper for calling Plaid API /transactions/get endpoint."""
    response = plaid_client.Transactions.get(
        access_token,
        options={"include_personal_finance_category": True}
    )
    return response.json()

if __name__ == "__main__":
    link_response = create_link_token()
    print(link_response)

