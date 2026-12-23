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