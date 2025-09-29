def ASCII(array=None):
    result = ''.join(chr(i) for i in array)
    print(result)
    return result

def hex_to_ascii(hex_string=None):
    bytes_object = bytes.fromhex(hex_string)
    print(bytes_object)
    ascii_string = bytes_object.decode("ASCII")
    print(ascii_string)
    return ascii_string

def base64_to_ascii(base64_string=None):
    import base64
    base64_bytes = bytes.fromhex(base64_string)
    message_bytes = base64.b64encode(base64_bytes)
    return message_bytes.decode('utf-8')

def bytes_and_big_intergers(int_value=None):
    from Crypto.Util.number import long_to_bytes
    if int_value.startswith("0x"):
        return hex_to_ascii(int_value[2:])
    bytes_value = long_to_bytes(int(int_value))
    string_value = bytes_value.decode('ASCII')
    print(string_value)
    return string_value

def rot13(message=None):
    import codecs
    decoded = codecs.encode(message, 'rot_13')
    print(decoded)
    return decoded


from pwn import *
def encoding_challenge():
    #!/usr/bin/env python3
    import json
    import base64
    import binascii
    import codecs
    import sys

    def decode(t, data):
        if t == 'base64':
            return base64.b64decode(data).decode('utf-8')
        elif t == 'hex':
            return binascii.unhexlify(data).decode('utf-8')
        elif t == 'bigint':
            return binascii.unhexlify(data.replace('0x', '')).decode('utf-8')
        elif t == 'rot13':
            return codecs.encode(data, 'rot_13')
        elif t == 'utf-8':
            s = ""
            for c in data:
                s += chr(c)
            return s


    r = remote('socket.cryptohack.org', 13377, level = 'debug')

    def json_recv():
        line = r.recvline()
        return json.loads(line.decode())

    def json_send(hsh):
        request = json.dumps(hsh).encode()
        r.sendline(request)

    while True:

        received = json_recv()

        if "flag" in received:
            print("FLAG: %s" % received["flag"])
            sys.exit(0)

        to_send = {
            "decoded": decode(received["type"], received["encoded"])
        }
        json_send(to_send)

encoding_challenge()