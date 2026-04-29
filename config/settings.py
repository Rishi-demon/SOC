import yaml
import os


class Settings:

    # we create __init__ so when object created it calls itself

    def __init__(self):
        # Load the YAML configuration file
        self.config = self.load_config()

        # Extract specific sections
        self.LOG_SOURCES = self.config.get("log_sources", {})
        self.ALERTS = self.config.get("alerts", {})
 
    def load_config(self):
        # Get the path of config.yaml (inside same folder)

        # we are using this because this can show error when we run the script from another folder
        config_path = os.path.join(os.path.dirname(__file__), "config.yaml")

        try:
            with open(config_path, "r") as file:
                return yaml.safe_load(file)
        except FileNotFoundError:
            print("Error: config.yaml file not found!")
            return {}
        except yaml.YAMLError as e:
            print(f"Error parsing YAML file: {e}")
            return {}


# Create a global settings object
settings = Settings()