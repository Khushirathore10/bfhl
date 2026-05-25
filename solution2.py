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

sql = """SELECT 
  o.ORDER_AMOUNT,
  CONCAT(c.FIRST_NAME, ' ', c.LAST_NAME) AS CUSTOMER_NAME,
  FLOOR(DATEDIFF(CURDATE(), c.JOIN_DATE) / 365) AS YEARS_AS_CUSTOMER,
  p.CATEGORY
FROM ORDERS o
JOIN CUSTOMERS c ON o.CUSTOMER_ID = c.CUSTOMER_ID
JOIN PRODUCTS p ON o.PRODUCT_ID = p.PRODUCT_ID
WHERE DAYOFWEEK(o.ORDER_DATE) IN (1, 7)
ORDER BY o.ORDER_AMOUNT DESC
LIMIT 1"""

headers = {"Authorization": token, "Content-Type": "application/json"}
body = {"finalQuery": sql}

final_res = requests.post(webhook_url, json=body, headers=headers)
print(final_res.status_code)
print(final_res.text)
