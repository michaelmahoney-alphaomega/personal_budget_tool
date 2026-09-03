from plaid.api import plaid_api
from plaid.api_client import ApiClient
from plaid.configuration import Configuration

from plaid.model.country_code import CountryCode
from plaid.model.products import Products

from plaid.model.link_token_create_request import (
    LinkTokenCreateRequest
)

from plaid.model.link_token_create_request_user import (
    LinkTokenCreateRequestUser
)

from plaid.model.link_token_transactions import (
    LinkTokenTransactions
)

from plaid.model.item_public_token_exchange_request import (
    ItemPublicTokenExchangeRequest
)


def _get_client(
    environment: str,
    client_id: str,
    secret: str
):
    configuration = Configuration(
        host=environment,
        api_key={
            "clientId": client_id,
            "secret": secret
        }
    )

    return plaid_api.PlaidApi(
        ApiClient(configuration)
    )


def create_link_token(
    environment,
    client_id,
    secret,
    transaction_history=365,
    scopes=None,
    country_codes=None,
    redirect_uri=None,
):

    scopes = scopes or []
    country_codes = country_codes or ["US"]

    client = _get_client(
        environment,
        client_id,
        secret
    )

    products = [
        Products(product)
        for product in scopes
    ]

    countries = [
        CountryCode(country)
        for country in country_codes
    ]

    request = LinkTokenCreateRequest(
        user=LinkTokenCreateRequestUser(
            client_user_id="ao_personal_finance_data_broker"
        ),
        client_name="ao_personal_finance_data_broker",
        products=products,
        country_codes=countries,
        transactions=LinkTokenTransactions(
            days_requested=transaction_history
        ),
        language="en"
    )

    if redirect_uri:
        request.redirect_uri = redirect_uri

    response = client.link_token_create(
        request
    )

    return response.to_dict()


def exchange_public_token_for_access_token(
    environment,
    client_id,
    secret,
    public_token
):
    client = _get_client(
        environment,
        client_id,
        secret
    )

    request = ItemPublicTokenExchangeRequest(
        public_token=public_token
    )

    response = client.item_public_token_exchange(
        request
    )

    return response["access_token"]