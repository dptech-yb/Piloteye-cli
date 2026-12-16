---
title: 回溯 UniLab 已回传的 CSV
description: 按设备、接收日期和文件名定位历史表格，读取数据行或下载原件。
---

在网页「从 Uni-Lab 导入数据」里能看到的回传 CSV，可以用 CLI 直接读表。查询不会触发实验导入、消耗上传记录或控制设备。

## 1. 授权和查找文件

```bash
datacore auth login --unilab
datacore unilab devices --json
datacore unilab list --device lab01 --start 2026-01-01 --end 2026-01-31 --all --json
datacore unilab list --filename "example.csv" --json
```

登录时单独申请 `unilab:read`，账号还需有网页内部设备数据的读取权限。原来同时使用新威的用户请运行 `datacore auth login --unilab --neware`。重新登录会替换本地凭据。

将示例设备号换成 `data.devices` 中的值。日期按北京时间计算，包含起止两天。带时区的 ISO 时间按左闭右开区间处理。筛选依据是文件**最近一次接收时间**，与文件名中的实验时间可能不同。

列表 `data.items` 按最近接收时间倒序。相同设备上传的相同内容只列一份，`receiveCount` 记录接收次数。文件名精确匹配原名或任一次回传的名称。同名文件可能对应不同内容，请用设备、时间、列名、行数和 SHA-256 确认，再使用该条的 `id`。

## 2. 读表或下载原件

将示例中的 42 替换成上一步的文件 ID。

```bash
datacore unilab rows --upload-id 42 --limit 10 --json
datacore unilab rows --upload-id 42 --all --json > rows.json
datacore unilab download --upload-id 42 --output original.csv
```

`data.columns` 是表头，`data.rows` 是本次读取的行，`data.rowCount` 是整张表的数据行数。单元格按字符串返回，空值及前导零会保留。列表和读表默认每页 100 条，用 `--offset` 传入上一页的 `data.nextOffset`，直到它为空。用 `--all` 可从指定位置自动读到最后。列表持续更新时请用上传 ID 去重，遇到 `listing_changed` 请重新查询。

大文件、重复表头或需要原始编码时，建议直接下载。CLI 按平台保存的 SHA-256 校验原件，保留原始字节，不覆盖本地已有文件。若提示 `file_gone`，说明平台记录仍在但原始文件已缺失，请联系管理员核对。
