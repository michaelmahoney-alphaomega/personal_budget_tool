import json, yaml
import os

from helpers import plaid_api

if os.path.exists('./config.yaml'):
    config = yaml.safe_load('./config.yaml')
elif os.path.exists('./config.json'):
    with open('config.json', 'r') as json_file:
        config = json.load(json_file)
else:
    print("ERROR: Neither config.yaml nor config.json exists. Exiting.")
    exit()

def main():
    sandboxClientId = os.environ.get("PLAID_SANDBOX_CLIENT_ID")
    sandboxClientSecret = os.environ.get("PLAID_SANDBOX_CLIENT_SECRET")

    plaid_api.
    pass

if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print(f"An error occurred: {e}")
        # Log the error using a logging module
        