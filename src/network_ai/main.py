from pathlib import Path
import json
from dataclasses import asdict
from network_ai.parser.config_loader import load_config
from network_ai.parser.config_parser import parse_config
from network_ai.analyzer.config_checker import check_interfaces
from network_ai.ai.ai_analyzer import prepare_network_data,analyze_network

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
    # print(json.dumps(device_dict,indent=4,ensure_ascii=False))

    # 检查配置
    check_results = check_interfaces(device)
    # print(json.dumps(check_results,ensure_ascii=False,indent=4))

    # 接入大模型进行分析
    device_json = prepare_network_data(device,check_results)

    report = analyze_network(device_json)
    print(report)


if __name__ == "__main__":
    main()