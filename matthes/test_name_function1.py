def get_formatted_name(first, middle, last):
    """Generate a neatly formatted full name"""
    full_name = f"{first} {middle} {last}"
    return full_name.title()

def test_first_middle_last():
    formatted_name = get_formatted_name('Alp', 'Özten', 'Smith')
    assert formatted_name == 'Alp Özten Smith'