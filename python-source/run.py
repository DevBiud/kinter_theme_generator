import sys, os, json

from pathlib import Path

here = Path(__file__).parent.resolve()
config_file = "config.json"
config_path = str(here)+f"/../{config_file}"

main = "main.py"
run_path = f"{here}/{main}"

try:
    with open(config_path, 'r') as config:
        configs = json.load(config)
except FileNotFoundError:
    print(f"Couldn't find file \"{config_file}\"")
    print(f"Path is: {config_path}")
except json.JSONDecodeError:
    print(f"Couldn't decode \"{config_file}\"")

here = configs["here"]
env_path = f"{here}{configs["env"]}"

cmd = f"source {env_path}/bin/activate ; python {run_path}"

os.system(cmd)