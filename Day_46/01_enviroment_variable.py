# 1. What are Environment Variables?
#    --Environment variables are values stored outside your Python program that your application can access when it runs.

import os

# api_key = os.getenv("API_KEY")

# api_key = "my_secret_api_key"
# print(api_key)

# import os

# for key, value in os.environ.items():
#     print(key, "=", value)

username = os.getenv("USERNAME")

print("Username:", username)

app_name = os.getenv("APP_NAME", "My Python App")

print(app_name)