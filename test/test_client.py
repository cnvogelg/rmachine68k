import rmachine68k


def rmachine68k_client_connect_test(remote_client):
    pass


def rmachine68k_client_machine_test(remote_machine):
    assert remote_machine.cpu is not None
    assert remote_machine.mem is not None
    assert remote_machine.traps is not None
    # proxy method
    assert remote_machine.execute is not None


def rmachine68k_client_machine_cfg_test(remote_machine):
    assert remote_machine.cpu.get_cpu_name() == "68000"
    assert remote_machine.mem.get_ram_size_kib() == 1024


def rmachine68k_client_machine_himem_test(remote_client):
    machine = rmachine68k.create_machine(
        remote_client,
        cpu_name="68020",
        ram_size_kib=1024,
        himem_size_kib=64,
        auto_close=False,
    )
    mem = machine.mem
    assert mem.has_himem()
    assert mem.get_himem_size_kib() == 64
    assert mem.get_himem_size_bytes() == 64 * 1024
    assert mem.get_himem_base() == rmachine68k.HIMEM_DEFAULT_BASE

    mem.w32(0x01000000, 0xCAFEBABE)
    assert mem.r32(0x01000000) == 0xCAFEBABE
    mem.w_block(0x01001000, b"hello")
    assert mem.r_block(0x01001000, 5) == b"hello"

    machine.cleanup()


def rmachine68k_client_machine_himem_custom_base_test(remote_client):
    base = 0x02000000
    machine = rmachine68k.create_machine(
        remote_client,
        cpu_name="68020",
        ram_size_kib=1024,
        himem_size_kib=64,
        himem_base=base,
        auto_close=False,
    )
    mem = machine.mem
    assert mem.get_himem_base() == base
    mem.w32(base, 0x12345678)
    assert mem.r32(base) == 0x12345678

    machine.cleanup()


def rmachine68k_client_machine_himem_disabled_test(remote_machine):
    assert not remote_machine.mem.has_himem()
    assert remote_machine.mem.get_himem_base() == 0
    assert remote_machine.mem.get_himem_size_kib() == 0
