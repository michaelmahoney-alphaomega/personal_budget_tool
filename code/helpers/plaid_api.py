from plaid.api_client import ApiClient
from plaid.api import plaid_api
from plaid.configuration import Configuration
from plaid.model.link_token_create_request import LinkTokenCreateRequest
from plaid.model.link_token_create_request_user import LinkTokenCreateRequestUser
from plaid.model.products import Products
from plaid.model.link_token_transactions import LinkTokenTransactions
from plaid.model.country_code import CountryCode
from plaid.api_client import ApiClient

def create_link_token(
    environment,
    client_id,
    secret,
    transaction_history: int = 365,
    access_token = None,
    scopes = [],
    country_codes = ["US"],
    redirect_uri = None,
    state = None
):
    """Wrapper for calling Plaid API /link/token/create endpoint."""
    print(client_id)
    print(secret)
    plaidAppConfig = Configuration(
        host = environment,
        api_key = {
            "clientId": client_id,
            "secret": secret
       }
    )
    products = [Products(x) for x in scopes]
    countryCodes = [CountryCode(x) for x in country_codes]
    api_client = ApiClient(configuration=plaidAppConfig)
    client = plaid_api.PlaidApi(api_client)
    linkTokenRequest = LinkTokenCreateRequest(
        user = LinkTokenCreateRequestUser(client_user_id = "ao_personal_finance_data_broker"),
        client_name = "ao_personal_finance_data_broker",
        products = products,
        transactions = LinkTokenTransactions(days_requested = transaction_history),
        country_codes = countryCodes,
        language = "en",
    )
    createLinkResponse = client.link_token_create(linkTokenRequest)    
    return createLinkResponse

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

