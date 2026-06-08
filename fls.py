from pathlib import Path
import shutil
import yaml

config_path = Path("~/.config/fls/config.yml")
config_template_path = Path("./config.yml")

def main():
    # Creates default configuration for the first time
    if not config_path.exists():
        config_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(config_template_path, config_path)

    # Loads configuration
    config = None
    try:
        with open(config_path, "r") as file:
            config = yaml.safe_load(file)
    except FileNotFoundError:
        print(f"Error: File '{config_path}' does not exist.")
    except yaml.YAMLError as er:
        print(f"Error while parsing configuration YAML: {er}")
    except Exception as er:
        print(f"Unexpected error: {er}")

    print(config)

if __name__=="__main__":
    main()
