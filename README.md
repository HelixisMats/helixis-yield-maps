# Helixis Solar Yield Maps – partnerapp

Inloggningsskyddad Streamlit-app med Helixis-profil. Efter inloggning kommer partnern till en startsida med ett kort per land. Varje kort öppnar en interaktiv karta med uppskattad årlig värmeproduktion för LC10 HW och LC20 HW.

Har en användare bara tillgång till ett land hoppar appen över startsidan och visar kartan direkt.

## Filer

| Fil | Vad den gör |
|---|---|
| `set_prices.py` | Uppdaterar produktpriserna i alla kartor på en gång |
| `app.py` | Inloggning, startsida, kartsidor och listan över länder (`COUNTRIES`) |
| `maps/italy.html`, `maps/rwanda.html`, `maps/ukraine.html`, `maps/spain.html`, `maps/kenya.html` | Kartorna, med all DNI-data från Global Solar Atlas inbakad |
| `assets/outlines/` | Landkonturer till korten på startsidan |
| `assets/` | Helixis logga (mörk, vit) och den blå symbolen |
| `.streamlit/config.toml` | Helixis färger enligt stilguiden (#1444E2, #1A252C, #DFDADC) |
| `requirements.txt` | Paket som Streamlit Cloud installerar |
| `secrets.toml.example` | Mall för användare, lösenord och vem som ser vilket land |
| `.gitignore` | Hindrar att lösenordsfilen laddas upp till GitHub |

## Användare och åtkomst

Allt styrs i appens **Secrets** på Streamlit Cloud (Settings → Secrets):

```toml
[passwords]
admin = "ett-långt-eget-lösenord"
partner_italia = "ett-annat-lösenord"
partner_rwanda = "ett-tredje-lösenord"
partner_africa = "ett-fjärde-lösenord"

[access]
admin = ["*"]                 # ser alla länder
partner_italia = ["italy"]    # ser bara Italien
partner_rwanda = ["rwanda"]   # ser bara Rwanda
partner_africa = ["africa"]   # ser alla länder i Afrika
```

- `["*"]` betyder alla länder, även länder som läggs till senare.
- `["africa"]` eller `["europe"]` ger alla länder i regionen, även de som läggs till senare. Regioner och länder kan blandas, till exempel `["africa", "spain"]`.
- Europa: Italien, Spanien, Ukraina. Afrika: Rwanda, Kenya. Regionen anges med `"region"` i `COUNTRIES` i `app.py`.
- En användare som saknas under `[access]` ser inga kartor.
- Tar du bort hela `[access]`-avsnittet ser alla användare alla länder.
- Ändringar i Secrets gäller direkt, utan ny uppladdning.

## Priser och ekonomi

Varje karta har en hopfällbar sektion **Economics**. Projektkostnaden delas upp i produkt och integration, och intäkten är bränslet som solvärmen ersätter, med ett statistiskt energipris och källa per land:

| Land | Bränsle | EUR per kWh bränsle | Källa |
|---|---|---|---|
| Italien | naturgas | 0,0832 | Eurostat nrg_pc_203, 2026-S1, 1 000–9 999 GJ/år, exkl. moms |
| Spanien | naturgas | 0,0623 | Eurostat nrg_pc_203, 2026-S1, 1 000–9 999 GJ/år, exkl. moms |
| Ukraina | naturgas | 0,0458 | Naftogaz tariff för företag från 1 juli 2026, exkl. moms |
| Kenya | diesel | 0,139 | EPRA pumppris Nairobi 15 nov–14 dec 2026, exkl. 16 % moms |
| Rwanda | diesel | 0,179 | RURA maxpris från 6 juni 2026 |

Produktpriserna är **exempel** (LC10 10 000 EUR, LC20 18 000 EUR, integration 40 %) tills ni lägger in riktiga listpriser. Ändra alla kartor på en gång med:

```
python set_prices.py LC10=12500 LC20=22000 integration=35 fixed=5000 example=false
```

`example=false` tar bort märket "Example prices – not a quote". Alla värden går också att ändra direkt i kartan.

## Lägga till ett land

Be Claude göra en karta för landet. Det som behövs är:

1. en kartfil i `maps/`, till exempel `maps/kenya.html`
2. en kontur i `assets/outlines/`, till exempel `assets/outlines/kenya.svg`
3. ett nytt block i listan `COUNTRIES` i `app.py`
4. landets region (`"region": "africa"`) i blocket, och landets nyckel under `[access]` för användare som inte redan har regionen

## Publicera på Streamlit Cloud

1. Ladda upp hela mappen till ett GitHub-repo, inklusive `.streamlit`, `assets` och `maps`.
2. På share.streamlit.io: **Create app**, välj repot, branch `main` och main file `app.py`.
3. Klistra in användarna under **Advanced settings → Secrets** och klicka på **Deploy**.
4. Gå till appens **Settings → Sharing** och gör den publik. Inloggningen i appen skyddar ändå innehållet.

## Säkerhet

- Utan lösenord i Secrets släpps ingen in. Det finns inget demoläge.
- Efter 5 fel i rad låses inloggningen i 60 sekunder.
- Ge varje kund ett eget användarnamn, så kan du stänga av en kund utan att påverka andra.
