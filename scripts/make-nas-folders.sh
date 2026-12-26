#!/bin/bash
# 在 NAS 上建立「官網素材」資料夾結構：每件作品一個資料夾，名稱為 年份-slug-中文簡稱。
# 作品清單直接讀 src/content/works/*/index.md，之後新增作品再跑一次就會補上新的資料夾。
#
# 用法（在 repo 根目錄執行）：
#   bash scripts/make-nas-folders.sh <目標資料夾>           只列出會建立什麼，不動任何東西
#   bash scripts/make-nas-folders.sh <目標資料夾> --apply   實際建立
#
# 例：bash scripts/make-nas-folders.sh "/Volumes/初樸建築師事務所/005 初樸對外形象/H 網站與社群/官網素材" --apply
# 路徑有空白，前後一定要加雙引號。
#
# 只會新增資料夾與一份 _說明.txt；已存在的資料夾與檔案一律不動、不刪、不改名。
set -eu
export LC_ALL=en_US.UTF-8

ROOT="${1:-}"
APPLY="${2:-}"
if [ -z "$ROOT" ]; then
  echo "請給目標資料夾，例如：bash scripts/make-nas-folders.sh /Volumes/<共用資料夾>/官網素材" >&2
  exit 1
fi
WORKS_SRC="$(cd "$(dirname "$0")/.." && pwd)/src/content/works"
if [ ! -d "$WORKS_SRC" ]; then
  echo "找不到 $WORKS_SRC，請在 protoplain-web 的 repo 裡執行。" >&2
  exit 1
fi
# 去掉結尾的斜線；上層資料夾必須已經存在（預覽時也檢查，路徑打錯當場就知道）
ROOT="${ROOT%/}"
PARENT="$(dirname "$ROOT")"
if [ -z "$ROOT" ] || [ "$PARENT" = "/Volumes" ] || [ "$PARENT" = "/" ] || [ ! -d "$PARENT" ]; then
  echo "目標路徑不對：$1" >&2
  echo "要寫成「NAS 共用資料夾底下的某個位置/官網素材」，而且上層資料夾必須已經存在。" >&2
  echo "目前掛載的磁碟：" >&2
  ls /Volumes >&2
  exit 1
fi
case "$ROOT" in
  *.app|*.app/*|/Applications/*|/System/*) echo "目標路徑看起來是應用程式，不是 NAS 資料夾：$ROOT" >&2; exit 1 ;;
esac

made=0
kept=0
mk() {
  if [ -d "$1" ]; then
    kept=$((kept + 1))
  else
    made=$((made + 1))
    if [ "$APPLY" = "--apply" ]; then mkdir -p "$1"; fi
    echo "  + ${1#"$ROOT"/}"
  fi
}

echo "目標：$ROOT"
[ "$APPLY" = "--apply" ] || echo "（預覽模式，不會建立任何東西；確認後在指令最後加上 --apply）"

mk "$ROOT/_收件匣"
for d in 首頁 成員 獲獎 識別; do mk "$ROOT/02-全站/$d"; done

for dir in "$WORKS_SRC"/*/; do
  slug="$(basename "$dir")"
  md="$dir/index.md"
  [ -f "$md" ] || continue
  year="$(grep -m1 '^year:' "$md" | sed 's/^year:[[:space:]]*//')"
  title="$(grep -m1 '^title:' "$md" | sed 's/^title:[[:space:]]*//; s/^"//; s/"$//')"
  # 中文簡稱：取「｜」之前的部分，拿掉空白與全形符號（檔名規則：半形連字號、不用空白與全形符號）
  short="$(printf '%s' "$title" | sed 's/｜.*//; s/[[:space:]]//g; s/[「」『』（）、，。：；／]//g')"
  work="$ROOT/01-作品/$year-$slug-$short"
  # 同一個 slug 已經有資料夾（例如作品改過名）就沿用，不另建一個
  existing="$(ls -d "$ROOT/01-作品/"*"-$slug-"* 2>/dev/null | head -1 || true)"
  [ -n "$existing" ] && work="$existing"
  mk "$work/01-原檔"
  mk "$work/02-選用"
done

README="$ROOT/_說明.txt"
if [ ! -f "$README" ]; then
  echo "  + _說明.txt"
  if [ "$APPLY" = "--apply" ]; then
    cat > "$README" <<'EOF'
官網素材｜資料夾規則

這裡只放檔案。作品的文字、年份、業主、整理進度都在 Notion，不要在這裡另外做清單。

01-作品/<年份>-<slug>-<中文簡稱>/
  01-原檔/   攝影師或同仁交付的檔案。不改名、不修圖、不刪除。
             依來源再分一層，例如 2023-揅空間/、2024-本所/。
             原檔已經在專案資料夾（003 已結束專案等）的，不必再複製一份到這裡，
             只把選中的那幾張複製到 02-選用/ 即可。
  02-選用/   選進網站的原尺寸檔，照下面的規則命名。
  03-影片/   影片母檔與封面圖（有才建）。
  04-模型與說明書/   模型匯出檔、說明書 PDF（有才建）。

02-選用/ 的檔名＝分組-順序-說明

  done-01-全景.jpg          完工第一張，同時是作品頁封面
  done-02-停車場轉角.jpg    完工第二張起，依想要的順序編號
  process-01-挑選竹材.jpg   施工過程，依施工先後編號
  render-01-市集.jpg        情境模擬圖
  list.jpg                  作品列表縮圖（不放就用完工第一張）

  說明文字會直接顯示在網站上：不寫人名、地號、金額。
  要換封面，把想要的那張改成 done-01。

02-全站/    首頁、成員、獲獎、識別（Logo）等不屬於單一作品的素材。
_收件匣/    不確定放哪裡的先放這裡，每月整理一次。

注意
- 原圖、未選用的照片不進網站的 repo；網站只放壓縮後的網頁版。
- 畫面裡有人臉、車牌、門牌的照片，選用前先確認可以公開。
- 攝影師拍的照片，先在 Notion 確認「攝影授權」再選用。
- 檔名與資料夾名稱用半形連字號，不用空白與全形符號。
EOF
  fi
fi

echo "新增 $made 個資料夾，已存在而略過 $kept 個。"
