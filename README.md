# Descriptor Toolkit

Bitcoin output descriptors without the footguns: BIP380 checksum creation/verification and a multisig descriptor builder (wsh, sh-wsh, Taproot multi_a).

Standard library only. Offline. No dependencies.

## Install

```bash
pip install git+https://github.com/deyman12/descriptor-toolkit.git
```

## Usage

```bash
descriptor-toolkit checksum "wpkh([d34db33f/84h/0h/0h]xpub.../0/*)"
descriptor-toolkit verify "raw(deadbeef)#89f8spxm"
descriptor-toolkit multisig 2 xpubA.../0/* xpubB.../0/* xpubC.../0/*
descriptor-toolkit multisig 2 --wrapper sh-wsh xpubA.../0/* xpubB.../0/* xpubC.../0/*
```

## Notes

- The checksum is BIP380 exactly: the spec vector `raw(deadbeef)#89f8spxm` verifies, and a single-character error is always detected.
- Keys may carry origin info, e.g. `[d34db33f/48h/0h/0h/2h]xpub.../0/*`.
- This tool builds and checks descriptor strings. It does not derive addresses or sign; import the result into your wallet software and verify the first address there before funding.

## License

MIT
