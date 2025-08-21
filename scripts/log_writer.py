# scripts/log_writer.py
def write_to_log(domain, status):
    with open('logs/filter_log.txt', 'a') as log_file:
        log_file.write(f'{domain} - {status}\n')

# Contoh penggunaan
write_to_log('example1.com', 'Blocked')
