print("Testing input...")
try:
    name = input("What's your name? ")
    print(f"Hello, {name}!")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
