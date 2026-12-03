// 索引頁用：網站作品的類別、類型、縣市（皆取自作品頁已公開的內容）。新增作品時在這裡補一筆；沒登記的作品三欄留空。
// 類別與類型的用詞要與 scripts/export_index.py 一致，英文對照在下方。

export const workMeta: Record<string, [category: string, type: string, county: string]> = {
  'a-nook': ['建築', '辦公', '臺中市'],
  'bamboo-bending': ['景觀', '竹構築', '嘉義市'],
  'bamboo-bridge-pavilion': ['景觀', '竹構築', '雲林縣'],
  'bamboo-light-pavilion': ['景觀', '竹構築', '雲林縣'],
  'bamboo-mooring': ['景觀', '竹構築', '臺中市'],
  'basianshan-natural-construction': ['景觀', '竹構築', '臺中市'],
  'crematorium-in-changhua': ['建築', '宗教與殯葬', '彰化縣'],
  'dacun-community-center': ['建築', '公共建築', '彰化縣'],
  'dormitory-in-tanzi': ['建築', '宿舍', '臺中市'],
  'filling-the-void-2021': ['展覽', '展覽', '新北市'],
  'island-bamboo-traces-2025': ['展覽', '展覽', ''],
  'jiji-railway-foothills-market': ['建築', '商業空間', '南投縣'],
  'liu-house-in-taichung': ['建築', '住宅', '臺中市'],
  'morning-mist-pavilion': ['景觀', '竹構築', '南投縣'],
  'office-in-yuanlin': ['建築', '公共建築', '彰化縣'],
  'radiant-court': ['建築', '住宅', '臺中市'],
  'she-house-in-xiaogang': ['建築', '住宅', '高雄市'],
  'shibi-bamboo-forest': ['景觀', '竹構築', '雲林縣'],
  'social-housing-in-wuqi': ['建築', '社會住宅', '臺中市'],
  'stillness-seats': ['景觀', '竹構築', '雲林縣'],
  'ta-ming-art-center': ['建築', '文化設施', '臺中市'],
  'ta-ming-shs': ['建築', '教育', '臺中市'],
  'taipower-yuchi-service-office': ['建築', '公共建築', '南投縣'],
  'tectonics-of-the-island-2023': ['展覽', '展覽', '雲林縣'],
  'tectonics-of-the-island-2025': ['展覽', '展覽', '臺東縣'],
  'the-miner-2020': ['展覽', '展覽', '新北市'],
  'toilet-of-bamboo-bathing': ['景觀', '竹構築', '臺中市'],
  'toilet-of-bamboo-greeting': ['景觀', '竹構築', '臺中市'],
  'toilet-of-bamboo-rising': ['景觀', '竹構築', '臺中市'],
  'toushe-landscape-project': ['景觀', '景觀', '南投縣'],
  'unflavored': ['建築', '商業空間', '臺中市'],
  'ye-house-in-fengyuan': ['建築', '住宅', '臺中市'],
  'zhan-house-in-shigang': ['建築', '住宅', '臺中市'],
  'zhou-house-in-shengang': ['建築', '住宅', '彰化縣'],
};

export const categories = ['建築', '室內', '景觀', '規劃', '展覽', '行政'] as const;

export const en: Record<string, string> = {
  建築: 'Architecture', 室內: 'Interior', 景觀: 'Landscape', 規劃: 'Planning', 展覽: 'Exhibition', 行政: 'Permit service',
  住宅: 'House', 集合住宅: 'Housing', 社會住宅: 'Social housing', 宿舍: 'Dormitory', 教育: 'Education',
  醫療福祉: 'Health & care', 宗教與殯葬: 'Religious & funerary', 文化設施: 'Cultural', 運動設施: 'Sports',
  公共建築: 'Public building', 竹構築: 'Bamboo structure', 公共藝術: 'Public art', 廠辦: 'Industrial',
  商業空間: 'Commercial', 辦公: 'Office',
  臺中市: 'Taichung', 彰化縣: 'Changhua', 南投縣: 'Nantou', 雲林縣: 'Yunlin', 嘉義縣: 'Chiayi County', 嘉義市: 'Chiayi',
  臺南市: 'Tainan', 高雄市: 'Kaohsiung', 屏東縣: 'Pingtung', 臺東縣: 'Taitung', 花蓮縣: 'Hualien', 宜蘭縣: 'Yilan',
  新北市: 'New Taipei', 桃園市: 'Taoyuan', 新竹縣: 'Hsinchu', 苗栗縣: 'Miaoli', 金門縣: 'Kinmen', 海外: 'Overseas',
};
