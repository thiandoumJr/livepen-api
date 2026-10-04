from datetime import datetime
import random

def get_actual_timestamp_in_millisec():
    return int(datetime.now().timestamp() * 1000)

def get_actual_timestamp_in_sec():
    return int(datetime.now().timestamp())


def random_int_from_interval(min_value, max_value):
    # min and max included
    return random.randint(min_value, max_value)


def generate_n_random_chars_as_code(nombre_de_caracteres):
    code = ''

    dictionnaire = [
            'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'J', 'K',
            'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T', 'U', 'V',
            'W', 'X', 'Y', 'Z',
            'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'j', 'k',
            'l', 'm', 'n', 'p', 'q', 'r', 's', 't', 'u', 'v',
            'w', 'x', 'y', 'z'
    ]

    # Not easily readable characters removed
    #'I', 'O', 'i', 'o'

    for i in range(nombre_de_caracteres):
        lettre_ou_chiffre = random_int_from_interval(1, 2)

        if lettre_ou_chiffre == 1:
            lettre = random_int_from_interval(0, 47)
            code += dictionnaire[lettre]
        else:
            chiffre = random_int_from_interval(1, 9)
            # 0 confusing with O an o, so removed
            code += str(chiffre)

    return code