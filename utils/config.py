class Config:
    url = "https://saucedemo.com"
    valid_username = "standard_user"
    valid_password = "secret_sauce"
    expected_product_title = "Products"

    negative_login_data = [
           ("locked_out_user", "secret_sauce", "Epic sadface: Sorry, this user has been locked out."),
           ("wrong_user", "secret_sauce", "Epic sadface: Username and password do not match any user in this service"),
           ("standard_user", "", "Epic sadface: Password is required"),
           ("", "secret_sauce", "Epic sadface: Username is required")
    ]