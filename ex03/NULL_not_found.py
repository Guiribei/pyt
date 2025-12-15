def NULL_not_found(object: any) -> int:
    type_messages = {
        None: "Nothing",
        "": "Empty",
        False: "Fake",
    }
    
    message = type_messages.get(object, "Type not found")
    if isinstance(object, float) and str(object) == "nan":
        message = "Cheese"
    elif object == 0 and not isinstance(object, bool):
        message = "Zero"
    if message == "Type not found":
        print(message)
        return 1
    else:
        print(f"{message} : {object} {type(object)}")
    return 0