def all_thing_is_obj(object: any) -> int:

    type_messages = {
        list: "List",
        tuple: "Tuple",
        set: "Set",
        dict: "Dict",
        str: f"{object} is in the kitchen",
    }
    
    obj_type = type(object)
    message = type_messages.get(obj_type, "Type not found")
    print(f"{message} : {obj_type}" if obj_type in type_messages else message)
    
    return 42