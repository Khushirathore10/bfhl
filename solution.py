import requests

url = "https://bfhldevapigw.healthrx.co.in/hiring/generateWebhook/PYTHON"

data = {
    "name": "Khushi Rathore",
    "regNo": "0827CS231132",
    "email": "khushirathore76@gmail.com"
}

res = requests.post(url, json=data)
# print(res.status_code)
result = res.json()
print(result)

webhook_url = result["webhook"]
token = result["accessToken"]
# print(token)

sql = "SELECT c.CUSTOMER_ID, c.NAME, c.CITY, c.PHONE_NUMBER FROM CUSTOMERS c LEFT JOIN ORDERS o ON c.CUSTOMER_ID = o.CUSTOMER_ID WHERE o.CUSTOMER_ID IS NULL"

headers = {"Authorization": token}
body = {"finalQuery": sql}

final_res = requests.post(webhook_url, json=body, headers=headers)
print(final_res.status_code)
print(final_res.text)
