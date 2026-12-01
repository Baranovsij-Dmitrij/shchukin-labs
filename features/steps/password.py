from behave import given, when, then
from main import is_strong


@given('a candidate "{password}"')
def candidate(context, password):
    context.password = password


@when("its strength is checked")
def check(context):
    context.strong = is_strong(context.password)


@then("it is {strength}")
def result(context, strength):
    assert context.strong == (strength == "strong")
