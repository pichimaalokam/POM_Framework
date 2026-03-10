# SauceDemo POM Framework
This is a project which tests login, add-to-cart and checkout flow as well as negative testing functionality on SauceDemo website

## Page Object Model
This is structured using Page Object Model that separates page interactions from test logic into two folders, pages and tests.

## pages
The pages folder contains six page files, login page, inventory page, cart page, info page, overview page and complete page, each file holding locators and actions for that page

## tests
The tests folder contains three test files, complete checkout and negative testing, as well as conftest file which handles browser setup and teardown.


**complte checkout**: This test logs into SauceDemo site with valid credentials, adds a product to cart, fills in user details and then places the order verifying the order status message matches the provided text

**negative testing**: This test logs in with invalid credentials verifying the error message matches the expected text

## How to Run:

python3 -m pytest tests/ -v