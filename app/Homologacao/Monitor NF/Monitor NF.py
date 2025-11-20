import requests
from requests.exceptions import ConnectionError

url = 'https://www.sef.go.gov.br/nfe2/services/NfeConsulta4'

try:
    response = requests.get(url)
    response.raise_for_status()  # Will raise an exception for HTTP error codes
except ConnectionError as e:
    print("Connection error occurred:", e)
except Exception as e:
    print("An error occurred:", e)
