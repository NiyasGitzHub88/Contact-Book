# Contact Book

A simple menu-driven contact book built with Python. It stores contacts in a JSON file, so the contacts remain available after the program is closed and opened again.

## Features

- Add a contact with name, phone number and email
- Display all saved contacts
- Search using the full name or only part of a name (case-insensitive)
- Edit an existing contact
- Delete a contact after confirmation
- Save contact information in `contacts.json`
- Start with an empty contact list if the JSON file is missing or damaged

## Requirements

- Python 3.8 or newer
- No external Python packages are required

## Project files

```text
contact-book/
│
├── contact_book.py
├── contacts.json
├── README.md
├── requirements.txt
└── TESTING.md
```

## How to run

1. Download or clone this repository.
2. Open the project folder.
3. Open a terminal or command prompt in that folder.
4. Run:

   ```bash
   python contact_book.py
   ```

   On some Windows systems, use:

   ```bash
   py contact_book.py
   ```

5. Select an option from the menu by entering a number from 1 to 6.

## How data is stored

The program saves contacts in `contacts.json` in the same folder as the Python file. The file contains a JSON list. Example:

```json
[
    {
        "name": "Aarav Kumar",
        "phone": "9876543210",
        "email": "aarav@example.com"
    }
]
```

The example above is only sample data. The submitted `contacts.json` starts as an empty list (`[]`). Add your own test contacts while testing.

## Search example

If the contact name is `Aarav Kumar`, searching for `aar` or `KUM` will find the contact. Search is not case-sensitive.

## Error handling

- If `contacts.json` does not exist, the program starts with an empty contact list.
- If the JSON file is damaged or does not contain a list, the program displays a warning and starts with an empty list.
- If the file cannot be saved, the program displays an error message.

## Notes

- Keep `contact_book.py` and `contacts.json` in the same folder.
- Do not delete `contacts.json` if you want to keep the contacts you entered.
- The program uses Python's built-in `json` module. No installation is needed.
