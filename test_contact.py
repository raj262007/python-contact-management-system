from contacts_manager import validate_phone, validate_email, search_contacts

def test_validate_phone():
    valid, phone = validate_phone("9876543210")
    assert valid is True
    assert phone == "9876543210"

def test_invalid_phone():
    valid, phone = validate_phone("123")
    assert valid is False

def test_validate_email():
    assert validate_email("test@gmail.com") is True
    assert validate_email("testgmail.com") is False

def test_search_contacts():
    contacts = {
        "Shivam": {"phone": "9999999999"},
        "Rohit": {"phone": "8888888888"}
    }
    results = search_contacts(contacts, "am")
    assert "Shivam" in results
    assert "Rohit" not in results
    print("✅ Contact displayed successfully")
