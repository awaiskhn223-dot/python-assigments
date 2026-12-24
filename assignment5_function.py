# Q1. Greeting function (Easy). Write greet(name, city="Islamabad") that returns Hello Ali from Islamabad!. Call it once with the default city and once with a different city.
def greet(name, city="Islamabad"):
    return f"Hello {name} from {city}!"

print(greet("Awais"))
print(greet("Awais", "Peshawar"))