# shorts-04 差し替え手順（12/9 21:00 公開予定）

## 現状
- 旧動画: wuxFSbQ_nEU（12/9 21:00 JST 公開予約済み、content は完成版 v4）
- 新完成版: 公園の午後_完成版_v5.mp4（再生成4カット反映、Google AIレビュー許容）

## 差し替え手順（クォータリセット 17:00 JST 以降）
1. v5 を private でアップロード → 新 video_id を取得
2. 旧 wuxFSbQ_nEU の予約をキャンセル:
   yt_api_anokoro.py の schedule ではなく、直接 API で publishAt=None に設定
3. 新 video_id に 2026-12-09T21:00:00+09:00 の予約を設定:
   python yt_api_anokoro.py schedule <新ID> 2026-12-09T21:00:00+09:00
4. upload_meta.json の video_id を新 ID に更新

## 注意
- 旧動画は削除しない（公開済みの可能性・履歴保持のため予約キャンセルのみ）
- タイトルは Ask Studio 提案のフック重視版に更新済み:
  「同じ公園なのに全く違う？1985・1995・2005年の放課後を比較｜あのころ。」
