import pyshark

def capture_http_traffic(interface='eth0'):
    capture = pyshark.LiveCapture(interface=interface, display_filter='http')
    traffic_data = []
    
    blocked_sites = ["example.com", "blockedsite.com", "pornsite.com"]  # Daftar blokir

    for packet in capture.sniff_continuously(packet_count=10):
        if 'HTTP' in packet:
            try:
                host = packet.http.host
                uri = packet.http.request_uri
                if any(blocked_site in host for blocked_site in blocked_sites):
                    traffic_data.append(f"WARNING: Blocked site visited: {host}{uri}")
                else:
                    traffic_data.append(f"Website visited: {host}{uri}")
            except AttributeError:
                pass

    return traffic_data
