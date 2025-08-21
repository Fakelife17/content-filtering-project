from datetime import datetime

def packet_callback(packet):
    if packet.haslayer(HTTPRequest):
        http_layer = packet.getlayer(HTTPRequest)
        host = http_layer.Host.decode()
        path = http_layer.Path.decode()
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

        log_message = f"{timestamp} | Host: {host}, Path: {path}"
        logging.info(log_message)
        print(log_message)
