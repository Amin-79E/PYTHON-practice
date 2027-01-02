contacts = {
    'Maria': {'phone': '555-0101', 'email': 'maria@example.com', 'group': 'work'}
}

def save_contact(contacts, name, details):
    contact = contacts.get(name, {})
    
    print(contact)

save_contact(contacts, 'James', {'phone': '555-0102', 'email': 'james@example.com', 'group': 'work'})
