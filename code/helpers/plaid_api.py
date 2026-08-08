# personal_budget_tool/code/helpers/plaid_api.py

from plaid.api_client import ApiClient
from plaid.api import plaid_api
from plaid.configuration import Configuration
from plaid.model.link_token_create_request import LinkTokenCreateRequest
from plaid.model.link_token_create_request_user import LinkTokenCreateRequestUser
from plaid.model.products import Products
from plaid.model.country_code import CountryCode
from plaid.api_client import ApiClient



def create_link_token(
    host,
    access_token,
    client_id,
    secret,
    scopes,
    country_codes,
    redirect_uri,
    state
):
    """Wrapper for calling Plaid API /link/token/create endpoint."""
    plaidConfig = Configuration(
        host = host,
        api_key = {
            "cliendId": client_id,
            "secret": secret
       }
    )
    products = [Products(x) for x in scopes]
    countryCodes = [CountryCode(x) for x in country_codes]
    api_client = ApiClient(configuration=plaidConfig)
    client = plaid_api.PlaidApi(api_client)
    linkTokenRequest = LinkTokenCreateRequest(
        user= LinkTokenCreateRequestUser("client_user_id" = "ao_personal_finance_data_broker")
        "client_name" = "ao_personal_finance_data_broker"
        "products": producrts,
        "country_codes": countryCodes,
        "language": "en-US",
        "client_name": "Personal Budget Tool",
    )
    createLinkResponse = client.link_token_create(linkTokenRequest)    
    print(createLinkResponse)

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

