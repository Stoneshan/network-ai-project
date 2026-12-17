from dataclasses import dataclass,field

# 设备接口
@dataclass
class Interface:
    name: str
    description: str | None
    ip_address: str | None
    subnet_mask: str | None
    admin_status: str

# BGP邻居
@dataclass
class BGPNeighbor:
    ip: str
    remote_as: int

# BGP配置
@dataclass
class BGPConfig:
    local_as: int
    neighbors: list[BGPNeighbor] = field(default_factory=list)

# 设备配置
@dataclass
class NetworkDevice:
    hostname: str
    interfaces: list[Interface] = field(default_factory=list)
    bgp: BGPConfig | None = None


# device1 = NetworkDevice(hostname="PE1")
# device2 = NetworkDevice(hostname="PE2")

# device1.interfaces.append(
#     Interface("G0/0/1","TO_CE1","10.1.1.1",
#               "255.255.255.0","up")
# )

# print(device1.interfaces)
# print(device2.interfaces)