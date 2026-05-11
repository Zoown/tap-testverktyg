-- Skillnaden mellan olika tester --

Ett enhetstest testar en liten del av koden, till exempel en metod eller klass, så isolerat som möjligt. Om klassen samarbetar med något annat kan man mocka det i enhetstestet.

Ett integrationstest testar att flera delar fungerar ihop. I det här projektet betyder det till exempel att `BookStore` använder en riktig `FavoriteBooks`, inte en mock.

Ett regressionstest är ett test som ska upptäcka om något som har fungerat tidigare råkar gå sönder när man ändrar kod.

Ett prestandatest mäter hur snabbt eller tungt något är, till exempel hur lång tid en funktion tar eller hur systemet beter sig vid många anrop.



-- Hur TDD fungerar --

När man jobbar med TDD börjar man med att skriva ett test för något man vill att koden ska klara. Testet ska först bli rött, eftersom funktionen inte finns eller inte fungerar än. Sedan skriver man minsta rimliga kod som gör testet grönt. Efter det kan man städa koden och köra testerna igen. Det brukar kallas red, green, refactor.



-- Skillnaden mellan BDD och TDD --

TDD handlar mest om hur koden ska fungera på en låg nivå. BDD beskriver mer hur systemet ska bete sig från användarens perspektiv. I BDD skriver man ofta scenarier med Given, When och Then, så att det blir lättare att koppla testerna till krav och user stories.



-- Tester jag hade valt för en liknande webbsida --

Jag hade valt enhetstester för backendlogik, till exempel när böcker läggs till och favoritmarkeras. Jag hade också valt integrationstester för att se att klasserna och eventuell datalagring fungerar tillsammans.

För frontend hade jag valt BDD- eller end-to-end-tester med Playwright för de viktigaste flödena: visa katalogen, lägga till en bok och hantera favoriter. Jag hade inte försökt testa allt i webbläsaren, eftersom sådana tester kan bli långsammare, men jag hade haft några som täcker det användaren faktiskt gör.