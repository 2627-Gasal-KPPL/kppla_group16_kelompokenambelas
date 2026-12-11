import copy
import json
import re
from pathlib import Path

DATA_FILE = Path(__file__).resolve().with_name("contacts.json")
MIN_PHONE_DIGITS = 8
MAX_PHONE_DIGITS = 15
FIELDS = ("name", "phone", "email")
EMAIL_PATTERN = re.compile(r"[^@\s,]+@[^@\s,.]+(\.[^@\s,.]+)+")

ADD_USAGE = "Usage: add <name>, <phone>[, <email>]"
EDIT_USAGE = "Usage: edit <number> <field> <value>"
SAVE_WARNING = "Warning: could not save contacts to file"
HELP_TEXT = """Commands:
    1. add <name>, <phone>[, <email>]       Add a new contact                 
        Example: add Ani Wijaya, 08123456789, ani@mail.com
    2. list                                 Show all contacts
    3. search <word>                        Find a name, phone, or email        
        Example: search ani
    4. edit <number> <field> <value>        Change name, phone, or email
        Example: edit 1 phone 08999888777
        Example: edit 1 email -
    5. delete <number>                      Delete a contact
        Example: delete 1
    6. help                                 Show commands and examples
    7. exit                                 Save and close"""


# 1. Data validation and formatting

def clean_phone(text):
    """Return the cleaned phone number, or None if it is invalid."""
    phone = text.replace(" ", "").replace("-", "")
    digits = phone
    if phone.startswith("+"):
        digits = phone[1:]

    if not digits.isascii() or not digits.isdigit():
        return None
    if not MIN_PHONE_DIGITS <= len(digits) <= MAX_PHONE_DIGITS:
        return None
    return phone

def validate_field(field, value):
    """Return (clean_value, error); error is None for a valid value."""
    value = value.strip()
    if field == "name":
        if not value:
            return None, "Name cannot be empty"
    elif field == "phone":
        value = clean_phone(value)
        if value is None:
            return None, "Invalid phone number"
    elif field == "email":
        if value and not EMAIL_PATTERN.fullmatch(value):
            return None, "Invalid email"
    else:
        return None, "Field must be name, phone, or email"
    return value, None

def phone_in_use(contacts, phone, skip_index=None):
    """Check duplicates; skip_index excludes the contact being edited."""
    for index, contact in enumerate(contacts):
        if index != skip_index and contact["phone"] == phone:
            return True
    return False

def parse_number(text, contacts):
    """Return (index, error); contact numbers shown to users start at 1."""
    text = text.strip()
    if not re.fullmatch(r"[+-]?[0-9]+", text):
        return None, "Please enter a number"

    digits = text.lstrip("+-").lstrip("0") or "0"
    # Check the length before int() to handle extremely long numbers.
    if text.startswith("-") or len(digits) > len(str(len(contacts))):
        return None, "Contact not found"
    number = int(digits)
    if number < 1 or number > len(contacts):
        return None, "Contact not found"
    return number - 1, None

def format_contact(number, contact):
    """Format one contact consistently for both list and search."""
    email = contact["email"]
    if not email:
        email = "-"
    return f"{number}. {contact['name']} | {contact['phone']} | {email}"


# 2. Contact features: each function returns a message

def add_contact(contacts, text):
    """R1, R2: add a contact after all its values pass validation."""
    parts = text.split(",")
    if len(parts) not in (2, 3):
        return ADD_USAGE
    if len(parts) == 2:
        parts.append("")

    new_contact = {}
    for field, value in zip(FIELDS, parts):
        clean_value, error = validate_field(field, value)
        if error:
            return error
        new_contact[field] = clean_value

    if phone_in_use(contacts, new_contact["phone"]):
        return "Phone already exists"
    contacts.append(new_contact)
    return f"Contact {len(contacts)} added: {new_contact['name']}"

def list_contacts(contacts):
    """R3: return the contact list with numbering starting at 1."""
    if not contacts:
        return "No contacts yet"
    lines = []
    for number, contact in enumerate(contacts, start=1):
        lines.append(format_contact(number, contact))
    return "\n".join(lines)

def search_contacts(contacts, word):
    """R4: search for matching text without case sensitivity."""
    word = word.strip().lower()
    if not word:
        return "Search word cannot be empty"

    matches = []
    for number, contact in enumerate(contacts, start=1):
        name = contact["name"].lower()
        phone = contact["phone"]
        email = contact["email"].lower()
        if word in name or word in phone or word in email:
            # Keep original numbers so edit/delete select the right contact.
            matches.append(format_contact(number, contact))
    if not matches:
        return "No contacts found"
    return "\n".join(matches)

def edit_contact(contacts, text):
    """R5, R2: update one field; use - to remove an email address."""
    parts = text.split(maxsplit=2)
    if len(parts) != 3:
        return EDIT_USAGE
    index, error = parse_number(parts[0], contacts)
    if error:
        return error

    field = parts[1].lower()
    value = parts[2].strip()
    remove_email = field == "email" and value == "-"
    if remove_email:
        value = ""
    value, error = validate_field(field, value)
    if error:
        return error
    if field == "phone" and phone_in_use(contacts, value, index):
        return "Phone already exists"

    contacts[index][field] = value
    if remove_email:
        return f"Contact {index + 1} updated: email removed"
    return f"Contact {index + 1} updated: {field} = {value}"

def delete_contact(contacts, text):
    """R6: delete a contact by its number in the current list."""
    index, error = parse_number(text, contacts)
    if error:
        return error
    removed_contact = contacts.pop(index)
    return f"Contact {index + 1} deleted: {removed_contact['name']}"


# 3. Storage: return warnings to the caller instead of printing here

def validate_loaded_contacts(data):
    """Check the JSON structure and apply the same rules as CLI input."""
    if not isinstance(data, list):
        return None, "Contact data must be a list"
    contacts = []
    for record in data:
        if not isinstance(record, dict) or set(record) != set(FIELDS):
            return None, "Invalid contact record"
        contact = {}
        for field in FIELDS:
            if not isinstance(record[field], str):
                return None, "Contact values must be text"
            value, error = validate_field(field, record[field])
            if error:
                return None, error
            contact[field] = value
        if phone_in_use(contacts, contact["phone"]):
            return None, "Phone already exists"
        contacts.append(contact)
    return contacts, None

def backup_corrupt_file(path):
    """Return (backup_path, error) without replacing an existing backup."""
    backup = path.with_name(path.name + ".bak")
    number = 1
    while backup.exists():
        backup = path.with_name(f"{path.name}.bak.{number}")
        number += 1
    try:
        path.rename(backup)
    except OSError:
        return None, "Warning: could not back up contacts; original file kept"
    return backup, None

def load_contacts(path=DATA_FILE):
    """R7: return (contacts, warning); contacts is None if loading fails."""
    path = Path(path)
    try:
        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        return [], None
    except (ValueError, RecursionError):
        data = None  # Invalid JSON, including text encoding errors.
    except OSError:
        return None, "Warning: could not read contacts; original file kept"

    contacts, error = validate_loaded_contacts(data)
    if not error:
        return contacts, None
    backup, error = backup_corrupt_file(path)
    if error:
        # Do not start an empty list unless the original file is backed up.
        return None, error
    warning = f"Warning: invalid contacts file; backed up to {backup.name}."
    return [], warning + " Starting with an empty list."

def save_contacts(contacts, path=DATA_FILE):
    """R7: return None on success, or a warning if saving fails."""
    path = Path(path)
    temporary_path = path.with_name(path.name + ".tmp")
    try:
        with temporary_path.open("w", encoding="utf-8") as file:
            json.dump(contacts, file, indent=2, ensure_ascii=False)
        temporary_path.replace(path)
    except OSError:
        try:
            temporary_path.unlink(missing_ok=True)
        except OSError:
            pass  # Cleanup failed; the original warning is still returned.
        return SAVE_WARNING
    return None


# 4. Command handling and the main loop

def handle_command(contacts, line, path=DATA_FILE):
    """R8: return (message, should_exit) for one command line."""
    parts = line.strip().split(maxsplit=1)
    if not parts:
        return "Please type a command (type 'help' to see all commands)", False
    command = parts[0].lower()
    argument = ""
    if len(parts) == 2:
        argument = parts[1].strip()
    if command in ("list", "help", "exit") and argument:
        return f"Usage: {command}", False

    # Use an independent copy to detect changes inside dictionaries.
    before = copy.deepcopy(contacts)
    if command == "add":
        message = add_contact(contacts, argument)
    elif command == "list":
        return list_contacts(contacts), False
    elif command == "search":
        return search_contacts(contacts, argument), False
    elif command == "edit":
        message = edit_contact(contacts, argument)
    elif command == "delete":
        message = delete_contact(contacts, argument)
    elif command == "help":
        return HELP_TEXT, False
    elif command == "exit":
        warning = save_contacts(contacts, path)
        if warning:
            return warning + "\nBye!", True
        return "Bye!", True
    else:
        return (
            f"Unknown command: {command}. Type 'help' to see all commands",
            False,
        )

    if contacts != before:
        warning = save_contacts(contacts, path)
        if warning:
            message += "\n" + warning
    return message, False

def main(path=DATA_FILE):
    """Load data, read commands repeatedly, and use one exit path."""
    contacts, warning = load_contacts(path)
    if warning:
        print(warning)
    if contacts is None:
        return
    print("ContactBook - type 'help' to see all commands")
    while True:
        try:
            line = input("contacts> ")
        except (EOFError, KeyboardInterrupt):
            print()
            line = "exit"
        message, should_exit = handle_command(contacts, line, path)
        print(message)
        if should_exit:
            break

if __name__ == "__main__":
    main()