import email.header
import imaplib


def get_conn(user, password, host='imap.gmail.com', port=993):
    try:
        conn = imaplib.IMAP4_SSL(host, port)
        conn.login(user, password)
        return conn
    except Exception as ex:
        raise Exception(f"Failed to connect to account {user}: {ex}") from ex


def receive_mail(conn):
    conn.select('INBOX', False)
    _, inbox = conn.search(None, 'UNSEEN')
    all_ids = inbox[0].split()
    if not all_ids:
        return
    last_num = all_ids[-1]
    message_id = last_num.decode('utf-8')
    print(f"Processing ONLY the last Message ID: {message_id}")
    _, data = conn.fetch(last_num, '(RFC822)')

    yield message_id, email.message_from_bytes(data[0][1])
    conn.store(last_num, '+FLAGS', r'\Seen')
