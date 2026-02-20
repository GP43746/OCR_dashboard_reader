import yaml

class CorrectionEngine:
    def __init__(self, config_path):
        with open(config_path, 'r') as f:
            config = yaml.safe_load(f)

        self.number_map = config["number_map"]

    def correct_number(self, value):
        for k, v in self.number_map.items():
            value = value.replace(k, v)

        value = ''.join(c for c in value if c.isdigit())
        return value
