import re

# some handy functions for parsing strings!

def cast_to_type(string, t):
    try:
        return t(string)
    except ValueError:
        return None

def cast_to_vector3(string, vectorType):
    if len(string) <= 2:
        return None
    if string[0] != "(" or string[-1] != ")":
        return None

    components = re.sub(r"\(|\)| ","", string).split(",", 2)
    if len(components) == 3:
        try:
            for i in range(len(components)):
                components[i] = vectorType(components[i])
            vector = (vectorType(components[0]), vectorType(components[1]), vectorType(components[2]))
            return vector
        except ValueError: pass
    return None

# the configuration class itself

class Config:
    def __init__(self, config_spec):
        self.config_spec = config_spec
        self.config = {}

    def read_config_statement(self, statement):
        # ingnore spaces and newlines
        statement = re.sub(" |\n|\x00", "", statement)
        # config line begining with " is a comment
        if len(statement) == 0 or statement[0] == '"':
            return
        tokens = statement.split("=", 1)
        if len(tokens) != 2:
            print("CONFIG WARNING: failed to parse config line '" + statement + "'")
            return
        key = tokens[0]
        value_str = tokens[1]

        value = cast_to_type(value_str, int)
        value_type = int
        if value == None:
            value = cast_to_type(value_str, float)
            value_type = float
        if value == None:
            value = cast_to_vector3(value_str, int)
            value_type = (int, int, int)
        if value == None:
            value = cast_to_vector3(value_str, float)
            value_type = (float, float, float)
        if value == None:
            value = value_str
            value_type = str

        if key not in self.config_spec:
            print("CONFIG WARNING: unknown key '{}':\n '{}'".format(key, statement))
            return
        if self.config_spec[key] != value_type:
            print("CONFIG WARNING: invalid value type on key '{}':\n'{}'".format(key, statement))
            print(ord(statement[-1]))
            return
        
        # if all else fails, save as string
        self.config[key] = value

    def is_config_complete(self):
        for requirement in self.config_spec.keys():
            if requirement not in self.config:
                return (False, requirement)
        return (True, "")

    def read_config_file(self, file_name):
        file = open(file_name, "r")
        for line in file:
            self.read_config_statement(line)
        file.close()

    def get(self, key: str):
        return self.config[key]
