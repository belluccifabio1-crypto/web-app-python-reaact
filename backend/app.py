def validate_input(value):
    """
    Validate input to ensure it meets basic requirements.
    """
    if not value:
        return False, "Input cannot be empty"

    if len(value.strip()) < 3:
        return False, "Input is too short"

    return True, "Valid input"


def process_data(data):
    """
    Process input data and return a structured response.
    """
    is_valid, message = validate_input(data)

    if not is_valid:
        return {
            "status": "error",
            "message": message
        }

    return {
        "status": "success",
        "processed_value": data.strip().lower()
    }


if __name__ == "__main__":
    example_input = " Example "
    result = process_data(example_input)
    print(result)
