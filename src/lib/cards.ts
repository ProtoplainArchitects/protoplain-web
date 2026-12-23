// 初樸卡片：src/content/cards/<西元年>/，照片放在同資料夾的 photos/，01.jpg 起依檔名排序。
import { getImage } from 'astro:assets';
import { getCollection, type CollectionEntry } from 'astro:content';
import type { ImageMetadata } from 'astro';
import { showDrafts } from './works';

const files = import.meta.glob<{ default: ImageMetadata }>('../content/cards/*/photos/*.jpg', { eager: true });
const NAME = /\/cards\/(\d{4})\/photos\/(\d{2})\.jpg$/;

const byYear: Record<string, { key: string; src: ImageMetadata }[]> = {};
for (const path of Object.keys(files).sort()) {
  const m = path.match(NAME);
  if (!m) throw new Error(`卡片照片路徑不符合規則（cards/<西元年>/photos/NN.jpg）：${path}`);
  (byYear[m[1]] ??= []).push({ key: m[2], src: files[path].default });
}

export type Card = CollectionEntry<'cards'>;

/** 依年份新到舊；正式建置排除 draft。沒有照片的年份必須是 draft */
export async function getCards(): Promise<Card[]> {
  const all = await getCollection('cards', ({ data }) => showDrafts || !data.draft);
  for (const c of all) {
    if (!/^\d{4}$/.test(c.id)) throw new Error(`卡片資料夾要用西元年命名：${c.id}`);
    if (!c.data.draft && !byYear[c.id]) throw new Error(`${c.id} 的卡片沒有照片，請補照片或設 draft: true`);
  }
  return all.sort((a, b) => Number(b.id) - Number(a.id));
}

/** 該年照片，整理成 PhotoStrip 要的格式；說明只用在替代文字與放大檢視 */
export async function cardPhotos(c: Card) {
  return Promise.all(
    (byYear[c.id] ?? []).map(async (p) => ({
      src: p.src,
      full: (await getImage({ src: p.src, width: Math.min(1800, p.src.width), format: 'webp' })).src,
      caption: '',
      label: c.data.captions[p.key] ?? '',
    })),
  );
}
