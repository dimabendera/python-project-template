import os
import sys
from hydra import compose, initialize
from omegaconf import OmegaConf


class ConfigInitializer:
    def __init__(self):
        self.config_name = os.environ.get("ENV", "default")
        self.config_path = "./"
        overrides = [arg for arg in sys.argv[1:] if not arg.startswith("-") and len(arg.split("=")) == 2]

        initialize(config_path=self.config_path)
        self.config = compose(config_name=self.config_name,
                              overrides=overrides)

    def get_config(self):
        return self.config

    def print_config(self):
        print(OmegaConf.to_yaml(self.config))


config_initializer = ConfigInitializer()
config = config_initializer.get_config()
