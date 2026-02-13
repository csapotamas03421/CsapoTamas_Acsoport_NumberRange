
from behave import given, when, then
from src.number_range import number_in_range_or_not

#integer number below, in or over the range
@given('number is 50')
def given_number_is_within_the_range(context):
    context.number = int(50)

@given('number is -5')
def given_number_is_below_the_range(context):
    context.number = int(-5)

@given('number is 150')
def given_number_is_over_the_range(context):
    context.number = int(150)


#on the minimum and maximum borders
@given('number is 0')
def given_number_is_on_minimum_border(context):
    context.number = int(0)

@given('number is 100')
def given_number_is_on_maximum_border(context):
    context.number = int(100)


#the float number below, in or over the range 
@given('float number is 3.5')
def given_floatnumber_is_within_the_range(context):
    context.number = float(3.5)

@given('float number is -2.5')
def given_floatnumber_is_below_the_range(context):
    context.number = float(-2.5)

@given('float number is 102.5')
def given_floatnumber_is_over_the_range(context):
    context.number = float(102.5)



#for all
@when("I ask whether the number is within the range or not")
def step_when_i_ask_whether_its_below_in_over(context):
    context.result = number_in_range_or_not(context.number)


@then('I should be told "{expected_category}"')
def step_then_i_should_be_told(context, expected_category):
    assert context.result == expected_category, \
        f"Expected '{expected_category}', but got '{context.result}'"

