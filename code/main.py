import json, yaml
import os

from helpers import plaid_api

if os.path.exists('./config.yaml'):
    with open('config.yaml', 'r') as yaml_file:
        config = yaml.safe_load(yaml_file)
elif os.path.exists('./config.json'):
    with open('config.json', 'r') as json_file:
        config = json.load(json_file)
else:
    print("ERROR: Neither config.yaml nor config.json exists. Exiting.")
    exit()
print(config)

plaidConfig = config["plaid_api"]
print(plaidConfig["country_codes"])

def main():
    
    createLinkResponse = plaid_api.create_link_token(
        environment = plaidConfig["base_url"],
        access_token=None,
        client_id = os.environ.get(plaidConfig["client_id"]),
        secret=os.environ.get(plaidConfig["client_secret"]),
        scopes = plaidConfig["scopes"],
        country_codes=plaidConfig['country_codes'],
        redirect_uri=plaidConfig['redirect_uri'],
        state=None,
    )

    print(createLinkResponse)

    return 0

if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print(f"An error occurred: {e}")
        # Log the error using a logging module
        