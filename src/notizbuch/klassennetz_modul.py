"""Nachrichten zwischen den Geräten in einem Blattwerk-Treffpunkt.

import klassennetz as netz
netz.name()               eigener Name im Raum
netz.mitglieder()         Liste der Namen im Raum
netz.sende('anna', text)  schickt einen Text, auch an 'alle'
netz.empfange(20)         wartet bis zu 20 Sekunden auf eine Nachricht
netz.ping('anna')         Zeit in Millisekunden
"""
import json as _json
from collections import namedtuple as _nt

Nachricht = _nt('Nachricht', 'von text')


class NetzFehler(Exception):
    pass


def _rufe(art, **daten):
    import __main__
    from pyodide.ffi import can_run_sync, run_sync
    if not can_run_sync():
        raise NetzFehler('Dieser Browser kann in Python nicht auf das Netz warten. Nimm einen aktuellen Chrome, Edge oder Firefox.')
    a = _json.loads(run_sync(__main__._netz(art, _json.dumps(daten))))
    if 'fehler' in a:
        raise NetzFehler(a['fehler'])
    return a.get('wert')


def name():
    return _rufe('stand')['ich']


def mitglieder():
    return _rufe('stand')['namen']


def sende(an, text):
    """Schickt text an einen Namen oder an 'alle'."""
    if an != 'alle' and an not in mitglieder():
        raise NetzFehler(f'{an} ist nicht im Raum.')
    _rufe('sende', an=an, text=str(text))


def empfange(warte=20):
    """Gibt die nächste Nachricht zurück (.von und .text) oder None, wenn keine kommt."""
    n = _rufe('empfange', warte=float(warte))
    return Nachricht(n['von'], n['text']) if n else None


def ping(ziel):
    return _rufe('ping', ziel=ziel)['ms']


# Empfangen wird alles, was ab dem import ankommt.
_rufe('stand')
