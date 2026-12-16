---
title: 新威通道与历史测点
description: 在已授权的同步记录中定位设备、通道、测试 ID 和最近测点。
---

从 v0.6.0 开始，已开放新威查询的平台支持按完整电池条码精确检索。条码保留大小写和前导零。普通登录不自动申请 `neware:read`，账号还需具备平台新威访问权限。

```bash
datacore auth login --neware
datacore neware channel --barcode "EXAMPLE-001" --json
datacore skills read datacore-neware
```

先检查 `ok`，再看 `data.status`。没有匹配记录也可以是一次成功的查询。

| 状态 | 含义 |
| --- | --- |
| `candidate` | 同步记录中只有一个符合条件的候选，见 `data.candidate` |
| `not_found` | 未找到该完整条码，检查条码和同步时间 |
| `history_only` | 仅有已结束或通道已复用的记录 |
| `ambiguous` | 多条可能记录或已超出展示上限 |
| `stale` | 未结束记录已超过同步时效 |
| `uncertain` | 数据缺失、时间异常或通道分配冲突 |

`candidate.devUid` 和 `candidate.chlNo` 是源设备与通道标识，`testId` 标识该次测试。时间包含时区。最近测点在 `latestSample`，包括采样时间、电压（V）、电流（A）、原始循环号和工步号。系统会同时检查上柜日分表和后续测点分表，未找到有效测点时返回 `null`。

查询只读同步记录，不能确认设备的实时占用。需要操作设备时，先在设备控制系统核实电池、测试和通道的实时对应关系。

## 按测试 ID 读取历史曲线

v0.7.0 起可查询运行中、已停止或已复用通道的历史测试。将 12345 换成上一步 `data.records` 中核对过的 `testId`。通道命令的 records 列出测试任务，下面的命令才返回测点。

```bash
datacore neware records --test-id 12345 --all --json > records.json
datacore neware records --test-id 12345 --limit 500 --json
datacore neware records --test-id 12345 --cursor "上一次的nextCursor" --json
```

- 默认每页 500 点，最多 2000 点。读取 `data.points`，按时间和序号排序。保存成功后将 `data.nextCursor` 传给下一页，直到 `hasMore` 为 false。末页游标可供下次增量查询。没有新点时保留原游标。
- `--all` 自动翻页，适合 20 万点以内的测试，可与 `--cursor` 连用。更大的任务逐页保存。游标对应指定测试的最后一个测点，较早时刻补录或修订的数据需从头复核。
- `not_found` 表示未查到测试，`empty` 表示目前查不到符合条件的测点。请检查 warnings。同步数据可能滞后，末页仅表示已读完本次可见的测点。
- 每个点含 recordedAt（带时区）、seqNo、cycleNo、stepNo、stepTimeMs、voltageV、currentA、capacityAh、energyWh。容量和能量为原始测点值，单位 Ah、Wh。与 Excel 的 mA、mAh、mWh 比较时需乘 1000。缺失值为 null。
