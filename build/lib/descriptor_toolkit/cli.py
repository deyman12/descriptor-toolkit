"""Descriptor Toolkit CLI.

checksum: append the BIP380 checksum to a descriptor.
verify:   check a descriptor's checksum.
multisig: build wsh(sortedmulti(m, keys...)) with
          checksum, ready to import into a wallet.
"""
import argparse
import sys

from descriptor_toolkit.descriptors import (
    checksum_check, checksum_create)


def build_multisig(threshold: int, keys: list,
                   wrapper: str = "wsh") -> str:
    if not 1 <= threshold <= len(keys):
        raise ValueError("threshold must be between 1 "
                         "and the number of keys")
    if wrapper not in ("wsh", "sh-wsh", "tr"):
        raise ValueError("wrapper must be wsh, sh-wsh, "
                         "or tr")
    inner = f"sortedmulti({threshold}," + ",".join(keys) + ")"
    if wrapper == "wsh":
        desc = f"wsh({inner})"
    elif wrapper == "sh-wsh":
        desc = f"sh(wsh({inner}))"
    else:
        desc = f"tr(NUMS,{inner.replace('sortedmulti', 'multi_a')})"
    return checksum_create(desc)


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="descriptor-toolkit")
    sub = parser.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("checksum")
    c.add_argument("descriptor")
    v = sub.add_parser("verify")
    v.add_argument("descriptor")
    m = sub.add_parser("multisig")
    m.add_argument("threshold", type=int)
    m.add_argument("keys", nargs="+",
                   help="xpubs or pubkeys, optionally "
                        "with [fingerprint/path] origin")
    m.add_argument("--wrapper", default="wsh",
                   choices=["wsh", "sh-wsh", "tr"])
    args = parser.parse_args(argv)
    try:
        if args.cmd == "checksum":
            print(checksum_create(args.descriptor))
        elif args.cmd == "verify":
            ok = checksum_check(args.descriptor)
            print("valid" if ok else "INVALID checksum")
            return 0 if ok else 1
        else:
            print(build_multisig(args.threshold, args.keys,
                                 args.wrapper))
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
