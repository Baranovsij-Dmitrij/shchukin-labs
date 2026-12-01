Feature: Registration password
  Scenario Outline: Check candidate
    Given a candidate "<password>"
    When its strength is checked
    Then it is <strength>

    Examples:
      | password | strength |
      | Test1234 | strong   |
      | Test123  | weak     |
      | TestWord | weak     |
      | test1234 | weak     |
