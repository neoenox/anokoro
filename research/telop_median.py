import statistics
large = [
 ('平成リベンジャーズ', 1782136),
 ('わせだや', 7164441),
 ('90年代ちゃんねる。', 2105746),
 ('昭和フィルム', 23000),
 ('ヤチノちゃんねる', 90000),
]
minimal = [
 ('Unknown World', 1352228),
 ('AI KINEMA', 8985),
 ('存在しない街の記憶', 1016810),
 ('LEFT BEHIND', 78101),
 ('ここじゃない', 38016),
 ('青潮ノスタルジア館', 99000),
 ('夢幻百貨店', 500000),
 ('Epoch Timelapse', 54658),
 ('Timelapse Studio', 787242),
 ('Restored Timeline', 1081784),
 ('Shadow POV', 33),
 ('ゆるカモちゃんねる', 121840),
 ('Tokyo Time-Travel AI', 24079),
 ('あの日の風景', 8302),
 ('異世界さんぽ', 316212),
]
for name, rows in [('large_telop', large), ('minimal_none', minimal)]:
    views = [v for _, v in rows]
    print(name, 'n=', len(views), 'medianViews=', int(statistics.median(views)), 'min=', min(views), 'max=', max(views))
