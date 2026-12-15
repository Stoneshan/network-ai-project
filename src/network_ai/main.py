from pathlib import Path
import json
from network_ai.parser.config_loader import load_config
from network_ai.parser import config_parser
def main():
    #配置文件路径
    project_root = Path(__file__).resolve().parents[2]
    config_path = project_root / "configs" / "PE1.cfg"
    config_text = load_config(str(config_path))
    
    # 解析配置
    parsed_data = config_parser.parse_config(config_text)

    print(json.dumps(parsed_data,indent=4,ensure_ascii=False))

if __name__ == "__main__":
    main()