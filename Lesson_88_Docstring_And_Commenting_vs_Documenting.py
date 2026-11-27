# ---------------------------------------------
# ---Docstring And Commenting vs Documenting---
# ---------------------------------------------

def say_hello_from_diaa(name):
    '''
    This Function To Say Hello 
    From Diaa

    '''
    print(f'Hello {name} From Diaa')


# help (say_hello_from_diaa)    
# print(dir(say_hello_from_diaa))
print(say_hello_from_diaa.__doc__)