/** Material als Link: gepackt im Teil nach #, wird also nie an einen Server geschickt. */
const strom = async (b: BlobPart, s: CompressionStream | DecompressionStream) => new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(s as unknown as ReadableWritablePair<Uint8Array, Uint8Array>)).arrayBuffer());
export async function packe(t: string) { const b = await strom(t, new CompressionStream('deflate-raw')); let s = ''; for (const x of b) s += String.fromCharCode(x); return btoa(s).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, ''); }
export async function entpacke(s: string) { return new TextDecoder().decode(await strom(Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/')), c => c.charCodeAt(0)), new DecompressionStream('deflate-raw'))); }
