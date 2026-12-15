from pathlib import Path

def load_config(file_path: str) -> str:
    """
    读取网络设备配置文件。
    Args:
        file_path: 配置文件路径
    
    Returns:
        配置文件的完整文本
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(
            f"配置文件不存在: {path}"
        )

    if not path.is_file():
        raise ValueError(
            f"指定路径不是文件:{path}"
        )
    
    return path.read_text(encoding="utf-8")
