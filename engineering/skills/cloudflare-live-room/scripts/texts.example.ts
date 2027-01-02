// In the project: src/texts.ts
import { KEEP, STONE } from './limits.ts';

export type Text = { q: string; a?: string };
/** Where the words lie. A read that fails throws: it is never "nothing there". */
export interface Texts {
  put(id: string, t: Text): Promise<void>;
  get(id: string): Promise<Text | null>;
  drop(id: string): Promise<void>;
}

export const inKV = (kv: KVNamespace): Texts => ({
  put: (id, t) => kv.put(id, JSON.stringify(t), { expirationTtl: Math.ceil((KEEP + STONE) / 1000) }),
  get: (id) => kv.get<Text>(id, 'json'),
  drop: (id) => kv.delete(id),
});
/** The test room's: nothing outside its own object. */
export const inObject = (sql: SqlStorage): Texts => {
  sql.exec('CREATE TABLE IF NOT EXISTS text (id TEXT PRIMARY KEY, v TEXT)');
  return {
    put: async (id, t) => void sql.exec('INSERT OR REPLACE INTO text VALUES (?, ?)', id, JSON.stringify(t)),
    get: async (id) => {
      const r = sql.exec('SELECT v FROM text WHERE id = ?', id).toArray()[0];
      return r ? JSON.parse(r.v as string) : null;
    },
    drop: async (id) => void sql.exec('DELETE FROM text WHERE id = ?', id),
  };
};
