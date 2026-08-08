import json, yaml
import os.path

if os.path.exists('./config.yaml'):
    config = yaml.safe_load('./config.yaml')
elif os.path.exists('./config.json'):
    with open('config.json', 'r') as json_file:
        config = json.load(json_file)
else:
    print("ERROR: Neither config.yaml nor config.json exists. Exiting.")
    exit()

def main():
    
    pass

if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print(f"An error occurred: {e}")
        # Log the error using a logging module
        