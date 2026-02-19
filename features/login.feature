Feature: Login functions
    As a registered user
    user want to log into the website
    So that user can access the homepage dashboard

Background:
    Given user is on the login page

Scenario: Successsfully login
    When user enter username
    And user enter password
    And user click the login button
    Then user should be redirected to the homepage

Scenario: userinvalid login
    When user enter username
    And user enter password
    And user click the login button
    Then user should not be given acces
