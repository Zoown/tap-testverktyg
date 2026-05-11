Feature: Katalog

  Scenario: Visa katalogen när sidan öppnas
    Given att användaren öppnar Läslistan
    Then visas katalogen
    And boken "Ormar på ett plan: En Python-berättelse" syns i katalogen

  Scenario: Navigera tillbaka till katalogen
    Given att användaren öppnar Läslistan
    When användaren går till "Mina böcker"
    And användaren går till "Katalog"
    Then visas katalogen

  Scenario: Favoritmarkera och ångra favoritmarkering
    Given att användaren öppnar Läslistan
    When användaren favoritmarkerar boken "Ormar på ett plan: En Python-berättelse"
    Then boken "Ormar på ett plan: En Python-berättelse" är markerad som favorit
    When användaren favoritmarkerar boken "Ormar på ett plan: En Python-berättelse"
    Then boken "Ormar på ett plan: En Python-berättelse" är inte markerad som favorit