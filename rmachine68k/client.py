def create_client(host="localhost", port=18861):
    try:
        import rpyc
    except ImportError:
        return None

    class RMachine68kClient:
        def __init__(self, host="localhost", port=18861):
            self.client = rpyc.connect(host, port)
            self.open = True

        def create_machine(self, cpu_name, ram_size_kib):
            return self.client.root.create_machine(cpu_name, ram_size_kib)

        def release_machine(self):
            return self.client.root.release_machine()

        def close(self):
            if not self.open:
                raise RuntimeError("RMachine68kClient already closed!")
            self.open = False
            return self.client.close()

    return RMachine68kClient(host=host, port=port)


def create_machine(client, cpu_name="68000", ram_size_kib=1024, auto_close=True):
    class RMachine68k:
        def __init__(self, client, cpu_name, ram_size_kib, auto_close=True):
            self.client = client
            self.cpu_name = cpu_name
            self.ram_size_kib = ram_size_kib
            self.auto_close = auto_close
            # setup machine
            self.rmachine = client.create_machine(cpu_name, ram_size_kib)
            # setup cpu, mem, traps
            self.cpu = self.rmachine.cpu
            self.mem = self.rmachine.mem
            self.traps = self.rmachine.traps

        def cleanup(self):
            self.client.release_machine()
            if self.auto_close:
                self.client.close()

    return RMachine68k(client, cpu_name, ram_size_kib, auto_close)
