# Jegyzetelő asztali alkalmazás

**Név:** Sebrek Kristóf  
**Neptun-kód:** Q5WT4X  

## Projekt leírása  

Egy átfogó, Python és Tkinter segítségével készített asztali jegyzetelő alkalmazás. Az alkalmazás modern grafikus felületet biztosít jegyzetek létrehozásához, szerkesztéséhez, kereséséhez és kezeléséhez, címketámogatással. Minden jegyzet tartósan egy SQLite adatbázisban kerül tárolásra, teljes CRUD (létrehozás, olvasás, frissítés, törlés) funkcióval és valós idejű keresési lehetőséggel.  

## Funkciók  

- Jegyzetek létrehozása, szerkesztése, frissítése és törlése  
- Címkézésen alapuló rendszerezés  
- Valós idejű keresés címekben, tartalomban és címkékben  
- Modern, intuitív felépítésű grafikus felület  
- Tartós tárolás SQLite adatbázissal  
- Jegyzetek táblázatos megjelenítése rendezési lehetőséggel  
- Űrlapellenőrzés és felhasználói visszajelzések  

## Modulok és funkcióik  

### Tanult modulok  
- **tkinter**: A fő GUI keretrendszer az asztali felület létrehozásához  
- **tkinter.ttk**: Modern kinézetű widgetek  
- **tkinter.messagebox**: Felugró üzenetek a felhasználónak  
- **tkinter.scrolledtext**: Görgethető szövegmező a jegyzet tartalmához  

### Bemutatott modulok  
- **sqlite3**: Adatbázis-műveletek és tartós tárolás  
- **datetime**: Időbélyeg létrehozása a jegyzetekhez  
- **typing**: Típusannotációk a jobb kódátláthatóság érdekében  

### Saját modulok  
- **sk_database.py**: Adatbázis-kezelő modul  
- **sk_gui.py**: Felhasználói felületet megvalósító modul  

## Modulfüggvények  

### sk_database.py  
- `init_database()`: Az adatbázis inicializálása és táblák létrehozása  
- `SK_add_note()`: Új jegyzet hozzáadása az adatbázishoz  
- `SK_get_all_notes()`: Összes jegyzet lekérése az adatbázisból  
- `SK_search_notes()`: Jegyzetek keresése kulcsszó vagy címke alapján  
- `SK_delete_note()`: Jegyzet törlése az adatbázisból  
- `SK_update_note()`: Meglévő jegyzet frissítése  

### sk_gui.py  
- `setup_window()`: Az ablak beállítása  
- `setup_styles()`: Egyedi stílus alkalmazása a GUI elemekre  
- `create_widgets()`: A GUI elemek létrehozása és elrendezése  
- `bind_events()`: Eseménykezelők összekötése a felhasználói műveletekkel  
- `SK_add_note()`: Jegyzet hozzáadása gomb eseménykezelése  
- `SK_update_note()`: Jegyzet frissítése gomb eseménykezelése  
- `SK_delete_note()`: Jegyzet törlése gomb eseménykezelése  
- `SK_clear_form()`: Űrlapmezők ürítése  
- `SK_on_note_select()`: Jegyzet kiválasztásának kezelése a listából  
- `SK_on_search()`: Valós idejű keresés kezelése  
- `refresh_notes()`: Jegyzetlista frissítése  
- `populate_tree()`: A táblázatos nézet feltöltése jegyzetekkel  

## Osztályok  

### SKDatabaseManager  
Adatbázis-kezelő osztály, amely kezeli az összes SQLite műveletet: jegyzet létrehozás, lekérdezés, frissítés, törlés és keresés.  

### SKNoteApp  
Fő alkalmazásosztály, amely a grafikus felületet és a felhasználói interakciókat kezeli, valamint kapcsolatot teremt a GUI és az adatbázis között.  

## Telepítés és futtatás  

1. Győződj meg róla, hogy a Python 3.6+ telepítve van  
2. Töltsd le a projekt fájljait  
3. Futtasd az alkalmazást: `python main.py`  
4. Az SQLite adatbázis az első indításkor automatikusan létrejön  

## Könyvtárstruktúra  

```
note/
├── main.py              # Az alkalmazás belépési pontja
├── sk_database.py       # Adatbázis-kezelő modul
├── sk_gui.py            # GUI modul
├── README.md            # Dokumentáció
└── notes.db             # SQLite adatbázis (automatikusan létrejön)
```  
