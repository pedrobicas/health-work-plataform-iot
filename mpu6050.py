# Biblioteca MPU6050 MicroPython por J. Benschop
# https://github.com/j-benschop/MicroPython-MPU6050

class accel():
    def __init__(self, i2c, addr=0x68):
        self.iic = i2c
        self.addr = addr
        self.iic.start()
        self.iic.writeto(self.addr, bytearray([107, 0]))
        self.iic.stop()

    def get_raw_values(self):
        self.iic.start()
        a = self.iic.readfrom_mem(self.addr, 0x3B, 14)
        self.iic.stop()
        return a

    def get_ints(self):
        b = self.get_raw_values()
        c = []
        for i in b:
            c.append(i)
        return c

    def bytes_toint(self, firstbyte, secondbyte):
        if not firstbyte & 0x80:
            return firstbyte << 8 | secondbyte
        return - (0x10000 - (firstbyte << 8 | secondbyte))

    def get_values(self):
        raw_ints = self.get_raw_values()
        values = {}
        values["AcX"] = self.bytes_toint(raw_ints[0], raw_ints[1])
        values["AcY"] = self.bytes_toint(raw_ints[2], raw_ints[3])
        values["AcZ"] = self.bytes_toint(raw_ints[4], raw_ints[5])
        values["Tmp"] = self.bytes_toint(raw_ints[6], raw_ints[7]) / 340.0 + 36.53
        values["GyX"] = self.bytes_toint(raw_ints[8], raw_ints[9])
        values["GyY"] = self.bytes_toint(raw_ints[10], raw_ints[11])
        values["GyZ"] = self.bytes_toint(raw_ints[12], raw_ints[13])
        return values  # Retorna um dicionário com todos os valores

    def val_test(self):  # Funcao de teste
        print("Testando valores...")
        while True:
            print(self.get_values())
            time.sleep(0.05)