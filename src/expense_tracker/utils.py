VALID_COMMANDS = ["add", "update", "delete", "list", "summary"]

def validate_input(user_input: list) -> tuple:
    '''
    Function validates user input, 
    making sure only valid command and arguments are accepted. 
    Input: list of arguments from the user's command line. 
    Output: tuple (False, error (str)) if invalid, (True, "") if valid. 
    '''
    if len(user_input) == 0:
        return False, "INVALID INPUT: at least one argument is required." 
    else:
        command = user_input[0]
        if command not in VALID_COMMANDS:
            return False, f"INVALID INPUT: only the following commands accepted - {VALID_COMMANDS}"
        if command == "add":
            pass
        if command == "update":
            pass
        if command == "delete":
            if len(user_input) == 1:
                return False, "INVALID INPUT: expense ID required. Example: delete --id 2"
            try:
                e_id = int(user_input[1])
            except ValueError:
                return False, "INVALID INPUT: expense ID must be an integer. Example: delete --id 2"
        if command == "list":
            if len(user_input) != 1 and len(user_input) != 3:
                return False, "INVALID INPUT: "
            # Month needs to be an integer
        if command == "summary":
            if len(user_input) != 1 and len(user_input) != 3:
                return False, "INVALID INPUT: too many arguments."
            # Month needs to be an integer

    return True, ""

def parse_input(user_input: str) -> tuple:
    '''
    Function parses user input, 
    extracting the command and the data for the corresponding expense entry. 
    Input: list of arguments from the user's command line. 
    Output: . 
    '''
    pass