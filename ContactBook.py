contacts = {
    'Maria': {'phone': '555-0101', 'email': 'maria@example.com', 'group': 'work'}
}

def save_contact(contacts, name, details):
    contact = contacts.get(name, {'phone': None, 'email': None, 'group': None})

    for field in details.keys():
        if field not in contact:
            return f'Unknown field: {field}'

    action = 'Updated' if name in contacts else 'Added'
    contact.update(details)
    contacts[name] = contact
    return f'{action} {name}'

print(save_contact(contacts, 'James', {'phone': '555-0102', 'email': 'james@example.com', 'group': 'work'}))
print(save_contact(contacts, 'Sarah', {'phone': '555-0103', 'group': 'friends'}))
print(save_contact(contacts, 'David', {'phone': '555-0104', 'group': 'family'}))
print(save_contact(contacts, 'Lucas', {'phone': '555-0105'}))

print(save_contact(contacts, 'Sarah', {'phone': '555-0199', 'email': 'sarah@example.com'}))
print(contacts)
