Feature: Mina böcker

  Scenario: Mina böcker är tom från början
    Given att användaren öppnar Läslistan
    When användaren går till "Mina böcker"
    Then visas texten för tom favoritlista

  Scenario: Visa vald favorit i Mina böcker
    Given att användaren öppnar Läslistan
    When användaren favoritmarkerar boken "Ormar på ett plan: En Python-berättelse"
    And användaren går till "Mina böcker"
    Then boken "Ormar på ett plan: En Python-berättelse" syns i Mina böcker

  Scenario: Ta bort favorit från Mina böcker
    Given att användaren öppnar Läslistan
    When användaren favoritmarkerar boken "Ormar på ett plan: En Python-berättelse"
    And användaren favoritmarkerar boken "Ormar på ett plan: En Python-berättelse"
    And användaren går till "Mina böcker"
    Then visas texten för tom favoritlista