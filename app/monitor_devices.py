from scapy.all import ARP, Ether, srp

def scan_network(target_ip):
    arp_request = ARP(pdst=target_ip)  # Memindai IP jaringan Wi-Fi
    broadcast = Ether(dst="ff:ff:ff:ff:ff:ff")
    arp_request_broadcast = broadcast/arp_request

    # Kirimkan paket ARP broadcast ke semua perangkat di jaringan
    answered_list = srp(arp_request_broadcast, timeout=1, verbose=False)[0]

    devices_list = []
    for element in answered_list:
        # Menambahkan IP dan MAC address perangkat yang terhubung
        device_info = {"ip": element[1].psrc, "mac": element[1].hwsrc}
        devices_list.append(device_info)

    return devices_list
