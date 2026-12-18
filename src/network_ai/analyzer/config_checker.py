from network_ai.models.network_models import NetworkDevice

def check_interfaces(device: NetworkDevice) -> list[dict]:
    check_results = []

    for interface in device.interfaces:
        if interface.admin_status == "down":
            check_results.append({
                "device": device.hostname,
                "interface": interface.name,
                "severity": "warning",
                "message": "接口处于关闭状态"
            })
        if interface.ip_address is None:
            check_results.append({
                "device": device.hostname,
                "interface": interface.name,
                "severity": "warning",
                "message": "接口缺少IP"
            })
        if interface.description is None:
            check_results.append({
                "device": device.hostname,
                "interface": interface.name,
                "severity": "info",
                "message": "接口缺少描述"
            })
    return check_results
 