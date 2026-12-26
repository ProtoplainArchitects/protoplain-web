# protoplain-web｜初樸建築師事務所官網

初樸建築師事務所（ProtoPlain Architects）的官方網站，用 Astro 建成靜態網站，部署在 Cloudflare Pages。
這個 repo 是公開的：任何放進來的東西都等於公開發布。

## 指令

| 指令 | 用途 |
|---|---|
| `npm install` | 安裝（Node 22.23.4 以上，見 `.nvmrc`） |
| `npm run dev` | 本機預覽 http://localhost:4321 ，**看得到 draft 作品** |
| `npm run build` | 正式建置到 `dist/`，**不含 draft**（Cloudflare 預覽網址加上存取限制後才會顯示 draft，見「可攜性」一節的環境變數）；推 PR 前必跑，必須零錯誤 |
| `npm run check` | 型別與 content schema 檢查 |

## 結構

```
src/content/works/<slug>/   一件作品一個資料夾
  index.md                  中文內文＋共用欄位（schema 見 src/content.config.ts）
  en.md                     英文內文（選填；沒有就不產生英文頁）
  cover.jpg                 封面（已去除 EXIF）；作品列表縮圖用它，沒有完工照的作品頁也用它
  photos/                   作品照片，檔名決定分組與順序：done-NN（完工）、process-NN（施工過程）、
                            render-NN（情境模擬）、drawing-NN（圖面與模型照）；說明寫在 index.md 的 captions
  gallery/                  有模型的作品（列在 builds.ts）的照片，說明與分組寫在 builds.ts
  manual/                   組裝說明書逐頁圖（同上）
src/content/cards/<西元年>/  初樸卡片，一年一個資料夾：index.md（干支、卡面文字）＋photos/（01.jpg 起，檔名就是順序）
src/pages/                  中文在根目錄，英文在 /en/
src/components/             HomeStage（首頁兩軸滿版照）、AwardsFeature（首頁獲獎）
                            ProjectIndex（索引頁：歷年專案文字總表）
                            WorkGrid（列表）、WorkParticles（作品分布：時間／地點微塵）、DotField（歷年專案微塵）、WorkDetail（作品頁）
                            CardFeature（初樸卡片入口，放最新一張；用在成員頁下方）
                            PhotoStrip（照片橫卷）、Lightbox（放大檢視）
                            ConstructionVideo、TectonicViewer、ManualReader（影片、模型、說明書）
src/data/project-index.json 索引頁的歷年專案（scripts/export_index.py 由 pp-archive 匯出，只含年份、類別、類型、縣市）；
                            判讀關鍵字 index-keywords.json 放本所內部，不進 repo
src/data/index-meta.ts    網站作品在索引頁的類別、類型、縣市，新增作品時補一筆
src/data/builds.ts          哪些作品有影片、模型、說明書，以及這些作品每張照片的說明與分組
src/lib/photos.ts           讀取各作品 photos/ 資料夾
src/styles/pp-tokens.css    本所視覺 token，取自 pp-brand skill，不要在這裡改色
src/styles/site.css         站點版面，只能用 --pp-* 變數
scripts/                    一次性匯入工具（Format 舊站歸檔）
docs/                       slug 對照表、內容待處理清單
```

## 作品頁的版型規則

`WorkDetail` 決定整頁順序，各段標題也由它出，其他元件不自帶標題。

- 順序：封面 → 短文 → 完工 → 過程 → 構築 → 圖面 → 情境 → 資料 → 頁尾導覽。沒有內容的段落不出現；只有一段時不顯示段落索引。
- **頁面上不放編號與張數**。段落索引用一條細橫線的長短（三級）暗示內容多寡，橫卷與放大檢視用進度線。數位構築與說明書裡的步驟編號、頁碼是操作用的，保留。
- 一般作品的照片放 `photos/`，檔名就是分組與順序，不必登記。有模型的作品照片由 `builds.ts` 管理：`group`「施工過程」進過程段、「圖面」進圖面段，`kind: 'render'` 進情境段，其餘進完工段。
- 照片尺寸：封面（完工第一張）長邊 2500px，其餘 1800px，JPEG 品質 0.8，去除 EXIF 與 GPS。
- **完工組的第一張就是作品頁封面**，點封面進放大檢視，橫卷從第二張開始。要換封面就調整完工照的順序。沒有完工照、只有情境模擬圖的作品，第一張模擬圖當封面並自動標「情境模擬」；兩者都沒有才用 `cover.jpg`。
- 封面是情境模擬圖時，在 `index.md` 加 `coverKind: render`，封面會標「情境模擬」；換成實景照片後把這一行拿掉。
- 內文（`index.md`）最後一張清單視為作品資料，會移到頁尾「資料」段。攝影署名寫在這張清單裡，不另外寫在別處。
- `photos/` 的照片中英文頁都會出現，說明文字只在中文頁顯示。影片、模型、說明書目前只掛在中文頁。

## 新增或修改作品的流程

1. 開分支：`git switch -c works/<slug>`。
2. 在 `src/content/works/<slug>/` 建 `index.md`，可複製一個現有作品的欄位格式。slug 用英文小寫加半形連字號。
3. 新作品先設 `draft: true`，`review` 寫上還沒完成的事項。
4. 圖片：只放網頁用的壓縮圖（長邊 2500px 以內、單檔 5 MB 以內、去除 EXIF 與 GPS）。原圖留在初樸雲端AI中心或 NAS，不進 repo。影片不進 repo。
5. `npm run build` 通過後開 PR，在 PR 說明列出：新增的 slug、是否含英文頁、待確認事項。
6. 由主持建築師看過 Cloudflare 預覽網址後合併。任何人都不直接推 `main`。

## 新增一年的初樸卡片

1. 複製前一年的 `src/content/cards/<西元年>/`，改成新年份。
2. `photos/` 換成當年照片：`01.jpg` 是封面，長邊 1800px、去除 EXIF 與 GPS。照片裡不要有建築師簽名、地址；有可辨識人物的先取得同意。
3. `index.md` 改干支、卡面文字（照實體卡片抄錄）與照片說明；材料查證過才填 `material`。
4. 開 PR。頁面排序、成員頁的入口照片、`/cards/<西元年>/` 短網址都會自動更新。實體卡片的 QR code 印 `https://protoplain.com/cards/<西元年>/`。

## 內容規範（硬性，違反就退回）

**資料保護**
- 不放業主個人姓名、地號、金額、合約內容、個資。私人業主一律寫「私人」。
- 標題含業主姓氏的作品維持 `draft: true`，直到改用地名或作品名。
- 不放業主或同仁的個人社群帳號連結。
- 同仁姓名（參與人員）在取得本人同意前不放。
- 建築師、策展人等主持人個人姓名不列在作品頁。

**用語**
- 不使用「療癒」「療育」「healing」「therapy」這類字眼。身心效果用具體構築與預期行為描述（光、風、材料溫度、簷下深度、人會停下來做什麼）。
- 台灣繁體中文用語。禁用中國大陸用語，例如視頻、質量、優化、打造、賦能、落地、界面、信息。
- 標點：中文全形，英數半形；破折號「──」，刪節號「……」，引號「」『』。
- 中文作品名、地名的英文：台灣通用拼音或官方英文名，例如石岡 Shigang、魚池 Yuchi。

**視覺（pp-brand：清水模極簡 Concrete Minimal）**
- 淺色主題。只用一個強調色 `--pp-accent`（氧化鐵紅），一個畫面最多出現一處。
- 無陰影、無漸層、無光暈；分隔用 0.5px 細線。
- 字重只用 400、500。無襯線字體：Noto Sans TC／Inter，數字用 JetBrains Mono 系。
- 圓角：卡片 12px、圖片與控件 8px。
- 色碼一律用 `var(--pp-*)`，不在元件裡寫死 hex。

## 發布與網域

- `main` 合併後自動部署到 Cloudflare Pages。正式網域接上之前，網站帶 `noindex`。環境變數 `PUBLIC_INDEXABLE=true` 才會開放搜尋引擎索引，只在正式網域切換時設定。
- slug 一經公開就不改。新的 slug 要先列進 `docs/slug-map.md`，經主持建築師核可才能發布。
- protoplain.com 的 DNS 同時承載 Google Workspace 郵件（MX 5 筆與 Google 服務 CNAME；2026-10-30 查證時沒有 SPF、DKIM、DMARC）。動 DNS 前先完整匯出現有紀錄，任何一筆郵件紀錄都不能刪。切換步驟見 `docs/domain-cutover.md`。
- 金鑰（Notion、R2、Cloudflare）放在 Cloudflare 環境變數，不寫進 repo，也不放 `.env` 進版控。

## 可攜性（保持隨時能換託管平台）

託管目前是 Cloudflare Pages，但網站必須維持「`dist/` 丟到任何靜態主機都能跑」。

- 純靜態輸出。不安裝任何託管平台的 adapter（`@astrojs/cloudflare` 等），不寫 Pages Functions、Workers 或其他伺服器端程式。真的需要表單或後端功能，先在 PR 提出替代方案討論。
- 轉址寫在 `public/_redirects`，自訂標頭寫在 `public/_headers`。這兩種格式 Cloudflare 與 Netlify 通用。
- 影片與大型檔案不進 repo，網址一律用本所網域（例如 `media.protoplain.com`）或 YouTube／Vimeo 嵌入，不直接寫儲存服務的原始網址。
- 建置設定只依賴三項：建置指令 `npm run build`、輸出資料夾 `dist`、Node 版本（`.nvmrc`）。新增環境變數要同步寫進本節。環境變數只有兩個：
  - `PUBLIC_INDEXABLE=true`：只設在 Production，開放搜尋引擎索引。
  - `PUBLIC_SHOW_DRAFTS=true`：只設在 Preview，讓 PR 預覽網址顯示 draft 作品供審稿。**必須先依 `docs/preview-access.md` 替預覽網址加上 Cloudflare Access 並驗證通過，才能設定**；預覽網址預設公開，draft 裡有標題含業主姓氏的作品。`PUBLIC_INDEXABLE=true` 的建置一律不顯示 draft；Production 自 2026-10-31 正式網域切換起已設定這個變數，誤設也不會發布。

## 給 Claude Code 的工作守則

- 改內容前先讀該作品的 `index.md` 和 `docs/content-review.md`，確認它有沒有待處理事項。
- 不要自行把 `draft: true` 改成 `false`，除非 PR 說明裡寫明 `review` 的每一項都處理完了。
- 不要改 `src/styles/pp-tokens.css`，視覺 token 以 pp-brand skill 為準。
- 新增套件要在 PR 說明寫理由；版本鎖定確切版號，不用 `^`。
- 套件升級由 Dependabot 每週一開 PR（設定在 `.github/dependabot.yml`），`.github/workflows/ci.yml` 跑 `check` 與 `build` 把關。CI 綠燈、預覽網址看過再合併；不開自動合併，因為 `main` 合併即上線。
- 不要提交 `dist/`、`node_modules/`、原始高解析圖或影片。
