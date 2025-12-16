import os

def append_to_file(filename, text):
    """Agrega texto al final de un archivo txt."""
    try:
        with open(filename, 'a') as f:
            f.write(str(text) + '\n')
    except Exception as e:
        print("error"+e)