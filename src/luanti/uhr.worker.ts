/** Eine Uhr, die auch weiterläuft, wenn der Tab im Hintergrund liegt: Browser bremsen dort setTimeout, aber nicht in einem Worker. */
const l = new Map<number, ReturnType<typeof setTimeout>>();
onmessage = (e: MessageEvent<[number, number]>) => { const [nr, ms] = e.data; if (ms < 0) { clearTimeout(l.get(nr)); l.delete(nr); } else l.set(nr, setTimeout(() => { l.delete(nr); postMessage(nr); }, ms)); };
