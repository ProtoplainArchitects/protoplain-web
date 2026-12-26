# 官網維護上手說明

給第一次用 Claude Code 維護官網的同仁。不需要會寫程式，照順序做一次，之後每次修改只剩第三節。

**先記住一件事：這個 repo（原始碼倉庫，repository）是公開的。** 檔案一推上 GitHub，任何人都看得到，不必等到網站上線，刪掉之後也還留在歷史紀錄裡。拿不準能不能公開的東西，先問再放。

## 一、準備帳號

| 帳號 | 怎麼準備 |
|---|---|
| GitHub | 用自己的帳號，沒有就到 github.com 免費註冊。**不共用事務所帳號**：GitHub 規定一組登入只能一個人用，共用也分不出是誰改的 |
| Claude | 用事務所開給你的席次登入，不借用別人的帳號 |

GitHub 帳號開好後，做三件事：

1. 到 **Settings › Password and authentication** 開啟雙重驗證（2FA）。
2. 到 **Settings › Emails** 勾選 **Keep my email addresses private**，信箱才不會跟著修改紀錄公開。帳號名稱也會公開，不想露出本名就取代號。
3. 把帳號名稱告訴主持建築師，收到邀請信後 7 天內按接受，逾期要重寄。

## 二、安裝電腦環境（只做一次）

| 軟體 | 用途 | 下載 |
|---|---|---|
| Claude 桌面版 | 操作 Claude Code，在 **Code** 分頁 | claude.com/download |
| Git | 記錄每次修改 | git-scm.com |
| Node.js | 在自己電腦上預覽網站，版本 22.23.4 以上 | nodejs.org |
| GitHub CLI（`gh`） | 登入 GitHub、送出修改 | cli.github.com |

裝好後打開終端機（Terminal；Windows 用 PowerShell），一行一行執行。第一行會開瀏覽器請你登入，選項照預設即可。

```bash
gh auth login
```

```bash
gh repo clone ProtoplainArchitects/protoplain-web
```

資料夾請放在自己電腦裡，不要放進 NAS 或雲端硬碟的同步資料夾，同步會和 Git 打架。

接著打開 Claude 桌面版的 Code 分頁，選本機（Local），用 **Open folder…** 開啟剛下載的 `protoplain-web`。權限模式先用 **Manual**，Claude 每次動手前會問你，熟了再換。第一句話可以這樣說：

> 幫我檢查環境有沒有裝好，確認 Git 的信箱是 GitHub 的 noreply 信箱，然後安裝套件並打開本機預覽。

看到 http://localhost:4321 出現官網，就完成了。

## 三、每次修改的流程

| 步驟 | 對 Claude 說 | 你要看什麼 |
|---|---|---|
| 1. 開始 | 「回到 main 更新到最新，替〔作品名〕開一個新分支」 | 分支名稱對不對 |
| 2. 修改 | 「把〔作品名〕內文第二段改成……」 | 改動有沒有超出你要的範圍 |
| 3. 預覽 | 「打開本機預覽給我看」 | 文字、照片順序、手機寬度 |
| 4. 檢查 | 「照 CLAUDE.md 檢查內容規範，再跑一次 build」 | 必須零錯誤 |
| 5. 送審 | 「開 PR，列出改了什麼和待確認事項」 | 送出前把說明讀一遍，PR 也是公開的 |
| 6. 等審核 | 把 PR 連結傳給主持建築師 | 有意見就請 Claude 在同一個分支修改 |

PR（Pull Request）就是送審單。送出後幾分鐘，頁面上會出現 Cloudflare 的預覽網址。主持建築師合併後，正式網站自動更新。

新作品先設為草稿（`draft: true`）。草稿只在自己電腦的預覽看得到，PR 的預覽網址目前不會顯示，送審時請在 PR 裡註明。

## 四、送出前自己看一遍

Claude 會讀規範，但照片裡拍到什麼、業主同不同意公開，它判斷不了。

- [ ] 沒有業主姓名、地號、金額、合約內容，私人業主寫「私人」
- [ ] 沒有同仁姓名，除非本人已同意
- [ ] 照片有使用權，攝影署名正確，沒有拍到門牌、車牌、可辨識的路人
- [ ] 照片是壓縮過的網頁版，原圖與影片留在 NAS 或初樸雲端AI中心
- [ ] 年份、地點、面積這類事實，和原始資料對過
- [ ] 文字讀起來像人寫的，沒有「療癒」這類用語

完整規範在 [CLAUDE.md](../CLAUDE.md)，各作品的待處理事項在 [content-review.md](./content-review.md)。

## 五、先停下來問的情況

| 情況 | 怎麼做 |
|---|---|
| 想把草稿改成公開、新增或更改網址（slug） | 先問主持建築師 |
| 要改配色、字體、版型或安裝新套件 | 先問，不要讓 Claude 順手改 |
| 網域、DNS、Cloudflare 設定 | 不要動，公司信箱也靠同一組 DNS |
| 顯示推送或合併 `main` 被擋下 | 正常，`main` 只能由主持建築師合併 |
| Claude 說要刪檔、強制推送（force push） | 先按拒絕，問清楚再說 |
| 不小心推上機敏資料 | **立刻通知主持建築師**，不要只刪檔再推一次，歷史紀錄裡還在 |

卡住的時候，把畫面上的錯誤訊息整段貼給 Claude，請它用白話說明原因，通常就能往下走。

---

查證日期 2026-12-17：[GitHub 服務條款](https://docs.github.com/en/site-policy/github-terms/github-terms-of-service)、[GitHub 組織邀請](https://docs.github.com/en/organizations/managing-membership-in-your-organization/inviting-users-to-join-your-organization)、[Claude 桌面版](https://code.claude.com/docs/en/desktop-quickstart)。軟體畫面常改版，按鈕名稱以當下畫面為準。
