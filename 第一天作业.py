hostname = "C8Kv1"
ip = "192.168.1.1"
vendor = "Cisco"
model = "C8000v"
os_version = "IOS-XE 17.3.4"
print("====== 设备信息 =======")
print(f"{"设备名称":<8}：{hostname}")
print(f"{"管理地址":<8}：{ip}")
print(f"{"厂商":<10}：{vendor}")
print(f"{"型号":<10}：{model}")
print(f"{"系统版本":<8}：{os_version}")
print("=======================")


from ast import mod
import random
def gen_ip():
    return(f"{random.randint(0, 255)}.{random.randint(0, 255)}.{random.randint(0, 255)}.{random.randint(0, 255)}")
ip = gen_ip()
print(ip)


print("======== IP地址规划表 =========")
print("设备名称\t\t管理地址\t\t角色")
print("-" * 52)
print("CoreSwitch\t\t10.1.1.1\t\t核心交换机")
print("Firewall\t\t10.1.1.2\t\t防火墙")
print("WLC\t\t\t10.1.1.3\t\t无线控制器")
print("-" * 52)

