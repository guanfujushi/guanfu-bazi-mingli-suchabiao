#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""干支换算 · 纯标准库、不联网、只做历法换算

用法：
    python3 ganzhi.py YYYY MM DD     # 查某日的干支纪日
    python3 ganzhi.py --year YYYY    # 查某年的干支纪年
    python3 ganzhi.py --selftest     # 自检

说明：只做历法换算，不含任何推演、判断或建议。
锚点：儒略日 2433191 对应甲子日（公开历法换算校验）。
"""
import sys

GAN = "甲乙丙丁戊己庚辛壬癸"
ZHI = "子丑寅卯辰巳午未申酉戌亥"


def jdn(y: int, m: int, d: int) -> int:
    """公历日期转儒略日数（整数）。"""
    a = (14 - m) // 12
    y2 = y + 4800 - a
    m2 = m + 12 * a - 3
    return d + (153 * m2 + 2) // 5 + 365 * y2 + y2 // 4 - y2 // 100 + y2 // 400 - 32045


def ganzhi_of_day(y: int, m: int, d: int):
    """返回（干支, 六十甲子序号 1-60）。"""
    idx = (jdn(y, m, d) + 49) % 60
    return GAN[idx % 10] + ZHI[idx % 12], idx + 1


def ganzhi_of_year(y: int) -> str:
    """干支纪年：以公元 4 年为甲子年。"""
    idx = (y - 4) % 60
    return GAN[idx % 10] + ZHI[idx % 12]


def selftest() -> int:
    ok = True
    checks = []

    # 1. 儒略日锚点：2000-01-01 的 JDN 是公开常量 2451545
    checks.append(("儒略日锚点", jdn(2000, 1, 1) == 2451545))

    # 2. 干支锚点：JDN 2433191 对应甲子日
    idx = (2433191 + 49) % 60
    checks.append(("甲子锚点", GAN[idx % 10] + ZHI[idx % 12] == "甲子"))

    # 3. 六十日循环：连续 60 天回到同一干支
    first = ganzhi_of_day(2000, 1, 1)[0]
    later = ganzhi_of_day(2000, 3, 1)[0]  # 2000 是闰年，1/1 到 3/1 正好 60 天
    checks.append(("六十日循环", first == later))

    # 4. 阴阳配对：六十组里每一组的天干地支同阴阳
    pairs = {GAN[i % 10] + ZHI[i % 12] for i in range(60)}
    parity_ok = True
    for p in pairs:
        gi, zi = GAN.index(p[0]), ZHI.index(p[1])
        if gi % 2 != zi % 2:
            parity_ok = False
    checks.append(("阴阳配对", parity_ok and len(pairs) == 60))

    # 5. 纪年：2024 年为甲辰年
    checks.append(("纪年锚点", ganzhi_of_year(2024) == "甲辰"))

    for name, passed in checks:
        print(f"  {'✅' if passed else '🔴'} {name}")
        if not passed:
            ok = False

    print("  ✅ 自检通过" if ok else "  🔴 自检未通过")
    return 0 if ok else 1


def main(argv) -> int:
    if "--selftest" in argv:
        return selftest()
    if "--year" in argv:
        i = argv.index("--year")
        if i + 1 >= len(argv):
            print("用法：python3 ganzhi.py --year YYYY")
            return 2
        print(ganzhi_of_year(int(argv[i + 1])))
        return 0
    if len(argv) == 3:
        y, m, d = (int(x) for x in argv)
        gz, n = ganzhi_of_day(y, m, d)
        print(f"{gz}（六十甲子第 {n} 组）")
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
