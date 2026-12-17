import re
from network_ai.models.network_models import (
    Interface,
    BGPNeighbor,
    BGPConfig,
    NetworkDevice
)

# 提取主机名
def parse_hostname(config_text: str) -> str | None:
    host_m= re.search(r"^hostname\s+(\S+)", config_text, re.M)
    return host_m.group(1) if host_m else None

# 提取接口名称、描述、IP、掩码和管理状态
def parse_interfaces(config_text: str) -> list[Interface]:
    interfaces = []
    intf_blocks = re.findall(r"^interface\s+\S+.*?(?=\n\S|\Z)", config_text, re.M | re.S)

    for block in intf_blocks:
        intf = re.search(r"^interface\s+(\S+)", block, re.M)
        desc = re.search(r"^\s*description\s+(.+)", block, re.M)
        ip = re.search(r"^\s*ip address\s+(\d+\.\d+\.\d+\.\d+)\s+(\d+\.\d+\.\d+\.\d+)", block, re.M)
        status = re.search(r"^\s*(no shutdown|shutdown)\b", block, re.M)

        interfaces.append(
            Interface(
                name = intf.group(1),
                description = desc.group(1).strip() if desc else None,
                ip_address =  ip.group(1) if ip else None,
                subnet_mask =  ip.group(2) if ip else None,
                admin_status = ("up" if status and status.group(1) == "no shutdown" 
                                else "down")
            )
        )
    return interfaces

# 提取本地AS、邻居IP和Remote AS
def parse_bgp(config_text: str) -> BGPConfig | None:
    bgp_block_m = re.search(r"^router bgp\s+(\d+).*?(?=\n\S|\Z)", config_text, re.M | re.S)

    if not bgp_block_m:
        return None

    bgp_text = bgp_block_m.group(0)
    neighbors = re.findall(r"^\s*neighbor\s+(\d+\.\d+\.\d+\.\d+)\s+remote-as\s+(\d+)", bgp_text, re.M)

    return BGPConfig(
        local_as = int(bgp_block_m.group(1)),
        neighbors = [
            BGPNeighbor(ip=ip,remote_as=int(asn)) for ip,asn in neighbors
        ]

    )


# 组合数据结构
def parse_config(config_text: str) -> NetworkDevice:
    hostname = parse_hostname(config_text)

    if hostname is None:
        raise ValueError("配置文件中没有找到hostname")
    
    return NetworkDevice(
        hostname=hostname,
        interfaces=parse_interfaces(config_text),
        bgp=parse_bgp(config_text)
    )


    
