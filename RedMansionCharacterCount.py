# @author: YuZhangWang
# @date: 2022-02-13 17:31:55
# @link: https://yuzhang.wang/

# P180 6.6
import re
from collections import Counter
from pathlib import Path

import jieba

StopWords = {
    "什么",
    "一个",
    "我们",
    "那里",
    "如今",
    "你们",
    "起来",
    "这里",
    "说道",
    "众人",
    "他们",
    "出来",
    "姑娘",
    "知道",
    "自己",
    "一面",
    "只见",
    "两个",
    "怎么",
    "没有",
    "不是",
    "不知",
    "这个",
    "听见",
    "这样",
    "进来",
    "告诉",
    "东西",
    "就是",
    "咱们",
    "回来",
    "夫人",
    "大家",
    "只是",
    "所以",
    "出去",
    "不敢",
    "这些",
    "只得",
    "丫头",
    "不过",
    "的话",
    "一时",
    "不好",
    "鸳鸯",
    "过来",
    "不能",
    "心里",
    "如此",
    "今日",
    "银子",
    "二人",
    "几个",
    "答应",
    "还有",
    "罢了",
    "一回",
    "说话",
    "只管",
    "这么",
    "那边",
    "这话",
    "外头",
    "打发",
    "自然",
    "那些",
    "今儿",
    "听说",
    "小丫头",
    "屋里",
    "奶奶",
}

AliasGroups = {
    "王熙凤": {"王熙凤", "凤姐", "二奶奶", "凤姐儿"},
    "贾母": {"贾母", "老太太", "史太君", "老祖宗"},
    "薛宝钗": {"薛宝钗", "宝钗", "宝姐姐", "宝姑娘"},
    "王夫人": {"王夫人", "太太"},
    "花袭人": {"花袭人", "花珍珠", "袭人"},
    "史湘云": {"史湘云", "湘云", "云儿"},
    "林黛玉": {"林黛玉", "黛玉", "林妹妹", "潇湘妃子"},
    "贾宝玉": {"贾宝玉", "宝玉", "宝二爷"},
}

AliasLookup = {Alias: CanonicalName for CanonicalName, Aliases in AliasGroups.items() for Alias in Aliases}


def CountCharacterNames(Text: str) -> Counter[str]:
    """Count canonical character names after merging common aliases."""
    WordCounts: Counter[str] = Counter()
    for Word in jieba.cut(Text):
        CleanWord = Word.strip()
        if len(CleanWord) <= 1 or CleanWord in StopWords:
            continue
        if not re.search(r"[\u4e00-\u9fff]", CleanWord):
            continue
        CanonicalName = AliasLookup.get(CleanWord, CleanWord)
        WordCounts[CanonicalName] += 1
    return WordCounts


def Main() -> None:
    BookPath = Path(__file__).with_name("红楼梦.txt")
    if not BookPath.is_file():
        raise FileNotFoundError(f"找不到《红楼梦》文本：{BookPath}")

    BookText = BookPath.read_text(encoding="gb18030", errors="replace")
    CharacterCounts = CountCharacterNames(BookText)
    print(f"{'人物':<10}{'出现次数':>8}")
    for CharacterName, CountValue in CharacterCounts.most_common(20):
        print(f"{CharacterName:<10}{CountValue:>8}")


if __name__ == "__main__":
    Main()
