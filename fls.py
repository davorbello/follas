from pathlib import Path
import argparse
import shutil
import yaml

config_path = Path("~/.config/fls/config.yml").expanduser()
config_template_path = Path("./config.yml")

'''
Sets the given directory as a Follas archive (.flsarch/)
'''
def init_archive(path):
    if path is None:
        metadata_path = Path(__file__).parent / ".flsarch"
        metadata_path.mkdir(parents=True, exist_ok=True)
    elif Path(path).exists():
        path = Path(path) / ".flsarch"
        path.parent.mkdir(parents=True, exist_ok=True)
    else:
        print("Error! Given path does not exists.")

def new_sheet(name):
    pass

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

    tool_description = "Follas stands for sheets in Galician. It is intended as a lightweight notetaking tool."
    parser = argparse.ArgumentParser(description=tool_description)
    subparsers = parser.add_subparsers(dest="command", help="Available Commands", required=True)

    # --- INIT Command --- #
    parser_add = subparsers.add_parser("init", help="Creates and initializes an arquive of sheets.")
    parser_add.add_argument("--archive_path", type=str, help="Directory to store the archive.")

    # --- NEW Command --- #
    parser_new = subparsers.add_parser("new", help="Creates a new sheet")
    parser_new.add_argument("sheet_name", type=str, help="Directory in folder system where to store the archive.")

    args = parser.parse_args()

    if (args.command == "init"):
        init_archive(args.archive_path)
    elif (args.command == "new"):
        pass
    else:
        pass

if __name__=="__main__":
    main()
