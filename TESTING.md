# Testing Checklist

Run `python contact_book.py` and check each item.

1. **Add:** Add a contact with a name, phone number and email. Confirm the success message appears.
2. **List:** Choose option 2. Confirm the new contact is displayed.
3. **Partial search:** Search using only part of the contact's name. Confirm it is found.
4. **Case-insensitive search:** Search using uppercase or lowercase letters. Confirm it is still found.
5. **Edit:** Choose option 4 and update one or more fields. List the contacts to confirm the changes.
6. **Delete:** Choose option 5, confirm with `y`, and check that the contact is removed.
7. **Cancel delete:** Start deleting a contact but enter `n`. Confirm the contact remains.
8. **Persistence:** Add a contact, exit the program, run it again, and list contacts. Confirm the contact is still present.
9. **Missing JSON file:** Close the program and rename or move `contacts.json`. Run the program again. It should start with an empty contact book. Add a contact to create a new JSON file.
10. **Broken JSON file:** Make a backup of `contacts.json`, replace its contents with invalid text, and run the program. It should show a warning and start empty. Restore the backup after testing if needed.
11. **Invalid menu choice:** Enter a value such as `9` or `hello`. Confirm the program shows an error and returns to the menu.
