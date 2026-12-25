import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

// 每件作品一個資料夾：src/content/works/<slug>/
//   index.md  中文內文 + 共用欄位（必填）
//   en.md     英文內文（選填，沒有就不產生英文頁）
//   cover.jpg 封面
const slugFromPath = ({ entry }: { entry: string }) => entry.split('/')[0];

const works = defineCollection({
  loader: glob({ pattern: '*/index.md', base: './src/content/works', generateId: slugFromPath }),
  schema: ({ image }) =>
    z.object({
      title: z.string(),
      titleEn: z.string().nullable(),
      subtitle: z.string().nullable(),
      year: z.number().int(),
      kind: z.enum(['work', 'exhibition']),
      axis: z.enum(['人文構築', '自然構築']).nullable(),
      location: z.string().nullable(),
      cover: image().optional(),
      // 封面的性質：photo 實景照片（預設）；render 情境模擬圖，作品頁封面會標「情境模擬」
      coverKind: z.enum(['photo', 'render']).default('photo'),
      // draft: true 的作品只在 npm run dev 與 Cloudflare 預覽網址看得到，不進正式建置
      draft: z.boolean().default(false),
      review: z.array(z.string()).default([]),
      // photos/ 裡照片的說明文字，鍵是檔名（不含 .jpg），例如 done-02；沒寫就不顯示
      captions: z.record(z.string(), z.string()).default({}),
      legacy: z.object({ zh: z.url().nullable(), en: z.url().nullable() }).optional(),
    }),
});

const worksEn = defineCollection({
  loader: glob({ pattern: '*/en.md', base: './src/content/works', generateId: slugFromPath }),
  schema: z.object({
    title: z.string(),
    subtitle: z.string().nullable(),
  }),
});

// 初樸卡片，一年一個資料夾：src/content/cards/<西元年>/
//   index.md  干支、卡面文字
//   photos/   01.jpg、02.jpg……檔名就是順序，第一張是封面
const cards = defineCollection({
  loader: glob({ pattern: '*/index.md', base: './src/content/cards', generateId: slugFromPath }),
  schema: z.object({
    ganzhi: z.string(),
    // 卡面上的文字，一行一項，照實體卡片抄錄；沒有就不寫
    text: z.array(z.string()).default([]),
    // 材料查證過才填
    material: z.string().optional(),
    // 照片說明（放大檢視與替代文字用），鍵是檔名，例如 "01"
    captions: z.record(z.string(), z.string()).default({}),
    draft: z.boolean().default(false),
    review: z.array(z.string()).default([]),
  }),
});

export const collections = { works, worksEn, cards };
