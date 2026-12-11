import sys
sys.path.insert(0, "src")
from descriptor_toolkit.cli import build_multisig
from descriptor_toolkit.descriptors import (
    checksum_check, checksum_create)


def test_spec_vector():
    assert checksum_check("raw(deadbeef)#89f8spxm")
    assert checksum_create("raw(deadbeef)") == \
        "raw(deadbeef)#89f8spxm"
    assert not checksum_check("raw(deedbeef)#89f8spxm")


def test_multisig_builder():
    keys = ["xpubA/0/*", "xpubB/0/*", "xpubC/0/*"]
    desc = build_multisig(2, keys)
    assert desc.startswith("wsh(sortedmulti(2,")
    assert checksum_check(desc)
    desc2 = build_multisig(2, keys, "sh-wsh")
    assert desc2.startswith("sh(wsh(sortedmulti(2,")
    assert checksum_check(desc2)


def test_bad_threshold():
    try:
        build_multisig(4, ["xpubA/0/*"])
        assert False
    except ValueError:
        pass


if __name__ == "__main__":
    import traceback
    failed = 0
    for _name, _fn in sorted(globals().items()):
        if _name.startswith("test_") and callable(_fn):
            try:
                _fn()
                print(f"PASS {_name}")
            except Exception:
                failed += 1
                traceback.print_exc()
    raise SystemExit(1 if failed else 0)
