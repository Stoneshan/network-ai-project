from pathlib import Path
from network_ai.parser.config_loader import load_config

def main():
    project_root = Path(__file__).resolve().parents[2]
    #print(project_root)
    config_path = project_root / "configs" / "PE1.cfg"
    config_text = load_config(str(config_path))

    print("===========设备配置================")
    print(config_text)

    print("\n配置文件读取成功!")
    print(f"总字符数:{len(config_text)}")

if __name__ == "__main__":
    main()