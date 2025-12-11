Feature: Product Catalog Administration

  Background:
    Given the following products
      | name   | description           | price | available | category   |
      | Apple  | Fresh red apple       | 1.99  | True      | FOOD       |
      | Banana | Yellow banana         | 0.79  | False     | FOOD       |
      | Hat    | Blue baseball cap     | 19.99 | True      | CLOTHS     |
      | Hammer | Steel claw hammer     | 29.99 | True      | TOOLS      |

  Scenario: List all products
    When I visit the "Home Page"
    And I press the "Search" button
    Then I should see "Apple" in the results
    And I should see "Hat" in the results
    And I should not see "Orange" in the results

  Scenario: Search by category
    When I visit the "Home Page"
    And I set the "Category" to "Food"
    And I press the "Search" button
    Then I should see "Apple" in the results
    And I should see "Banana" in the results
    And I should not see "Hat" in the results

  Scenario: Search by availability
    When I visit the "Home Page"
    And I set the "Available" to "Yes"
    And I press the "Search" button
    Then I should see "Apple" in the results
    And I should see "Hat" in the results
    And I should not see "Banana" in the results

  Scenario: Read a product
    When I visit the "Home Page"
    And I press the "Search" button
    And I click the "View" button on the "Hat" card
    Then I should see "Hat" in the product details
    And I should see "Blue baseball cap" in the product details

  Scenario: Update a product
    When I visit the "Home Page"
    And I press the "Search" button
    And I click the "Edit" button on the "Hammer" card
    And I change the "Description" to "Super strong hammer"
    And I press the "Save" button
    Then I should see "Super strong hammer" in the product details

  Scenario: Delete a product
    When I visit the "Home Page"
    And I press the "Search" button
    And I click the "Delete" button on the "Banana" card
    And I confirm the delete
    Then I should not see "Banana" in the results

  Scenario: Search by name
    When I visit the "Home Page"
    And I set the "Name" to "Hat"
    And I press the "Search" button
    Then I should see "Hat" in the results
    And I should not see "Apple" in the results