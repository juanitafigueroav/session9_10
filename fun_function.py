def bond_greet(name):
    """
       Returns the bong greet:
       :param name: the name to use
       :return: string
     """
    return f"The name is, {name}"

def create_bond_name(first_name, last_name):
    """
    Returns: last name, first name last name
           :param first_name:
           :param last_name:
           :return:
    """
    return f"{last_name}, {first_name} {last_name}"

last_name = "Figueroa"
first_name = "Juanita"
print(bond_greet(create_bond_name(first_name, last_name)))