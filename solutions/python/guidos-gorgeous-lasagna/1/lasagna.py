EXPECTED_BAKE_TIME = 40
PREPARE_TIME = 2

def bake_time_remaining(elapsed_bake_time):
    """Calculate the bake time remaining.

    :param elapsed_bake_time: int - baking time already elapsed.
    :return: int - remaining bake time (in minutes) derived from 'EXPECTED_BAKE_TIME'.

    Function that takes the actual minutes the lasagna has been in the oven as
    an argument and returns how many minutes the lasagna still needs to bake
    based on the `EXPECTED_BAKE_TIME`.
    """
    return EXPECTED_BAKE_TIME - elapsed_bake_time
    
def preparation_time_in_minutes(number_of_layers):
    """Calculate the bake time remaining.

    :param : number_of_layers int - number of layers.
    :return: int - preparation time (in minutes) derived from 'number_of_layers'.

    Function that takes the number of layers of lasagna as
    an argument and returns how many minutes the lasagna layers are prepared
    based on the `number_of_layers`.
    """
    if number_of_layers > 0:
        return number_of_layers*PREPARE_TIME
    else:
        return number_of_layers
# To avoid the use of magic numbers (see: https://en.wikipedia.org/wiki/Magic_number_(programming)), you should define a PREPARATION_TIME constant.

def elapsed_time_in_minutes(number_of_layers,elapsed_bake_time):
    """Calculate the elapsed time in minutes.
    :param number_of_layers: int - number of layers
    :param elapsed_bake_time: int - baking time already elapsed.
    :return: int - elapsed time (in minutes) derived from 'number_of_layers and elapsed_bake_time'.

    Function that takes the number of layers and elapsed baking time of lasagna 
    as  arguments and returns how many minutes the lasagna took to prepare + baking
    based on the `number_of_layers and elapsed_bake_time`.
    """
    no_layers = preparation_time_in_minutes(number_of_layers)
    return no_layers + elapsed_bake_time
    
elapsed_bake_time = 10
number_of_layers = 3
print(f'Remaining baking time:{bake_time_remaining(elapsed_bake_time)}')
print(f'Prepararetion time:{preparation_time_in_minutes(number_of_layers)}')
print(f'Elapesed time: {elapsed_time_in_minutes(number_of_layers,elapsed_bake_time)}')