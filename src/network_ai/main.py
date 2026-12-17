from pathlib import Path
import json
from dataclasses import asdict
from network_ai.parser.config_loader import load_config
from network_ai.parser.config_parser import parse_config

def main():
    #配置文件路径
    project_root = Path(__file__).resolve().parents[2]
    config_path = project_root / "configs" / "PE1.cfg"
    config_text = load_config(str(config_path))
    
    # 解析配置
    device = parse_config(config_text)

    # dataclass 对象转换为普通字典
    device_dict = asdict(device)

    # 字典转换为JSON
    print(json.dumps(device_dict,indent=4,ensure_ascii=False))


if __name__ == "__main__":
    main()