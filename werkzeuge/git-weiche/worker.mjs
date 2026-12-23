/** Git-Weiche als Cloudflare Worker. HERKUNFT steht in wrangler.toml. */
import { weiche } from './weiche.mjs';
export default { fetch: (q, env) => weiche(q, { herkunft: env.HERKUNFT.split(/[\s,]+/).filter(Boolean) }) };
