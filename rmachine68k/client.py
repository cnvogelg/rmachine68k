def create_client(host="localhost", port=18861):
    try:
        import rpyc
    except ImportError:
        return None

    class Machine68kClient:
        def __init__(self, host="localhost", port=18861):
            self.client = rpyc.connect(host, port)

        def get_machine(self, cpu_str, mem_size):
            return self.client.root.get_machine(cpu_str, mem_size)

        def release_machine(self):
            return self.client.root.release_machine()

        def close(self):
            return self.client.close()

    return Machine68kClient(host=host, port=port)
