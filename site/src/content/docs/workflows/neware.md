---
title: 按电池条码查询新威通道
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

`candidate.devUid` 和 `candidate.chlNo` 是源设备与通道标识，`testId` 标识该次测试。时间包含时区。最近测点在 `latestSample`，包括采样时间、电压（V）、电流（A）、原始循环号和工步号。测点分表缺失时结果为 `null`。

查询只读同步记录，不能确认设备的实时占用。需要操作设备时，先在设备控制系统核实电池、测试和通道的实时对应关系。
