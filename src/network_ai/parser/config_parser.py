import re

# 提取主机名
def parse_hostname(config_text: str) -> str:
    host_m= re.search(r"^hostname\s+(\S+)", config_text, re.M)
    hostname = host_m.group(1) if host_m else None
    return hostname

# 提取接口名称、描述、IP、掩码和管理状态
def parse_interfaces(config_text: str) -> list:
    interfaces = []
    intf_blocks = re.findall(r"^interface\s+\S+.*?(?=\n\S|\Z)", config_text, re.M | re.S)

    for block in intf_blocks:
        intf = re.search(r"^interface\s+(\S+)", block, re.M)
        desc = re.search(r"^\s*description\s+(.+)", block, re.M)
        ip = re.search(r"^\s*ip address\s+(\d+\.\d+\.\d+\.\d+)\s+(\d+\.\d+\.\d+\.\d+)", block, re.M)
        status = re.search(r"^\s*(no shutdown|shutdown)\b", block, re.M)

        interfaces.append({
            "name": intf.group(1),
            "description": desc.group(1).strip() if desc else None,
            "ip_address": ip.group(1) if ip else None,
            "subnet_mask": ip.group(2) if ip else None,
            "admin_status": "up" if status and status.group(1) == "no shutdown" else "down",
        })
    return interfaces

# 提取本地AS、邻居IP和Remote AS
def parse_bgp(config_text: str) -> dict:
    bgp = {}
    bgp_block_m = re.search(r"^router bgp\s+(\d+).*?(?=\n\S|\Z)", config_text, re.M | re.S)
    if bgp_block_m:
        bgp_text = bgp_block_m.group(0)
        neighbors = re.findall(r"^\s*neighbor\s+(\d+\.\d+\.\d+\.\d+)\s+remote-as\s+(\d+)", bgp_text, re.M)
        bgp = {
        "local_as": int(bgp_block_m.group(1)),
        "neighbors": [{"ip": ip, "remote_as": int(asn)} for ip, asn in neighbors]
        }
    return bgp

# 组合数据结构
def parse_config(config_text: str) -> dict:
    return {
        "hostname": parse_hostname(config_text),
        "interfaces": parse_interfaces(config_text),
        "bgp": parse_bgp(config_text)
    }
