import json
import os
import threading
import webbrowser

import uvicorn
import yaml

from helpers import plaid_api
from helpers.web_auth import (
    create_app,
    AuthState
)


if os.path.exists("./config.yaml"):

    with open( "config.yaml", "r") as yaml_file:

        config = yaml.safe_load( yaml_file)

elif os.path.exists("./config.json"):
    with open( "config.json", "r") as json_file:

        config = json.load(
            json_file
        )

else:
    print( "ERROR: Neither config file exists.")
    raise SystemExit(1)


plaid_config = config["plaid_api"]

def main():

    environment = plaid_config["base_url"]
    client_id = os.environ.get( plaid_config["client_id"])
    secret = os.environ.get( plaid_config["client_secret"])
    state = AuthState()

    def create_link_token():

        response = plaid_api.create_link_token(
            environment=environment,
            client_id=client_id,
            secret=secret,
            scopes=plaid_config["scopes"],
            country_codes=plaid_config[ "country_codes" ],
            redirect_uri=plaid_config.get( "redirect_uri")
        )

        return response["link_token"]

    def exchange_public_token( public_token):

        return plaid_api.exchange_public_token_for_access_token(
            environment=environment,
            client_id=client_id,
            secret=secret,
            public_token=public_token
        )

    app = create_app(
        create_link_token_callback=create_link_token,
        exchange_public_token_callback=exchange_public_token,
        state=state
    )

    server_thread = threading.Thread(
        target=lambda: uvicorn.run(
            app,
            host="127.0.0.1",
            port=8000,
            log_level="info"
        ),
        daemon=True
    )

    server_thread.start()

    webbrowser.open( "http://127.0.0.1:8000")

    print( "Waiting for Plaid authentication...")

    state.completed.wait()

    print( "Authentication complete.")

    print( f"Access Token: {state.access_token}")

    return state.access_token


if __name__ == "__main__":
    main()