Feature: Lägga till bok

  Scenario: Formuläret kräver titel och författare
    Given att användaren öppnar Läslistan
    When användaren går till "Lägg till bok"
    Then knappen för att lägga till bok är inaktiverad
    When användaren fyller i titel "Refactoring"
    Then knappen för att lägga till bok är inaktiverad
    When användaren fyller i författare "Martin Fowler"
    Then knappen för att lägga till bok är aktiv

  Scenario: Lägga till ny bok i katalogen
    Given att användaren öppnar Läslistan
    When användaren går till "Lägg till bok"
    And användaren fyller i titel "Clean Code"
    And användaren fyller i författare "Robert C. Martin"
    And användaren sparar boken
    And användaren går till "Katalog"
    Then katalogen visar titel "Clean Code" och författare "Robert C. Martin"