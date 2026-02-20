import yaml

class SchemaValidator:
    def __init__(self, schema_path):
        with open(schema_path, 'r') as f:
            config = yaml.safe_load(f)

        self.fields = config["fields"]

    def get_config(self, key):
        for field in self.fields:
            if field["name"].lower() in key.lower():
                return field
        return None

    def validate_number(self, value, field_config):
        if not value.isdigit():
            return False

        num = int(value)

        if "min" in field_config and num < field_config["min"]:
            return False

        if "max" in field_config and num > field_config["max"]:
            return False

        return True
