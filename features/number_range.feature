Feature: Is the number in the range or not?

Scenario: Is the given number in range?
    Given number is 50
    When I ask whether the number is within the range or not
    Then I should be told "True"

Scenario: Is the given number below the range?
    Given number is -5
    When I ask whether the number is within the range or not
    Then I should be told "False"

Scenario: Is the given number above the range?
    Given number is 150
    When I ask whether the number is within the range or not
    Then I should be told "False"



Scenario: Is the given number on the minimum border of the range or not?
    Given number is 0
    When I ask whether the number is within the range or not
    Then I should be told "True"

Scenario: Is the given number on the maximum border of the range or not?
    Given number is 100
    When I ask whether the number is within the range or not
    Then I should be told "True"



Scenario: Is the given float number in range or not?
    Given float number is 3.5
    When I ask whether the number is within the range or not
    Then I should be told "True"

Scenario: Is the given float number in range or not?
    Given float number is -2.5
    When I ask whether the number is within the range or not
    Then I should be told "False"

Scenario: Is the given float number in range or not?
    Given float number is 102.5
    When I ask whether the number is within the range or not
    Then I should be told "False"

