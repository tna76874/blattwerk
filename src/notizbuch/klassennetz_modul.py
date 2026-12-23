"""Nachrichten zwischen den Computern im Klassennetz.

import klassennetz as netz
netz.name()               eigener Name im Raum
netz.mitglieder()         Liste der Namen im Raum
netz.sende('anna', text)  schickt einen Text, auch an 'alle'
netz.empfange(20)         wartet bis zu 20 Sekunden auf eine Nachricht
netz.ping('anna')         Zeit in Millisekunden
"""
import json as _json
import time as _time
from collections import namedtuple as _nt

_BASIS = 'http://localhost:8765/netz'
Nachricht = _nt('Nachricht', 'von text')
_wartend = []
_nr = None


class NetzFehler(Exception):
    pass


def _rufe(pfad, daten=None, warte=30):
    from js import XMLHttpRequest
    x = XMLHttpRequest.new()
    x.open('GET' if daten is None else 'POST', _BASIS + pfad, False)
    x.timeout = int(warte * 1000)
    try:
        if daten is None:
            x.send()
        else:
            x.setRequestHeader('Content-Type', 'application/json')
            x.send(_json.dumps(daten))
    except Exception:
        raise NetzFehler('Die Blattwerk-Brücke antwortet nicht. Läuft das Programm noch?') from None
    if x.status != 200:
        raise NetzFehler(x.responseText)
    return _json.loads(x.responseText)


def _stand():
    s = _rufe(f'?ab={2 ** 52}')
    if not s.get('raum'):
        raise NetzFehler('Du bist in keinem Raum. Öffne die Seite „Klassennetz“ und tritt bei.')
    return s


def name():
    return _stand()['ich']


def mitglieder():
    return [m['name'] for m in _stand()['raum']['mitglieder']]


def sende(an, text):
    """Schickt text an einen Namen oder an 'alle'."""
    s = _stand()
    if an != 'alle' and an not in [m['name'] for m in s['raum']['mitglieder']]:
        raise NetzFehler(f'{an} ist nicht im Raum.')
    _rufe('/sende', {'an': an, 'dienst': 'text', 'inhalt': str(text)})


def _hole(pfad):
    global _nr
    s = _rufe(f'{pfad}?ab={_nr}')
    if not s.get('raum'):
        raise NetzFehler('Der Raum ist geschlossen.')
    _nr = s['nr']
    for e in s['post']:
        n = e.get('n')
        if n and n['dienst'] == 'text' and n['von'] != s['ich']:
            _wartend.append(Nachricht(n['von'], n.get('inhalt', '')))


def empfange(warte=20):
    """Gibt die nächste Nachricht zurück (.von und .text) oder None, wenn keine kommt."""
    ende = _time.time() + warte
    if not _wartend:
        _hole('')
    while not _wartend and _time.time() < ende:
        _time.sleep(0.2)
        _hole('')
    return _wartend.pop(0) if _wartend else None


def ping(ziel):
    return _rufe('/ping', {'ziel': ziel})['ms']


# Empfangen wird alles, was ab dem import ankommt.
_nr = _stand()['nr']
