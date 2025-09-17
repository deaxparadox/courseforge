from jsonschema import validate, ValidationError

def validate_output(parsed, schema):
    try:
        validate(instance=parsed, schema=schema)
        return True
    except ValidationError as e:
        print("Validation error:", e)
        return False