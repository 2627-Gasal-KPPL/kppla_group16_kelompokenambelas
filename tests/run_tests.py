import json
import re
import io
import runpy
from contextlib import redirect_stdout
from unittest.mock import patch
import sys
import tempfile
from pathlib import Path

APP = Path(__file__).resolve().parent.parent / "src" / "contacts.py"
BANNER = "ContactBook - type 'help' to see all commands"
PROMPT = "contacts> "

ANI = {"name": "Ani Wijaya", "phone": "08123456789", "email": "ani@mail.com"}
BUDI = {"name": "Budi", "phone": "08111222333", "email": ""}
CITRA = {"name": "Citra Dewi", "phone": "+628777666555", "email": "citra@campus.ac.id"}
ONE, TWO, THREE = [ANI], [ANI, BUDI], [ANI, BUDI, CITRA]
CORRUPT = "not json {"

ADD_USAGE = "Usage: add <name>, <phone>[, <email>]"
EDIT_USAGE = "Usage: edit <number> <field> <value>"
ANI_LINE = "1. Ani Wijaya | 08123456789 | ani@mail.com"
BUDI_LINE = "2. Budi | 08111222333 | -"

# (ID, requirement, initial data, sessions, expected output, comparison mode)
# Compare the response to the last command in the last session.
TESTS = [
    # R1 add
    ("T1", "R1", None, [["add Ani Wijaya, 08123456789"]], "Contact 1 added: Ani Wijaya", "eq"),
    ("T2", "R1", ONE, [["add Budi, 08111222333, budi@mail.com"]], "Contact 2 added: Budi", "eq"),
    ("T3", "R1", None, [["add"]], ADD_USAGE, "eq"),
    ("T4", "R1", None, [["add Ani"]], ADD_USAGE, "eq"),
    ("T5", "R1", None, [["add , 08123456789"]], "Name cannot be empty", "eq"),
    # R2 valid data
    ("T6", "R2", None, [["add Ani, 1234"]], "Invalid phone number", "eq"),
    ("T7", "R2", None, [["add Ani, 08123abc"]], "Invalid phone number", "eq"),
    ("T8", "R2", None, [["add Ani,"]], "Invalid phone number", "eq"),
    ("T9", "R2", None, [["add Ani, 1234567890123456"]], "Invalid phone number", "eq"),
    ("T10", "R2", None, [["add Ani, 0812-3456-789", "list"]], "1. Ani | 08123456789 | -", "eq"),
    ("T11", "R2", None, [["add Ani, +628123456789"]], "Contact 1 added: Ani", "eq"),
    ("T12", "R2", ONE, [["add Budi, 08123456789"]], "Phone already exists", "eq"),
    ("T13", "R2", None, [["add Ani, 08123456789, ani.com"]], "Invalid email", "eq"),
    ("T14", "R2", None, [["add Ani, 08123456789, ani@mail"]], "Invalid email", "eq"),
    ("T15", "R2", ONE, [["add Budi, 0812 3456 789"]], "Phone already exists", "eq"),
    # R3 list
    ("T16", "R3", TWO, [["list"]], ANI_LINE + "\n" + BUDI_LINE, "eq"),
    ("T17", "R3", None, [["list"]], "No contacts yet", "eq"),
    # R4 search
    ("T18", "R4", THREE, [["search ani"]], ANI_LINE, "eq"),
    ("T19", "R4", THREE, [["search ANI"]], ANI_LINE, "eq"),
    ("T20", "R4", THREE, [["search 0811"]], BUDI_LINE, "eq"),
    ("T21", "R4", THREE, [["search campus"]], "3. Citra Dewi | +628777666555 | citra@campus.ac.id", "eq"),
    ("T22", "R4", THREE, [["search i"]],
        ANI_LINE + "\n" + BUDI_LINE + "\n3. Citra Dewi | +628777666555 | citra@campus.ac.id", "eq"),
    ("T23", "R4", THREE, [["search xyz"]], "No contacts found", "eq"),
    ("T24", "R4", THREE, [["search"]], "Search word cannot be empty", "eq"),
    # R5 edit
    ("T25", "R5", TWO, [["edit 1 name Ani Putri"]], "Contact 1 updated: name = Ani Putri", "eq"),
    ("T26", "R5", TWO, [["edit 2 phone 08999888777"]], "Contact 2 updated: phone = 08999888777", "eq"),
    ("T27", "R5", TWO, [["edit 2 email budi@new.com"]], "Contact 2 updated: email = budi@new.com", "eq"),
    ("T28", "R5", TWO, [["edit 1 email -"]], "Contact 1 updated: email removed", "eq"),
    ("T29", "R5", TWO, [["edit 1 phone 08123456789"]], "Contact 1 updated: phone = 08123456789", "eq"),
    ("T30", "R5", TWO, [["edit 1 phone abc"]], "Invalid phone number", "eq"),
    ("T31", "R5", TWO, [["edit 1 phone 08111222333"]], "Phone already exists", "eq"),
    ("T32", "R5", TWO, [["edit 1 email wrong"]], "Invalid email", "eq"),
    ("T33", "R5", TWO, [["edit 1 address Jl. Mawar"]], "Field must be name, phone, or email", "eq"),
    ("T34", "R5", TWO, [["edit 1 name"]], EDIT_USAGE, "eq"),
    ("T35", "R5", TWO, [["edit"]], EDIT_USAGE, "eq"),
    ("T36", "R5", TWO, [["edit 99 name X"]], "Contact not found", "eq"),
    ("T37", "R5", TWO, [["edit abc name X"]], "Please enter a number", "eq"),
    ("T38", "R5", TWO, [["edit 1 name Ani Putri", "list"]],
        "1. Ani Putri | 08123456789 | ani@mail.com\n" + BUDI_LINE, "eq"),
    # R6 delete
    ("T39", "R6", TWO, [["delete 1"]], "Contact 1 deleted: Ani Wijaya", "eq"),
    ("T40", "R6", TWO, [["delete 1", "list"]], "1. Budi | 08111222333 | -", "eq"),
    ("T41", "R6", TWO, [["delete 99"]], "Contact not found", "eq"),
    ("T42", "R6", TWO, [["delete 0"]], "Contact not found", "eq"),
    ("T43", "R6", TWO, [["delete abc"]], "Please enter a number", "eq"),
    ("T44", "R6", TWO, [["delete"]], "Please enter a number", "eq"),
    # R7 save and load
    ("T45", "R7", None, [["add Ani Wijaya, 08123456789", "exit"], ["list"]], "1. Ani Wijaya | 08123456789 | -", "eq"),
    ("T46", "R7", TWO, [["edit 1 name Ani Putri", "exit"], ["list"]],
        "1. Ani Putri | 08123456789 | ani@mail.com\n" + BUDI_LINE, "eq"),
    ("T47", "R7", TWO, [["delete 1", "exit"], ["list"]], "1. Budi | 08111222333 | -", "eq"),
    ("T48", "R7", None, [["add Ani, 08123456789"], ["list"]], "1. Ani | 08123456789 | -", "eq"),
    ("T49", "R7", CORRUPT, [["list"]],
        "Warning: invalid contacts file; backed up to contacts.json.bak. Starting with an empty list.\nNo contacts yet",
        "eq_preface"),
    ("T50", "R7", "NO_FOLDER", [["add Ani, 08123456789", "list"]],
        "Contact 1 added: Ani\nWarning: could not save contacts to file\n1. Ani | 08123456789 | -", "all"),
    # R8 help, unknown command, exit
    ("T51", "R8", None, [["help"]], "All 7 commands and examples for add, search, edit, and delete", "help"),
    ("T52", "R8", None, [["foo"]], "Unknown command: foo. Type 'help' to see all commands", "eq"),
    ("T53", "R8", None, [[""]], "Please type a command (type 'help' to see all commands)", "eq"),
    ("T54", "R8", ONE, [["LIST"]], ANI_LINE, "eq"),
    ("T55", "R8", None, [["exit"]], "Bye!", "eq"),
    ("T56", "R8", None, [["add Ani, 08123456789"]], "Bye!", "eof"),
]

# Expected file contents for tests that change the contact list.
# Other ordinary tests should preserve their initial data.
EXPECTED_DATA = {
    "T1": [{**ANI, "email": ""}],
    "T2": [ANI, {**BUDI, "email": "budi@mail.com"}],
    "T10": [{"name": "Ani", "phone": "08123456789", "email": ""}],
    "T11": [{"name": "Ani", "phone": "+628123456789", "email": ""}],
    "T25": [{**ANI, "name": "Ani Putri"}, BUDI],
    "T26": [ANI, {**BUDI, "phone": "08999888777"}],
    "T27": [ANI, {**BUDI, "email": "budi@new.com"}],
    "T28": [{**ANI, "email": ""}, BUDI],
    "T38": [{**ANI, "name": "Ani Putri"}, BUDI],
    "T39": [BUDI], "T40": [BUDI],
    "T45": [{**ANI, "email": ""}],
    "T46": [{**ANI, "name": "Ani Putri"}, BUDI],
    "T47": [BUDI],
    "T48": [{"name": "Ani", "phone": "08123456789", "email": ""}],
    "T49": [],
    "T56": [{"name": "Ani", "phone": "08123456789", "email": ""}],
}

# Expected command syntax and usage examples, independent of the app's HELP_TEXT.
HELP_COMMANDS = [
    "add <name>, <phone>[, <email>]", "list", "search <word>",
    "edit <number> <field> <value>", "delete <number>", "help", "exit",
]
HELP_EXAMPLES = [
    "add Ani Wijaya, 08123456789, ani@mail.com", "search ani",
    "edit 1 phone 08999888777", "edit 1 email -", "delete 1",
]

def check_help(text):
    """Check the commands and examples, not just the heading."""
    if not text.startswith("Commands:"):
        return False
    lines = [re.sub(r"^\d+\.\s*", "", line.strip()) for line in text.splitlines()]
    for command in HELP_COMMANDS:
        if not any(line == command or line.startswith(command + " ") for line in lines):
            return False
    for example in HELP_EXAMPLES:
        if "Example: " + example not in lines:
            return False
    return True

def run_session(app_main, commands, data_file):
    """Run main() with simulated terminal input and capture its real output."""
    terminal_input = io.StringIO("\n".join(commands) + "\n")
    terminal_output = io.StringIO()
    with patch("sys.stdin", terminal_input), redirect_stdout(terminal_output):
        app_main(data_file)

    preface, separator, output = terminal_output.getvalue().partition(BANNER + "\n")
    if not separator:
        raise RuntimeError("Application banner not found: " + terminal_output.getvalue().strip())
    responses = [part.strip() for part in ("\n" + output).split("\n" + PROMPT)[1:]]
    return preface.strip(), responses

def run_test(app_main, test_id, setup, sessions, expected, mode):
    """Create isolated data, run the case, and verify output and saved data."""
    with tempfile.TemporaryDirectory() as folder:
        data_file = Path(folder) / "contacts.json"
        if setup == "NO_FOLDER":
            data_file = Path(folder) / "missing" / "contacts.json"
        elif isinstance(setup, list):
            data_file.write_text(json.dumps(setup), encoding="utf-8")
        elif isinstance(setup, str):
            data_file.write_text(setup, encoding="utf-8")

        for commands in sessions:
            preface, responses = run_session(app_main, commands, data_file)
            if len(responses) < len(commands):
                raise RuntimeError("Missing command response")

        if mode == "eof":
            actual = responses[-1] if responses else ""
        elif mode == "all":
            actual = "\n".join(responses[:len(sessions[-1])])
        else:
            actual = responses[len(sessions[-1]) - 1]
        if mode == "eq_preface":
            actual = preface + "\n" + actual

        passed = check_help(actual) if mode == "help" else actual == expected
        if setup != "NO_FOLDER":
            expected_data = EXPECTED_DATA.get(test_id, setup if isinstance(setup, list) else [])
            saved_data = json.loads(data_file.read_text(encoding="utf-8"))
            if saved_data != expected_data:
                actual += "\nSaved data mismatch: " + json.dumps(saved_data)
                passed = False
        elif data_file.exists():
            actual += "\nUnexpected data file"
            passed = False

        if test_id == "T49":
            backup = data_file.with_name("contacts.json.bak")
            if not backup.exists() or backup.read_text(encoding="utf-8") != CORRUPT:
                actual += "\nBackup missing or incorrect"
                passed = False
        if mode == "help" and passed:
            actual = "All 7 commands and examples for add, search, edit, and delete"
        return actual, passed

def cell(text):
    """Escape Markdown table characters and preserve line breaks."""
    return (str(text).replace("&", "&amp;").replace("|", "\\|")
            .replace("<", "&lt;").replace(">", "&gt;").replace("\n", "<br>"))

def describe_input(setup, sessions, mode):
    """Describe the starting data and commands for the report."""
    if setup == "NO_FOLDER":
        initial = "Missing data folder"
    elif setup == CORRUPT:
        initial = "Corrupt JSON"
    elif isinstance(setup, list):
        initial = ", ".join(contact["name"] for contact in setup)
    else:
        initial = "Empty"
    parts = []
    for commands in sessions:
        parts.append("; ".join(command or "(empty input)" for command in commands))
    text = initial + ": " + " -> restart -> ".join(parts)
    if mode == "eof" or len(sessions) > 1 and "exit" not in sessions[0]:
        text += " (EOF without exit)"
    return text

def main():
    if not APP.is_file():
        print(f"Application not found: {APP}", file=sys.stderr)
        return 1
    # Load functions without starting the application automatically.
    app_main = runpy.run_path(str(APP))["main"]
    passed_count = 0
    print("| ID | Req | Input | Expected result | Actual result | Result |")
    print("|----|-----|-------|-----------------|---------------|--------|")
    for test_id, requirement, setup, sessions, expected, mode in TESTS:
        try:
            actual, passed = run_test(app_main, test_id, setup, sessions, expected, mode)
        except Exception as error:
            actual, passed = f"{type(error).__name__}: {error}", False
        if passed:
            passed_count += 1
        result = "Pass" if passed else "Fail"
        input_text = describe_input(setup, sessions, mode)
        print(f"| {test_id} | {requirement} | {cell(input_text)} | {cell(expected)} | {cell(actual)} | {result} |")
    failed_count = len(TESTS) - passed_count
    print(f"\n{len(TESTS)} test cases: {passed_count} passed, {failed_count} failed.")
    return 1 if failed_count else 0

if __name__ == "__main__":
    sys.exit(main())