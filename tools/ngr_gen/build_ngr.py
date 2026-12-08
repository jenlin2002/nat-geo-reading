"""國家地理風閱讀：用資料檔產生新週次的簡化版／進階版頁面（版型照 week15-renewable-energy-easy.html）。

  python tools/ngr_gen/build_ngr.py w16 w17 …      （資料在 tools/ngr_gen/ngr_wNN.py）

資料檔 TOPIC：
  week、slug、tag（卡片眉標，例如「人工智慧」）、cat（時事／歷史／藝術／科技…）、card_title、card_desc
  easy／adv：title（<title> 與試算表單元名）、h1、subtitle、sentences（文章，一句一筆）、
             vocab [{w, zh, pos, def, ex}]、cloze（文字中用 [[答案]] 標空格，共 10 格）、
             listening／comp [{q, opts（正解放第一個）}]
輸出 weekNN-slug-easy.html（簡化版 A2–B1）、weekNN-slug.html（進階版 US 6–8）。
選項順序、字庫順序用固定種子打亂，重跑結果一樣。
"""
import os, re, sys, json, random, importlib, html
GEN = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(GEN))
sys.path.insert(0, GEN)
BASE = open(os.path.join(ROOT, 'week15-renewable-energy-easy.html'), encoding='utf-8').read()


def sub1(t, pat, new, flags=re.S):
    out, n = re.subn(pat, lambda m: new, t, count=1, flags=flags)
    assert n == 1, pat
    return out


def mc(items, rnd):
    out = []
    for it in items:
        opts = list(it['opts'])
        right = opts[0]
        rnd.shuffle(opts)
        out.append({'q': it['q'], 'opts': opts, 'correct': opts.index(right)})
    return out


def page(T, lv, other_file):
    d = T[lv]
    rnd = random.Random('%s-%s' % (T['slug'], lv))
    easy = lv == 'easy'
    level = '簡化版 A2–B1' if easy else '進階版 US 6–8'
    t = BASE
    t = sub1(t, r'<title>.*?</title>', '<title>%s</title>' % html.escape(d['title']))
    t = sub1(t, r'<p class="eyebrow">.*?</p>', '<p class="eyebrow">Nat-Geo Reading Series &middot; %s &middot; %s</p>' % (T['tag'], level))
    t = sub1(t, r'<h1>.*?</h1>', '<h1>%s</h1>' % html.escape(d['h1']))
    t = sub1(t, r'<p class="subtitle">.*?</p>', '<p class="subtitle">%s</p>' % html.escape(d['subtitle']))
    t = sub1(t, r'<a class="level-switch" href="[^"]*">[^<]*</a>',
             '<a class="level-switch" href="%s">切換至%s →</a>' % (other_file, '進階版 US 6–8' if easy else '簡化版 A2–B1'))
    t = sub1(t, r'\s*<div class="video-wrap">.*?</div>\s*<figure>.*?</figure>', '\n')
    # cloze
    answers = []

    def blank(m):
        answers.append(m.group(1))
        return '<input data-a="%d">' % (len(answers) - 1)
    ctext = re.sub(r'\[\[([^\]]+)\]\]', blank, d['cloze'])
    assert len(answers) == 10, (lv, len(answers))
    # Word bank 要打亂：沒有任何字留在原來的題號位置，也沒有相鄰兩題照順序連在一起
    idx = list(range(len(answers)))
    while True:
        rnd.shuffle(idx)
        if all(i != p for p, i in enumerate(idx)) and all(idx[k + 1] != idx[k] + 1 for k in range(len(idx) - 1)):
            break
    bank = [answers[i] for i in idx]
    t = sub1(t, r'<strong>Word bank:</strong>.*?\n', '<strong>Word bank:</strong> %s\n' % ' &middot; '.join(bank))
    t = sub1(t, r'<div id="cloze-text">.*?</div>', '<div id="cloze-text">%s</div>' % ctext)
    j = lambda x: json.dumps(x, ensure_ascii=False, indent=2)
    t = sub1(t, r'const sentences = \[.*?\];', 'const sentences = %s;' % json.dumps(d['sentences'], ensure_ascii=False))
    t = sub1(t, r'const vocab = \[.*?\n\];', 'const vocab = %s;' % j(d['vocab']))
    t = sub1(t, r'const clozeAnswers = \[.*?\];', 'const clozeAnswers = %s;' % json.dumps(answers, ensure_ascii=False))
    t = sub1(t, r'const listeningQs = \[.*?\n\];', 'const listeningQs = %s;' % j(mc(d['listening'], rnd)))
    t = sub1(t, r'const compQs = \[.*?\n\];', 'const compQs = %s;' % j(mc(d['comp'], rnd)))
    t = sub1(t, r'自製英文閱讀教材 &middot; Week 15', '自製英文閱讀教材 &middot; Week %d' % T['week'])
    assert 'Week 15' not in t and 'renewable' not in t.lower(), 'leftover from week 15'
    return t


def check(T):
    """簡單檢查：單字有出現在文章、每題 4 個選項、選項不重複。"""
    for lv in ('easy', 'adv'):
        d = T[lv]
        text = ' '.join(d['sentences']).lower()
        for v in d['vocab']:
            w0 = v['w'].lower().split()[0]; stem = w0[:min(5, max(3, len(w0) - 1))]
            assert stem in text, (T['slug'], lv, 'vocab not in article', v['w'])
        for it in d['listening'] + d['comp']:
            assert len(it['opts']) == 4 and len(set(it['opts'])) == 4, (T['slug'], lv, it['q'])
        assert len(d['vocab']) == 10 and len(d['listening']) == 4 and len(d['comp']) == 4, (T['slug'], lv)


def build(uid):
    T = importlib.import_module('ngr_' + uid).TOPIC
    check(T)
    easy_f = 'week%d-%s-easy.html' % (T['week'], T['slug'])
    adv_f = 'week%d-%s.html' % (T['week'], T['slug'])
    for f, lv, other in ((easy_f, 'easy', adv_f), (adv_f, 'adv', easy_f)):
        open(os.path.join(ROOT, f), 'w', encoding='utf-8', newline='\n').write(page(T, lv, other))
    print(uid, easy_f, adv_f)
    return T, easy_f, adv_f


if __name__ == '__main__':
    for a in sys.argv[1:]:
        build(a)
