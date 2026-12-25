#!/usr/bin/env python3
"""Lee la bateria de unos Logitech G321 (046d:0b39) por hidraw."""
import fcntl, glob, os, select, time

def nodo():
    for h in glob.glob('/sys/class/hidraw/hidraw*'):
        try:
            if '0000046D:00000B39' in open(h + '/device/uevent').read().upper():
                return '/dev/' + os.path.basename(h)
        except OSError:
            pass

def bateria():
    dev = nodo()
    if not dev:
        return None
    try:
        fd = os.open(dev, os.O_RDWR | os.O_NONBLOCK)
    except OSError:
        return None
    try:
        buf = bytearray(67)
        buf[0], buf[1] = 0x24, 0x2B
        # HIDIOCSFEATURE(len)
        fcntl.ioctl(fd, 0xC0004806 | (len(buf) << 16), buf)
        fin = time.monotonic() + 0.8
        while (resto := fin - time.monotonic()) > 0:
            if not select.select([fd], [], [], resto)[0]:
                break
            r = os.read(fd, 64)
            if r[:4] == b'\x27\x2b\x00\x0b' and len(r) > 14 and r[14] <= 100:
                return r[14]
    except OSError:
        pass
    finally:
        os.close(fd)
    return None

if __name__ == '__main__':
    print(bateria())
