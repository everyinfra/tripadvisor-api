# TripAdvisor API

[English](#english) · [中文](#中文)

## English

This repo reads public TripAdvisor data with Python or curl. You can search hotels, restaurants and attractions by place name, read a place's details and traveler reviews, and list restaurants and attractions in a city. You need one EveryInfra API key. You do not need a TripAdvisor account or cookie. The same API also works as an MCP tool in Claude and Cursor. Billing is per call: these 5 capabilities cost $1.39 per 1,000 calls (about $0.0014 per call). Failed calls and empty results are not charged. The EveryInfra TripAdvisor API has 5 capabilities, all listed on the platform page: <https://everyinfra.com/en/tripadvisor-api?utm_source=github&utm_medium=example_repo&utm_campaign=tripadvisor-api&utm_content=en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/tripadvisor-api.git
cd tripadvisor-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py search "Marina Bay Sands Singapore" --out places.csv
python main.py place "<place url>" --out place.json
python main.py reviews "<place url>" --out reviews.csv
python main.py restaurants Singapore --out restaurants.csv
python main.py attractions Singapore --out attractions.csv
```

- `search` returns hotels, restaurants and attractions together. Add the city after the place name for a better match. It does not search review text.
- For `place` and `reviews`, pass the `url` from a `search` result. It must point to one hotel, restaurant or attraction, not a city listing page.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=tripadvisor-api&utm_content=en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"tripadvisor","action":"search","params":{"keyword":"Marina Bay Sands Singapore"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `profile`, `reviews`, `restaurants`, and `attractions` are in [examples/curl.sh](examples/curl.sh).

### Claude and Cursor (MCP)

The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. EveryInfra runs the server, so you install no local program.

Claude Code:

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor and other clients that read `mcp.json` ([examples/mcp.json](examples/mcp.json)):

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Custom connectors in Claude on the web and desktop, and ChatGPT, accept only a URL. Enter <https://api.everyinfra.com/mcp/all>, sign in to EveryInfra when asked, and allow access. You do not need to enter a key. Full steps: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=tripadvisor-api&utm_content=en_mcp>

### Price

| `action` | Per 1,000 calls |
|---|---|
| `search` | $1.39 |
| `profile` | $1.39 |
| `reviews` | $1.39 |
| `restaurants` | $1.39 |
| `attractions` | $1.39 |

- Billing is per call, about $0.0014 each. Failed calls, empty results, parameter errors, and authentication failures are not charged.
- A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=tripadvisor-api&utm_content=en_pricing>

### Fields

These are the fields that the 5 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `search` (keyword search)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `name` | Name of the object itself, for account, product and business capabilities. |
| `category` | Category name in the platform's own taxonomy, not normalized across platforms. |
| `url` | Link to the record on the platform. |
| `rating` | Rating. **The scale varies by platform**: rating_scale on the same row gives the maximum (usually 5; Booking, Douban, iQIYI and NAVER use 10). |
| `review_count` | Number of reviews, for product and business capabilities. null means not disclosed, not 0. |
| `price_level` | Price tier shown as a number of $ signs ($ to $$$$), not an exact amount. |
| `ranking` | Rank among places of the same type in the same city, such as 3rd restaurant in the city. |
| `address` | Full address, passed through as is. |
| `city` | City name in the platform's language, not normalized. |
| `country` | Country or region: a full name or an ISO code depending on the platform, not normalized. |
| `location` | Location description passed through as is; the format varies by platform. |
| `phone` | Contact phone number, passed through without format normalization. |
| `website` | External website entered by the account or business. |
| `latitude` | Latitude. |
| `longitude` | Longitude. |
| `image_url` | Image link. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `rating_scale` | Maximum of rating in the same row: 5 for five-star scales, 10 for ten-point scales. |

All parameters and fields: <https://everyinfra.com/en/tripadvisor-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=tripadvisor-api&utm_content=en_fields_search>

#### `profile` (profile or object details)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `name` | Name of the object itself, for account, product and business capabilities. |
| `category` | Category name in the platform's own taxonomy, not normalized across platforms. |
| `url` | Link to the record on the platform. |
| `rating` | Rating. **The scale varies by platform**: rating_scale on the same row gives the maximum (usually 5; Booking, Douban, iQIYI and NAVER use 10). |
| `review_count` | Number of reviews, for product and business capabilities. null means not disclosed, not 0. |
| `price_level` | Price tier shown as a number of $ signs ($ to $$$$), not an exact amount. |
| `ranking` | Rank among places of the same type in the same city, such as 3rd restaurant in the city. |
| `address` | Full address, passed through as is. |
| `city` | City name in the platform's language, not normalized. |
| `country` | Country or region: a full name or an ISO code depending on the platform, not normalized. |
| `location` | Location description passed through as is; the format varies by platform. |
| `phone` | Contact phone number, passed through without format normalization. |
| `website` | External website entered by the account or business. |
| `latitude` | Latitude. |
| `longitude` | Longitude. |
| `image_url` | Image link. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `rating_scale` | Maximum of rating in the same row: 5 for five-star scales, 10 for ten-point scales. |

All parameters and fields: <https://everyinfra.com/en/tripadvisor-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=tripadvisor-api&utm_content=en_fields_profile>

#### `reviews` (reviews)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `rating` | Rating. **The scale varies by platform**: rating_scale on the same row gives the maximum (usually 5; Booking, Douban, iQIYI and NAVER use 10). |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `author_name` | Author's display name. |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `author_contributions` | Total number of reviews the reviewer has contributed. |
| `trip_type` | Trip type (business, couple, family or solo). |
| `trip_date` | Time of the reviewer's trip. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `language` | Content language code (for example zh, en) as judged by the platform; it can be wrong. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `rating_scale` | Maximum of rating in the same row: 5 for five-star scales, 10 for ten-point scales. |
| `author_location` | Reviewer's location. |
| `owner_response` | The business's public reply to this review: text, author_name and posted_at; absent when there is no reply. |
| `image_urls` | Array of image links in the platform's display order; absent when there are no images. |

All parameters and fields: <https://everyinfra.com/en/tripadvisor-api/reviews?utm_source=github&utm_medium=example_repo&utm_campaign=tripadvisor-api&utm_content=en_fields_reviews>

#### `restaurants` (restaurants)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `name` | Name of the object itself, for account, product and business capabilities. |
| `category` | Category name in the platform's own taxonomy, not normalized across platforms. |
| `url` | Link to the record on the platform. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `rating` | Rating. **The scale varies by platform**: rating_scale on the same row gives the maximum (usually 5; Booking, Douban, iQIYI and NAVER use 10). |
| `review_count` | Number of reviews, for product and business capabilities. null means not disclosed, not 0. |
| `price_level` | Price tier shown as a number of $ signs ($ to $$$$), not an exact amount. |
| `ranking` | Rank among places of the same type in the same city, such as 3rd restaurant in the city. |
| `address` | Full address, passed through as is. |
| `city` | City name in the platform's language, not normalized. |
| `country` | Country or region: a full name or an ISO code depending on the platform, not normalized. |
| `location` | Location description passed through as is; the format varies by platform. |
| `phone` | Contact phone number, passed through without format normalization. |
| `email` | Contact email address, passed through as is. |
| `website` | External website entered by the account or business. |
| `latitude` | Latitude. |
| `longitude` | Longitude. |
| `image_url` | Image link. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `cuisines` | Array of cuisine labels (such as Japanese or Seafood), as TripAdvisor gives them; absent when none are listed, which is common outside restaurants. |
| `rating_scale` | Maximum of rating in the same row: 5 for five-star scales, 10 for ten-point scales. |

All parameters and fields: <https://everyinfra.com/en/tripadvisor-api/restaurants?utm_source=github&utm_medium=example_repo&utm_campaign=tripadvisor-api&utm_content=en_fields_restaurants>

#### `attractions` (attractions)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `name` | Name of the object itself, for account, product and business capabilities. |
| `category` | Category name in the platform's own taxonomy, not normalized across platforms. |
| `url` | Link to the record on the platform. |
| `rating` | Rating. **The scale varies by platform**: rating_scale on the same row gives the maximum (usually 5; Booking, Douban, iQIYI and NAVER use 10). |
| `review_count` | Number of reviews, for product and business capabilities. null means not disclosed, not 0. |
| `ranking` | Rank among places of the same type in the same city, such as 3rd restaurant in the city. |
| `address` | Full address, passed through as is. |
| `city` | City name in the platform's language, not normalized. |
| `country` | Country or region: a full name or an ISO code depending on the platform, not normalized. |
| `location` | Location description passed through as is; the format varies by platform. |
| `phone` | Contact phone number, passed through without format normalization. |
| `email` | Contact email address, passed through as is. |
| `website` | External website entered by the account or business. |
| `latitude` | Latitude. |
| `longitude` | Longitude. |
| `image_url` | Image link. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `rating_scale` | Maximum of rating in the same row: 5 for five-star scales, 10 for ten-point scales. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |

All parameters and fields: <https://everyinfra.com/en/tripadvisor-api/attractions?utm_source=github&utm_medium=example_repo&utm_campaign=tripadvisor-api&utm_content=en_fields_attractions>

### FAQ

**Do I need a TripAdvisor account or cookie to call the API?**

No. Send the `Authorization: Bearer` header with your API key. The request body holds `platform`, `action`, and the capability parameters. You do not scan a QR code, keep a login session, or open a browser.

**How much does it cost? Are failed calls charged? Is there a free allowance?**

Billing is per call, from $1.39 per 1,000 calls. Failed calls, empty results, parameter errors, and authentication failures are not charged. A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=tripadvisor-api&utm_content=en_faq>

**Can I connect the TripAdvisor API to Claude or Cursor?**

Yes. The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. You install no local program. Setup for Claude, Cursor, ChatGPT, and Claude Code: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=tripadvisor-api&utm_content=en_faq>.

**What legal points apply when I use TripAdvisor data?**

The EveryInfra Terms of Service require you to make sure your use of the data follows applicable law and the terms of the relevant platform. Do not use the data for anything illegal or anything that violates privacy or intellectual property rights. Do not use bulk scraping for harassment, fraud, or other abuse. When you use personal information such as nicknames and avatars, keep only the fields your business needs.

**Which TripAdvisor data can I get?**

The EveryInfra TripAdvisor API has 5 capabilities:

- keyword search
- profile or object details
- reviews
- restaurants
- attractions

Parameters and return fields for each capability are on the platform page: <https://everyinfra.com/en/tripadvisor-api?utm_source=github&utm_medium=example_repo&utm_campaign=tripadvisor-api&utm_content=en_faq>

### Tested

Before release, we ran the 5 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py search "Marina Bay Sands Singapore" --out places.csv` | 2026-11-25 12:40 | 1 | $0.001389 |
| `python main.py place "<place url>" --out place.json` | 2026-11-25 12:40 | 1 | $0.001389 |
| `python main.py reviews "<place url>" --out reviews.csv` | 2026-11-25 12:41 | 20 | $0.001389 |
| `python main.py restaurants Singapore --out restaurants.csv` | 2026-11-25 12:41 | 10 | $0.001389 |
| `python main.py attractions Singapore --out attractions.csv` | 2026-11-25 12:43 | 10 | $0.001389 |

## 中文

本仓库用 Python 或 curl 读 TripAdvisor 公开数据：按地名搜酒店、餐厅和景点，读地点详情和游客评价，按城市列餐厅和景点。只需一把 EveryInfra API Key，不用 TripAdvisor 账号和 Cookie，也能作为 MCP 工具接进 Claude、Cursor。按调用次数计费，这 5 个能力每千次 $1.39（每次约 $0.0014），失败和空结果不收费。TripAdvisor 共 5 个能力：<https://everyinfra.com/tripadvisor-api?utm_source=github&utm_medium=example_repo&utm_campaign=tripadvisor-api&utm_content=zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/tripadvisor-api.git
cd tripadvisor-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py search "Marina Bay Sands Singapore" --out places.csv
python main.py place "<地点链接>" --out place.json
python main.py reviews "<地点链接>" --out reviews.csv
python main.py restaurants Singapore --out restaurants.csv
python main.py attractions Singapore --out attractions.csv
```

- `search` 混合返回酒店、餐厅和景点；地名后面带上城市更容易命中，它不是评论全文搜索。
- `place` 和 `reviews` 传 `search` 结果里的 `url`，要指向具体的酒店、餐厅或景点，不能是城市目录页。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=tripadvisor-api&utm_content=zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"tripadvisor","action":"search","params":{"keyword":"Marina Bay Sands Singapore"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`profile`、`reviews`、`restaurants`、`attractions` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 接进 Claude、Cursor（MCP）

远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key；服务器由 EveryInfra 运行，不用装本地程序。

Claude Code：

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor 等读 `mcp.json` 的客户端（[examples/mcp.json](examples/mcp.json)）：

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Claude 网页版和桌面版的自定义连接器、ChatGPT 只能填网址：填 <https://api.everyinfra.com/mcp/all>，连接时登录 EveryInfra 并允许，不用填 Key。完整步骤见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=tripadvisor-api&utm_content=zh_mcp>

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $1.39 |
| 主页或对象详情 | `profile` | $1.39 |
| 评价 | `reviews` | $1.39 |
| 餐厅 | `restaurants` | $1.39 |
| 景点 | `attractions` | $1.39 |

- 按调用次数计费，每次约 $0.0014；失败、空结果、参数错误和鉴权失败都不收费。
- 新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=tripadvisor-api&utm_content=zh_pricing>

### 返回字段

下面是这 5 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `search`（关键词搜索）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `name` | 名称。 |
| `category` | 分类名称，取值为原平台的分类体系，未做跨平台归一。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `rating` | 评分。 |
| `review_count` | 评价条数，用于商品/商家类能力。 |
| `price_level` | 价格档位，用 $ 数量表示（$ 到 $$$$），不是具体金额。 |
| `ranking` | 在同城同类中的排名（如「本市餐厅第 3 名」）。 |
| `address` | 详细地址，原文透传。 |
| `city` | 城市名，用原平台的语言书写，未做中英归一。 |
| `country` | 国家或地区。 |
| `location` | 地理位置描述，原文透传，格式随平台而异。 |
| `phone` | 联系电话，原文透传，未做号码格式归一。 |
| `website` | 账号或商家填写的外链网址。 |
| `latitude` | 纬度。 |
| `longitude` | 经度。 |
| `image_url` | 图片链接。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `rating_scale` | 上一列 `rating` 的满分。 |

完整参数和字段：<https://everyinfra.com/tripadvisor-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=tripadvisor-api&utm_content=zh_fields_search>

#### `profile`（主页或对象详情）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `name` | 名称。 |
| `category` | 分类名称，取值为原平台的分类体系，未做跨平台归一。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `rating` | 评分。 |
| `review_count` | 评价条数，用于商品/商家类能力。 |
| `price_level` | 价格档位，用 $ 数量表示（$ 到 $$$$），不是具体金额。 |
| `ranking` | 在同城同类中的排名（如「本市餐厅第 3 名」）。 |
| `address` | 详细地址，原文透传。 |
| `city` | 城市名，用原平台的语言书写，未做中英归一。 |
| `country` | 国家或地区。 |
| `location` | 地理位置描述，原文透传，格式随平台而异。 |
| `phone` | 联系电话，原文透传，未做号码格式归一。 |
| `website` | 账号或商家填写的外链网址。 |
| `latitude` | 纬度。 |
| `longitude` | 经度。 |
| `image_url` | 图片链接。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `rating_scale` | 上一列 `rating` 的满分。 |

完整参数和字段：<https://everyinfra.com/tripadvisor-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=tripadvisor-api&utm_content=zh_fields_profile>

#### `reviews`（评价）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `rating` | 评分。 |
| `like_count` | 点赞数。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `author_contributions` | 点评人累计贡献的点评数。 |
| `trip_type` | 出行类型（商务/情侣/家庭/独行）。 |
| `trip_date` | 点评人的出行时间。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `language` | 内容语言代码（如 zh、en），由平台判定，可能不准。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `rating_scale` | 上一列 `rating` 的满分。 |
| `author_location` | 点评人所在地。 |
| `owner_response` | 商家对这条评价的公开回复，含正文（text）、回复人（author_name）和回复时间（posted_at）；没有回复时不出现这个字段。 |
| `image_urls` | 图片链接数组，按平台展示顺序；没有图片时不出现这个字段。 |

完整参数和字段：<https://everyinfra.com/tripadvisor-api/reviews?utm_source=github&utm_medium=example_repo&utm_campaign=tripadvisor-api&utm_content=zh_fields_reviews>

#### `restaurants`（餐厅）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `name` | 名称。 |
| `category` | 分类名称，取值为原平台的分类体系，未做跨平台归一。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `rating` | 评分。 |
| `review_count` | 评价条数，用于商品/商家类能力。 |
| `price_level` | 价格档位，用 $ 数量表示（$ 到 $$$$），不是具体金额。 |
| `ranking` | 在同城同类中的排名（如「本市餐厅第 3 名」）。 |
| `address` | 详细地址，原文透传。 |
| `city` | 城市名，用原平台的语言书写，未做中英归一。 |
| `country` | 国家或地区。 |
| `location` | 地理位置描述，原文透传，格式随平台而异。 |
| `phone` | 联系电话，原文透传，未做号码格式归一。 |
| `email` | 商家公开邮箱。 |
| `website` | 账号或商家填写的外链网址。 |
| `latitude` | 纬度。 |
| `longitude` | 经度。 |
| `image_url` | 图片链接。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `cuisines` | 菜系标签数组（如 Japanese、Seafood），按 TripAdvisor 原文；没有时不出现这个字段，多见于餐厅。 |
| `rating_scale` | 上一列 `rating` 的满分。 |

完整参数和字段：<https://everyinfra.com/tripadvisor-api/restaurants?utm_source=github&utm_medium=example_repo&utm_campaign=tripadvisor-api&utm_content=zh_fields_restaurants>

#### `attractions`（景点）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `name` | 名称。 |
| `category` | 分类名称，取值为原平台的分类体系，未做跨平台归一。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `rating` | 评分。 |
| `review_count` | 评价条数，用于商品/商家类能力。 |
| `ranking` | 在同城同类中的排名（如「本市餐厅第 3 名」）。 |
| `address` | 详细地址，原文透传。 |
| `city` | 城市名，用原平台的语言书写，未做中英归一。 |
| `country` | 国家或地区。 |
| `location` | 地理位置描述，原文透传，格式随平台而异。 |
| `phone` | 联系电话，原文透传，未做号码格式归一。 |
| `email` | 商家公开邮箱。 |
| `website` | 账号或商家填写的外链网址。 |
| `latitude` | 纬度。 |
| `longitude` | 经度。 |
| `image_url` | 图片链接。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `rating_scale` | 上一列 `rating` 的满分。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |

完整参数和字段：<https://everyinfra.com/tripadvisor-api/attractions?utm_source=github&utm_medium=example_repo&utm_campaign=tripadvisor-api&utm_content=zh_fields_attractions>

### 常见问题

**调用时要不要提供 TripAdvisor 账号或 Cookie？**

不用，请求头带 `Authorization: Bearer` 和 API Key 就能调，请求体写 `platform`、`action` 和能力参数。不用扫码、维护登录状态，也不用开浏览器。

**怎么收费？失败了收不收钱？有免费额度吗？**

按调用次数计费，每千次 $1.39 起。失败、空结果、参数错误和鉴权失败都不收费。新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见定价页 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=tripadvisor-api&utm_content=zh_faq>

**能把 TripAdvisor 接口接进 Claude、Cursor 吗？**

能，远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key，不用装本地程序。Claude、Cursor、ChatGPT、Claude Code 配置见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=tripadvisor-api&utm_content=zh_faq>。

**用 TripAdvisor 数据要注意哪些合规问题？**

EveryInfra 服务条款要求你自行确保数据用法符合适用法律和相关平台条款，禁止用于违法、侵犯隐私或知识产权，或批量抓取用于骚扰、欺诈等恶意用途。用到昵称、头像等个人信息时，只留业务用得上的字段。

**可以拿到 TripAdvisor 的哪些数据？**

TripAdvisor 有 5 个能力：关键词搜索、主页或对象详情、评价、餐厅、景点。每个能力的参数和返回字段见平台页 <https://everyinfra.com/tripadvisor-api?utm_source=github&utm_medium=example_repo&utm_campaign=tripadvisor-api&utm_content=zh_faq>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 5 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py search "Marina Bay Sands Singapore" --out places.csv` | 2026-11-25 12:40 | 1 | $0.001389 |
| `python main.py place "<地点链接>" --out place.json` | 2026-11-25 12:40 | 1 | $0.001389 |
| `python main.py reviews "<地点链接>" --out reviews.csv` | 2026-11-25 12:41 | 20 | $0.001389 |
| `python main.py restaurants Singapore --out restaurants.csv` | 2026-11-25 12:41 | 10 | $0.001389 |
| `python main.py attractions Singapore --out attractions.csv` | 2026-11-25 12:43 | 10 | $0.001389 |

`profile` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "id": "1770798",
  "category": "hotel",
  "rating": 4.8,
  "review_count": 2780,
  "rating_scale": 5
}
```

<!-- company-info -->
## Company

EveryInfra LLC · 30 N Gould St, Ste N, Sheridan, WY 82801, USA · +1 (307) 418-3419 · [everyinfra.com](https://everyinfra.com)
<!-- /company-info -->

## License

MIT
