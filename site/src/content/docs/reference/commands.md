---
title: CLI 命令参考
description: 由当前 Piloteye Data CLI 参数定义自动生成的命令与选项参考。
---

> 可将 `piloteye-data` 换成 `pd` 或 `pe data`，原有 `datacore` 脚本仍可用。

## `piloteye-data setup`

安装 Skills 并登录 Piloteye Data

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--no-browser` | — |
| `--install-token-stdin` | — |
| `--allow-file-credential` | — |

## `piloteye-data doctor`

检查 CLI、Skills、网络和授权状态

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |

## `piloteye-data update`

升级 CLI 并同步 Skills

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--version` | — |

## `piloteye-data uninstall`

从当前 Python 环境移除 CLI 包、授权与 Skills

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--yes` | — |

## `piloteye-data auth login`

在浏览器中授权当前设备

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--no-browser` | — |
| `--unilab` | 在常规权限外申请 UniLab 回传 CSV 只读权限，可与 --neware 同用 |
| `--neware` | 在常规权限外申请新威通道与历史测点只读查询 |
| `--install-token-stdin` | 从标准输入安全兑换一次性 Agent 安装 Token |
| `--allow-file-credential` | — |

## `piloteye-data auth logout`

撤销当前设备授权

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |

## `piloteye-data auth status`

查看当前登录身份与授权状态

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |

## `piloteye-data login`

登录（auth login）

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--no-browser` | — |
| `--unilab` | 在常规权限外申请 UniLab 回传 CSV 只读权限，可与 --neware 同用 |
| `--neware` | 在常规权限外申请新威通道与历史测点只读查询 |
| `--install-token-stdin` | 从标准输入安全兑换一次性 Agent 安装 Token |
| `--allow-file-credential` | — |

## `piloteye-data whoami`

查看当前身份（auth status）

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |

## `piloteye-data logout`

退出登录（auth logout）

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |

## `piloteye-data skills install`

将内置 Skills 同步到通用 Agent 目录

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--force` | — |
| `--agent` | 为指定的非通用 Agent 添加适配目录；可重复，使用 * 表示全部 |
| `--copy` | 复制到 Agent 目录而非创建符号链接 |

## `piloteye-data skills list`

列出 CLI 自带的 Skills

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |

## `piloteye-data skills read`

读取一个内置 Skill 的完整说明

### 参数

| 名称 | 必填 | 可选值 |
| --- | --- | --- |
| `name` | 是 | — |

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |

## `piloteye-data skills uninstall`

移除 Piloteye Data Skills

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--yes` | — |

## `piloteye-data quota`

查看今日自动化额度

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |

## `piloteye-data capabilities`

查看平台开放能力目录

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |

## `piloteye-data project list`

列出有权访问的项目

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |

## `piloteye-data project show`

查看项目详情

### 参数

| 名称 | 必填 | 可选值 |
| --- | --- | --- |
| `id` | 是 | — |

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |

## `piloteye-data project lineage`

查看项目数据血缘

### 参数

| 名称 | 必填 | 可选值 |
| --- | --- | --- |
| `id` | 是 | — |

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |

## `piloteye-data project create`

从 JSON 创建项目

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--file` | JSON 请求文件 |
| `--yes` | 确认本次写入 |

## `piloteye-data project update`

从 JSON 更新项目

### 参数

| 名称 | 必填 | 可选值 |
| --- | --- | --- |
| `id` | 是 | — |

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--file` | JSON 请求文件 |
| `--yes` | 确认本次写入 |

## `piloteye-data experiment list`

列出有权访问的实验

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--project-id` | — |

## `piloteye-data experiment show`

查看实验完整记录

### 参数

| 名称 | 必填 | 可选值 |
| --- | --- | --- |
| `id` | 是 | — |

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |

## `piloteye-data experiment lineage`

查看实验数据血缘

### 参数

| 名称 | 必填 | 可选值 |
| --- | --- | --- |
| `id` | 是 | — |

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |

## `piloteye-data experiment create`

在任务下从 JSON 创建实验

### 参数

| 名称 | 必填 | 可选值 |
| --- | --- | --- |
| `task_id` | 是 | — |

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--file` | JSON 请求文件 |
| `--yes` | 确认本次写入 |

## `piloteye-data experiment update`

从 JSON 更新实验

### 参数

| 名称 | 必填 | 可选值 |
| --- | --- | --- |
| `id` | 是 | — |

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--file` | JSON 请求文件 |
| `--yes` | 确认本次写入 |

## `piloteye-data chemical search`

搜索物质

### 参数

| 名称 | 必填 | 可选值 |
| --- | --- | --- |
| `q` | 是 | — |

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--category` | — |
| `--limit` | — |
| `--offset` | — |

## `piloteye-data chemical show`

查看物质详情

### 参数

| 名称 | 必填 | 可选值 |
| --- | --- | --- |
| `id` | 是 | — |

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |

## `piloteye-data chemical resolve`

批量解析物质名称

### 参数

| 名称 | 必填 | 可选值 |
| --- | --- | --- |
| `names` | 是 | — |

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |

## `piloteye-data booking list`

查看预约

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--year` | — |
| `--month` | — |

## `piloteye-data booking show`

查看预约详情

### 参数

| 名称 | 必填 | 可选值 |
| --- | --- | --- |
| `id` | 是 | — |

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |

## `piloteye-data booking qualified`

查看可选执行人

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--station` | — |
| `--material-state` | — |

## `piloteye-data booking create`

从 JSON 创建预约

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--file` | JSON 请求文件 |
| `--yes` | 确认本次写入 |

## `piloteye-data booking update`

从 JSON 更新预约

### 参数

| 名称 | 必填 | 可选值 |
| --- | --- | --- |
| `id` | 是 | — |

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--file` | JSON 请求文件 |
| `--yes` | 确认本次写入 |

## `piloteye-data booking cancel`

取消预约

### 参数

| 名称 | 必填 | 可选值 |
| --- | --- | --- |
| `id` | 是 | — |

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--yes` | — |

## `piloteye-data reagent inventory`

查询库存

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--q` | — |
| `--status` | — |
| `--limit` | — |
| `--offset` | — |

## `piloteye-data reagent substances`

查询试剂物质

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--q` | — |
| `--status` | — |
| `--limit` | — |
| `--offset` | — |

## `piloteye-data reagent workbench`

查看工作台

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--q` | — |
| `--status` | — |
| `--limit` | — |
| `--offset` | — |

## `piloteye-data reagent tasks`

查看任务

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--q` | — |
| `--status` | — |
| `--limit` | — |
| `--offset` | — |

## `piloteye-data reagent task`

查看任务详情

### 参数

| 名称 | 必填 | 可选值 |
| --- | --- | --- |
| `id` | 是 | — |

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |

## `piloteye-data reagent create-task`

从 JSON 创建任务

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--file` | JSON 请求文件 |
| `--yes` | 确认本次写入 |

## `piloteye-data reagent assign`

指派任务

### 参数

| 名称 | 必填 | 可选值 |
| --- | --- | --- |
| `id` | 是 | — |

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--file` | JSON 请求文件 |
| `--yes` | 确认本次写入 |

## `piloteye-data reagent status`

更新任务状态

### 参数

| 名称 | 必填 | 可选值 |
| --- | --- | --- |
| `id` | 是 | — |

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--file` | JSON 请求文件 |
| `--yes` | 确认本次写入 |

## `piloteye-data reagent confirm`

确认任务

### 参数

| 名称 | 必填 | 可选值 |
| --- | --- | --- |
| `id` | 是 | — |

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--yes` | — |

## `piloteye-data unilab devices`

列出有回传记录的设备

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--json` | — |

## `piloteye-data unilab list`

按最近接收时间倒序查询历史 CSV

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--device` | 完整设备号 |
| `--filename` | 原始或历次回传的完整文件名 |
| `--start` | 最近接收时间起点，含北京时间日期或带时区的 ISO 时间 |
| `--end` | 含北京时间整日，或不含指定的带时区 ISO 时刻 |
| `--offset` | 跳过的文件或行数 |
| `--limit` | 每页 1–1000 条，默认 100 |
| `--all` | 从 offset 起自动翻到末页 |
| `--json` | — |

## `piloteye-data unilab rows`

按上传 ID 读取 CSV 的列和数据行

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--upload-id` | unilab list 返回的 id |
| `--offset` | 跳过的文件或行数 |
| `--limit` | 每页 1–500 条，默认 100 |
| `--all` | 从 offset 起自动翻到末页 |
| `--json` | — |

## `piloteye-data unilab download`

下载原始 CSV 并校验 SHA-256

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--output` | 另存为本地文件，不覆盖已有文件 |
| `--upload-id` | unilab list 返回的 id |
| `--json` | — |

## `piloteye-data neware channel`

按完整电池条码查询候选通道和最近测点

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--barcode` | 完整电池条码，保留前导零和大小写 |
| `--json` | — |

## `piloteye-data neware records`

按 Test ID 读取新威历史测点，支持分页和增量

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--test-id` | 通道查询返回的测试 ID |
| `--limit` | 每页 1–2000 点，默认 500 |
| `--cursor` | 同一次测试上次返回的 nextCursor，仅读取其后的点 |
| `--all` | 自动翻页，合并输出当前可读测点 |
| `--json` | — |

## `piloteye-data tool history`

查看本人的工具运行历史

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--limit` | — |

## `piloteye-data feedback new`

在终端与平台 AI 澄清并确认提交

### 参数

| 名称 | 必填 | 可选值 |
| --- | --- | --- |
| `message` | 是 | — |

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--public` | 公开摘要和截图，默认私有 |
| `--allow-incomplete` | 明确允许保存为待澄清 |
| `--image` | 已打码的 PNG、JPEG、WebP 截图，最大 5 MiB |
| `--page` | 目标页面路由或链接 |
| `--tool` | 目标工具标识 |
| `--project` | 目标项目编号 |
| `--json` | — |

## `piloteye-data feedback submit`

提交结构化反馈，缺项返回待问问题

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--file` | JSON 文件；- 表示标准输入 |
| `--yes` | 确认发送所选文字和截图 |
| `--image` | 已打码的 PNG、JPEG、WebP 截图，最大 5 MiB |
| `--page` | 目标页面路由或链接 |
| `--tool` | 目标工具标识 |
| `--project` | 目标项目编号 |
| `--json` | — |

## `piloteye-data feedback list`

查看反馈及处理进度

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--view` | — |
| `--status` | — |
| `--q` | — |
| `--offset` | — |
| `--limit` | — |
| `--json` | — |

## `piloteye-data feedback show`

查看反馈详情

### 参数

| 名称 | 必填 | 可选值 |
| --- | --- | --- |
| `id` | 是 | — |

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--json` | — |

## `piloteye-data feedback comment`

补充反馈说明

### 参数

| 名称 | 必填 | 可选值 |
| --- | --- | --- |
| `id` | 是 | — |
| `message` | 是 | — |

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--yes` | — |
| `--json` | — |

## `piloteye-data feedback accept`

确认解决

### 参数

| 名称 | 必填 | 可选值 |
| --- | --- | --- |
| `id` | 是 | — |

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--message` | — |
| `--yes` | — |
| `--json` | — |

## `piloteye-data feedback reopen`

验收未通过

### 参数

| 名称 | 必填 | 可选值 |
| --- | --- | --- |
| `id` | 是 | — |

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--message` | — |
| `--yes` | — |
| `--json` | — |

## `piloteye-data feedback export`

导出作为用户数据的 Markdown 任务书

### 参数

| 名称 | 必填 | 可选值 |
| --- | --- | --- |
| `id` | 是 | — |

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--output` | — |
| `--json` | — |

## `piloteye-data conductivity list`

列出实验中的探索记录和轮次

### 参数

| 名称 | 必填 | 可选值 |
| --- | --- | --- |
| `experiment` | 是 | — |

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |

## `piloteye-data conductivity status`

查看轮次状态与下一步动作

### 参数

| 名称 | 必填 | 可选值 |
| --- | --- | --- |
| `target` | 是 | — |

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |

## `piloteye-data conductivity recommend`

提交本轮推荐配方计算

### 参数

| 名称 | 必填 | 可选值 |
| --- | --- | --- |
| `target` | 是 | — |

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--yes` | — |
| `--wait` | — |
| `--timeout` | — |

## `piloteye-data conductivity export`

导出 UniLab、称量单或示例文件

### 参数

| 名称 | 必填 | 可选值 |
| --- | --- | --- |
| `target` | 是 | — |

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--format` | — |
| `--output` | — |
| `--total-mass-g` | — |

## `piloteye-data conductivity train`

提交五折训练并跟踪状态

### 参数

| 名称 | 必填 | 可选值 |
| --- | --- | --- |
| `target` | 是 | — |

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--yes` | — |
| `--wait` | — |
| `--timeout` | — |

## `piloteye-data conductivity compare`

比较当前模型与推荐基线

### 参数

| 名称 | 必填 | 可选值 |
| --- | --- | --- |
| `target` | 是 | — |

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |

## `piloteye-data conductivity next`

确认并开启下一轮

### 参数

| 名称 | 必填 | 可选值 |
| --- | --- | --- |
| `target` | 是 | — |

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--yes` | — |

## `piloteye-data conductivity validate`

只读校验实测 CSV

### 参数

| 名称 | 必填 | 可选值 |
| --- | --- | --- |
| `target` | 是 | — |
| `file` | 是 | — |

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |

## `piloteye-data conductivity upload`

校验并上传实测 CSV

### 参数

| 名称 | 必填 | 可选值 |
| --- | --- | --- |
| `target` | 是 | — |
| `file` | 是 | — |

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--yes` | — |
| `--no-merge` | — |

## `piloteye-data conductivity retry-fold`

只重试一个未完成训练折

### 参数

| 名称 | 必填 | 可选值 |
| --- | --- | --- |
| `target` | 是 | — |

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--fold` | — |
| `--yes` | — |

## `piloteye-data conductivity decide`

记录继续或停止的轮次结论

### 参数

| 名称 | 必填 | 可选值 |
| --- | --- | --- |
| `target` | 是 | — |
| `decision` | 是 | continue / stop |

### 选项

| 选项 | 说明 |
| --- | --- |
| `--base-url` | — |
| `--json` | — |
| `--request-id` | 为本次调用指定可追踪请求 ID |
| `--timeout` | HTTP 请求超时秒数 |
| `--version` | show program's version number and exit |
| `--reason` | — |
| `--yes` | — |
