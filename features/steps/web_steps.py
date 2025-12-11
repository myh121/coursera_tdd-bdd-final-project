from behave import when, then
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@when('I visit the "Home Page"')
def step_impl(context):
    context.driver.get("http://localhost:5000")

@when('I set the "{element_name}" to "{text}"')
def step_impl(context, element_name, text):
    element_id = element_name.lower()
    element = context.driver.find_element(By.ID, element_id)
    element.clear()
    element.send_keys(text)

@when('I press the "{button_text}" button')
def step_impl(context, button_text):
    button = context.driver.find_element(By.XPATH, f"//button[normalize-space()='{button_text}']")
    button.click()

@when('I click the "{button_text}" button on the "{card_text}" card')
def step_impl(context, button_text, card_text):
    xpath = f"//div[contains(@class,'card') and contains(.,'{card_text}')]//button[contains(text(),'{button_text}')]"
    button = context.driver.find_element(By.XPATH, xpath)
    button.click()

@when('I change the "{field_name}" to "{text}"')
def step_impl(context, field_name, text):
    field_id = field_name.lower()
    field = context.driver.find_element(By.ID, field_id)
    field.clear()
    field.send_keys(text)

@when('I confirm the delete')
def step_impl(context):
    alert = context.driver.switch_to.alert
    alert.accept()

@then('I should see "{text}" in the results')
def step_impl(context, text):
    found = WebDriverWait(context.driver, 10).until(
        EC.text_to_be_present_in_element((By.TAG_NAME, "body"), text)
    )
    assert found

@then('I should not see "{text}" in the results')
def step_impl(context, text):
    found = text in context.driver.page_source
    assert not found

@then('I should see "{text}" in the product details')
def step_impl(context, text):
    found = WebDriverWait(context.driver, 10).until(
        EC.text_to_be_present_in_element((By.TAG_NAME, "body"), text)
    )
    assert found