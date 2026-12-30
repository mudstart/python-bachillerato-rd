# Reto cap. 14: ¿existe dict.flatten()?
# Forma 1: preguntarle a Python.
print(hasattr(dict, "flatten"))        # False

# Forma 2: ver todo lo que sí tiene un dict.
print([m for m in dir(dict) if not m.startswith("_")])

# Forma 3: pedir la ayuda oficial.
# help(dict.flatten) daría AttributeError.
try:
    dict.flatten
except AttributeError as e:
    print("No existe:", e)

# Forma 4: buscarla en docs.python.org.
# Si la IA la "inventó", no aparece en ninguna parte.
