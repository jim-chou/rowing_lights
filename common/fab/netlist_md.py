"""Write a plain-text netlist (netlist.md) next to a KiCad schematic, for agents and reviewers.

The schematic is the source; netlist.md is generated from it and must not be edited by hand.

    python common/fab/netlist_md.py designs/d18650/combined/kicad/boatlight.kicad_sch
    python common/fab/netlist_md.py --check designs/d18650/combined/kicad/boatlight.kicad_sch

--check regenerates into memory and exits 1 if netlist.md is missing or out of date.
Needs kicad-cli (KiCad 10); set KICAD_CLI if it is not at the default Windows path.
"""
import argparse
import os
import sys

VERSION = "0.1.1"


class _HelpFormatter(argparse.RawDescriptionHelpFormatter, argparse.ArgumentDefaultsHelpFormatter):
    pass


def _parse_args(argv=None):
    ap = argparse.ArgumentParser(
        description=__doc__,
        epilog=f"Version: {VERSION}",
        formatter_class=_HelpFormatter,
    )
    ap.add_argument("schematics", metavar="SCHEMATIC", nargs="+", help="one or more .kicad_sch files")
    ap.add_argument("--check", action="store_true",
                    help="regenerate into memory and exit 1 if netlist.md is missing or out of date")
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return ap.parse_args(argv)


if __name__ == "__main__":
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import re
import subprocess
import tempfile
import xml.etree.ElementTree as ET

KICAD_CLI = os.environ.get('KICAD_CLI', r'C:\Program Files\KiCad\10.0\bin\kicad-cli.exe')
FIELDS = ('LCSC', 'MPN', 'Manufacturer')


def natkey(s):
    return [int(t) if t.isdigit() else t for t in re.split(r'(\d+)', s)]


def netname(n):
    return n[1:] if n.startswith('/') else n


def pinname(func, pin):
    # KiCad writes "<name>_<pin>" when a name repeats on a symbol; "~" or "" means unnamed
    if func and func.endswith('_' + pin):
        func = func[: -len(pin) - 1]
    return '' if func in (None, '', '~') else func


def export_xml(sch):
    fd, path = tempfile.mkstemp(suffix='.xml')
    os.close(fd)
    try:
        r = subprocess.run([KICAD_CLI, 'sch', 'export', 'netlist', '--format', 'kicadxml', '-o', path, sch],
                           capture_output=True, text=True)
        if r.returncode:
            sys.exit(f'kicad-cli failed on {sch}:\n{r.stdout}{r.stderr}')
        return ET.parse(path).getroot()
    finally:
        os.remove(path)


def render(sch):
    root = export_xml(sch)
    tb = root.find('design/sheet/title_block')
    title = (tb.findtext('title') or '').strip() if tb is not None else ''
    rev = (tb.findtext('rev') or '').strip() if tb is not None else ''

    comps = {}
    for c in root.find('components').findall('comp'):
        f = {x.get('name'): (x.text or '').strip() for x in c.findall('fields/field')}
        props = {p.get('name'): p.get('value') for p in c.findall('property')}
        comps[c.get('ref')] = dict(
            value=(c.findtext('value') or '').strip(),
            footprint=(c.findtext('footprint') or '').strip(),
            description=(c.findtext('description') or '').strip(),
            fields={k: f[k] for k in FIELDS if f.get(k)},
            dnp='dnp' in props, pins=[])

    nets = []
    for n in root.find('nets').findall('net'):
        name = netname(n.get('name'))
        nodes = [(x.get('ref'), x.get('pin'), pinname(x.get('pinfunction'), x.get('pin'))) for x in n.findall('node')]
        nc = name.startswith('unconnected-')
        for ref, pin, pn in nodes:
            if ref in comps:
                comps[ref]['pins'].append((pin, pn, 'not connected' if nc else name))
        if not nc:
            nets.append((name, sorted(nodes, key=lambda t: (natkey(t[0]), natkey(t[1])))))

    out = [f'# Netlist: {title}' + (f' (rev {rev})' if rev else ''), '',
           f'Generated from `{os.path.basename(sch)}` by `common/fab/netlist_md.py`. Do not edit by hand: '
           'change the schematic, then rerun the script. `--check` fails if this file is out of date.', '',
           'Net names are as KiCad gives them, without the leading `/` of local labels. '
           'A pin is written `REF.PIN` and, where the symbol names it, `REF.PIN (NAME)`. '
           'Auto-named nets (`Net-(...)`) are wired connections with no label.', '',
           f'{len(comps)} parts, {len(nets)} nets.', '', '## Parts', '']
    for ref in sorted(comps, key=natkey):
        c = comps[ref]
        bits = [f'**{ref}**', c['value']]
        bits += [f'{k} {v}' for k, v in c['fields'].items()]
        bits.append(f'`{c["footprint"]}`' if c['footprint'] else 'no footprint')
        if c['dnp']:
            bits.append('DNP')
        out.append('- ' + ' · '.join(bits))
        if c['description']:
            out.append(f'  - {c["description"]}')
        pins = sorted(c['pins'], key=lambda t: natkey(t[0]))
        if pins:
            out.append('  - pins: ' + '; '.join(f'{p}{" " + n if n else ""} → {net}' for p, n, net in pins))
    out += ['', '## Nets', '']
    for name, nodes in sorted(nets, key=lambda t: (t[0].startswith('Net-('), natkey(t[0]))):
        out.append(f'- **{name}** ({len(nodes)}): ' +
                   ', '.join(f'{r}.{p}' + (f' ({pn})' if pn else '') for r, p, pn in nodes))
    return '\n'.join(out) + '\n'


def main(schs, check=False, rec=None):
    if rec is not None:
        rec.work['files'] = len(schs)
        rec.work['check'] = check
        for sch in schs:
            rec.add_file(sch)
    bad = 0
    for sch in schs:
        md = os.path.join(os.path.dirname(os.path.abspath(sch)), 'netlist.md')
        text = render(sch)
        if check:
            cur = open(md, encoding='utf-8').read() if os.path.exists(md) else None
            if cur != text:
                print(f'{md} is out of date: run python common/fab/netlist_md.py {sch}')
                bad = 1
        else:
            with open(md, 'w', encoding='utf-8', newline='\n') as f:
                f.write(text)
            print(f'wrote {md}')
    return bad


if __name__ == '__main__':
    with perflog.run(__file__, VERSION) as rec:
        sys.exit(main(_ARGS.schematics, _ARGS.check, rec))
