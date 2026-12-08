import json
import requests
from getpass import getpass

requests.packages.urllib3.disable_warnings()

api_url = "https://10.0.0.4/restconf/data/ietf-interfaces:interfaces"

headers = {
    "Accept": "application/yang-data+json",
    "Content-type": "application/yang-data+json"
}

basicauth = ("cisco", getpass("Password: "))

resp = requests.get(api_url, auth=basicauth, headers=headers, verify=False)

print(resp)
print(json.dumps(resp.json(), indent=2))
