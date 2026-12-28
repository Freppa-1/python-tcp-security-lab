# Reverse-shell

Ett reverse-shell för test mellan två datorer i en labbmiljö

## Förutsättningar

- 2 datorer (en server och en klient)
- Python 3 installerat på båda

## Kom igång

1. **Starta servern**
   Kör serverfilen på den dator som ska agera server:
   python3 `bind-server.py`
  

2. **Ta reda på serverns IP-adress**
   - Windows: `ipconfig`
   - Linux: `ifconfig`

3. **Konfigurera klienten**
   Öppna `bind-client.py` på klientdatorn och ange serverns IP-adress i variabeln `HOST`.

4. **Starta klienten**
   Kör klientfilen på klientmaskinen:  
   python3 `bind-client.py`


## Flaggor

Programmet kan köras med följande flaggor:

| Flagga      | Beskrivning                      |
|-------------|----------------------------------|
| `--help`    | Visar hjälp med tillgängliga kommandon |
| `--version` | Visar vilken version som körs    |

Exempel:  

```
python3 bind-server.py --help
```
```
python3 bind-server.py --version
```


## Kommandon

Programmet fungerar annorlunda än en vanlig terminal: i stället för att skriva
kommando och argument på samma rad anropar du först kommandot, varpå programmet
promptar dig att ange argumentet.

Tillgängliga kommandon i dagsläget:

| Kommando | Funktion                         |
|----------|----------------------------------|
| `cd`     | Byter katalog                    |
| `cmd`    | Kör ett systemkommando           |

**Arbetsflöde:**
1. Ange kommandot i terminalen (t.ex. `cd`)
2. Programmet promptar efter ett argument
3. Ange argumentet
## Flödesschema

```mermaid
flowchart TD
    A["Server: operatören anger ett kommando (cd / cmd)"] --> B["Server skickar en JSON-request över TCP"]
    B --> C{"Klienten tar emot en rad"}
    C -->|för stor eller ogiltig JSON| E["Klienten svarar med error-JSON"]
    C -->|giltig| D["Klienten kör operationen (cd eller cmd)"]
    D --> F["Klienten skickar JSON-response: status + result"]
    E --> F
    F --> G["Server skriver ut status och result"]
    G --> A
```

## Systemkrav

- Python **3.14** (pinnad via `.python-version`/uv; skriptet verifierar versionen och avbryter med tydligt fel om den är för gammal)
- Endast Pythons standardbibliotek krävs för att köra klient och server
- Körs i en **auktoriserad, isolerad labbmiljö** (se `VISION.md`)

## Flaggor och adress

Både `bind-server.py` och `bind-client.py` stödjer `--help` och `--version`.
Klienten kan dessutom ta serverns adress som flagga eller miljövariabel i stället
för att redigera `HOST` i källkoden:

```bash
python3 bind-client.py --host 10.0.0.5 --port 9001
# eller
LAB_HOST=10.0.0.5 LAB_PORT=9001 python3 bind-client.py
```

## Demonstration

![Demo av klient och server](docs/demo.png)

> Lägg in en skärmdump eller kort film som visar server + klient under körning
> (t.ex. en `cmd`-operation och svaret) och spara den som `docs/demo.png`.
