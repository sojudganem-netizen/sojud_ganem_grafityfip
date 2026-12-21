Gravity Flip - مقسوم على ملفات (OOP) وبنفس اسلوب مشروع cs younes

التشغيل:   pip install pygame   ثم   python main.py
التحكم:    كليك او Space = قلب الجاذبية   |   ESC = رجوع

main.py        استدعاء فقط (Game().run())
game.py        كلاس Game: الحلقة الرئيسية + الانتقال بين الشاشات + نجوم المستويات
settings.py    النافذة والارقام الثابتة والالوان
assets.py      تحميل كل الصور والخطوط والاصوات + صور العقبات
utils.py       دوال صغيرة (رسم نص، توهج، تصادم دائرة بمستطيل)
player.py      كلاس Player          coin.py   كلاس Coin
obstacles.py   كلاس لكل عقبة        levels.py  عقبات وعملات كل مستوى (level1 level2 level3)
level.py       كلاس Level           effects.py  الجزيئات والاثر وراء الكرة
ui.py          كلاس Button          hud.py      شريط المعلومات      panel.py  شاشة الاعدادات
scenes/        الشاشات: home, select, intro, play, win (كل واحدة كلاس فيه event و update و draw)
