"""TripAdvisor API 示例（TripAdvisor API in Python）。

  python main.py search "Marina Bay Sands Singapore" --out places.csv # 按地名搜地点 / search places
  python main.py place "<地点链接>" --out place.json                  # 地点详情 / place details
  python main.py reviews "<地点链接>" --out reviews.csv               # 游客评价 / reviews
  python main.py restaurants Singapore --out restaurants.csv          # 餐厅列表 / restaurants
  python main.py attractions Singapore --out attractions.csv          # 景点列表 / attractions
"""
import argparse

from everyinfra import fetch, report


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search", help="按地名搜酒店、餐厅、景点 / search places")
    s.add_argument("keyword")
    pl = sub.add_parser("place", help="地点详情 / place details")
    pl.add_argument("url")
    r = sub.add_parser("reviews", help="游客评价 / traveler reviews")
    r.add_argument("url")
    re = sub.add_parser("restaurants", help="城市里的餐厅 / restaurants in a city")
    re.add_argument("keyword")
    at = sub.add_parser("attractions", help="城市里的景点 / attractions in a city")
    at.add_argument("keyword")
    for x in (s, pl, r, re, at):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "search":
        rows, charged = fetch("search", {"keyword": a.keyword})
    elif a.cmd == "place":
        rows, charged = fetch("profile", {"url": a.url})
    elif a.cmd == "reviews":
        rows, charged = fetch("reviews", {"url": a.url})
    elif a.cmd == "restaurants":
        rows, charged = fetch("restaurants", {"keyword": a.keyword})
    else:
        rows, charged = fetch("attractions", {"keyword": a.keyword})
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
