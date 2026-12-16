# アップロード計画（2026-12-07 17:00 JST クォータリセット後）

## 背景
- 本日 09:00 頃、shorts-07 のアップロードで HTTP 429「Video Uploads per day」クォータ超過
- 既に本日アップロード済み: shorts-03 v3 (1kKjWLKFCPs), shorts-06 (nPtlM1vqV-o) = 2本
- クォータは太平洋時間午夜 = 日本時間 17:00 JST にリセット → 以降 2本アップロード可能

## アップロード対象（優先順位）
1. **shorts-07「ゲーム・遊び」** (ゲーム・遊び_完成版_v1.mp4 / upload_meta.json 準備済み)
   - アップロード後: 公開予約を 12/15 21:00 JST に設定
2. **shorts-04「公園の午後」** (公園の午後_完成版_v5.mp4)
   - 旧動画 wuxFSbQ_nEU (12/9 21:00 予約) の予約をキャンセル（publishAt: None）
   - 新動画に 12/9 21:00 JST 予約を設定
   - upload_meta.json の video_id を新 ID に更新

## 次回（12/8）以降
- shorts-05「夏休みの宿題」v4 をアップロード（12/11 21:00 予約。旧 7wvpyiqLR4A の予約をキャンセル）
- shorts-08 完成後にアップロード（12/13 の shorts-06 の後、12/15 21:00 予約）

## 公開スケジュール（現状）
| 動画 | video_id | 公開予約 |
|---|---|---|
| shorts-03 放課後 v3 | 1kKjWLKFCPs | 12/7 21:00 JST（本日） |
| shorts-04 公園 v4→v5 | wuxFSbQ_nEU → 新ID | 12/9 21:00 JST |
| shorts-05 宿題 v3→v4 | 7wvpyiqLR4A → 新ID | 12/11 21:00 JST |
| shorts-06 電話 | nPtlM1vqV-o | 12/13 21:00 JST |
| shorts-07 ゲーム | 新ID | 12/15 21:00 JST |
