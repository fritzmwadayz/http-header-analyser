import requests

print("""This is a simple script for analysing HTTP headers.\n
You simply provide a url and the script returns relevant information in an organized format.\n""")

url = input("Enter url:")

response = requests.head(url)

print(response)

headers = response.headers

for key, value in headers.items():
	print(f"{key}:\n{value}\n")