# Projektvision – Python TCP Security Lab

## Problemområde

TCP-baserad kommunikation innebär att program behöver hantera data från andra processer och datorer som potentiellt opålitlig. Bristande validering, felhantering och avgränsning av funktionalitet kan medföra säkerhetsrisker. Projektet ska ge praktisk förståelse för dessa problem inom en isolerad och uttryckligen auktoriserad utbildningsmiljö.

## Målgrupp

Studerande inom IT- och cybersäkerhet som vill förstå nätverkskommunikation, Python, JSON, säker utveckling och automatiserade säkerhetskontroller.

## Långsiktig vision och målbild

Projektet ska utvecklas från en enkel demonstration av TCP-kommunikation till en tydligt avgränsad utbildningslabb där risker kan analyseras och förebyggas. Målet är att visa hur en klient och server kan utbyta strukturerade meddelanden med förutsägbart beteende, tydlig felhantering och dokumenterade säkerhetsgränser.

Den framtida labben ska:

- Begränsa funktionaliteten till ofarliga, fördefinierade operationer.
- Validera inkommande JSON, datatyper och meddelandestorlekar.
- Kontrollera körmiljö och konfiguration samt använda relevanta exitkoder.
- Minimera nätverksexponering och undvika känslig information i loggar.
- Ha reproducerbara tester och automatiserade säkerhetskontroller.
- Dokumentera hur AI-förslag granskas och verifieras av människor.

## Nuläge och avgränsningar

Projektet innehåller en TCP-klient och server, grundläggande JSON-kommunikation, en README, AGENTS.md och två återanvändbara Agent Skills. GitHub Actions har konfigurerats med ClamAV, Gitleaks och Bandit, men en helt godkänd körning är ännu inte verifierad.

Den nuvarande implementationen har funktionalitet för fjärrstyrd kommandokörning och saknar tillräckliga säkerhetsgränser för användning utanför en isolerad labb. Autentisering och kryptering är inte etablerade skydd i den befintliga lösningen. Projektet är inte avsett för produktionsmiljö, obehöriga system eller användning över publika nätverk.

## Framtida utveckling

| Prioritet | Planerad förbättring | Hur målet kan verifieras |
| --- | --- | --- |
| 1 | Avlägsna obegränsad kommandokörning och avgränsa nätverksexponering | Kodgranskning och negativa tester av otillåtna operationer |
| 2 | Förbättra validering och kontrollerad felhantering | Tester av felaktiga meddelanden och konfiguration |
| 3 | Slutföra säkerhetspipelinen | Dokumenterade lyckade och misslyckade körningar |
| 4 | Förbättra användardokumentation och testbarhet | Granskad README, flödesschema och säker demonstration |

Dessa punkter är planerade mål, inte påståenden om redan implementerad funktionalitet.

## Framgångskriterier

Projektet ska kunna demonstreras säkert i en auktoriserad labb, med tydligt dokumenterade begränsningar, verifierbara testresultat och mänskligt granskade ändringar. En godkänd säkerhetsskanning är ett kompletterande kontrollsteg, inte en garanti för att programmet är säkert.

Projektägaren ansvarar för att bekräfta och vid behov revidera denna föreslagna målbild.
