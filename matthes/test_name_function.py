from name_function import get_formatted_name

def test_first_last_():
    """Do names like 'Alp Özten' work?"""
    formatted_name = get_formatted_name('Alp', 'Özten')
    assert formatted_name == 'Alp Özten'
