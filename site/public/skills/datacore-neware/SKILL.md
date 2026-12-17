---
name: datacore-neware
description: "按电池条码查新威通道，按 Test ID 分页或增量读取历史电压、电流、容量、能量，供绘制曲线。Use for read-only Neware battery barcode to channel lookup, including ambiguous, stale or reused channels."
metadata:
  version: "0.8.0"
  requires:
    bins: ["piloteye-data"]
  cliHelp: "piloteye-data neware --help"
---

# 新威通道查询

1. 使用完整电池条码，保留大小写和前导零。只有配方、批次或通道简称时，先向用户确认条码。
2. 通过参数数组调用 `piloteye-data neware channel --barcode=EXAMPLE-001 --json`，将示例替换为实际条码。不要把输入拼进 shell 脚本。缺少授权时请用户自行运行 `piloteye-data auth login --neware`，不要索取凭据。
3. 先检查 `ok` 和 `data.status`。仅当状态为 `candidate` 且 `data.candidate` 有值时，报告候选设备 `devUid`、原始通道 `chlNo`、测试 `testId` 和 `latestDataTime`。说清这是同步记录，不能确认现场正在运行或暂停。
4. `latestSample` 有值时附上测点时间、电压（V）、电流（A）和原始循环、工步序号。缺失值留空，禁止补零。用 `warnings` 说明限制。
5. `not_found` 时核对条码及同步延迟。`history_only` 仅可说明过去的测试。`stale`、`uncertain`、`ambiguous` 或 `truncated` 时说明原因并请用户核实测试 ID 和上机时间。不要从历史列表自行选取通道。
6. 同步库不能证明当前占用。不得将结果直接用于启动、停止、暂停或切换通道。实时身份、占用和控制权限由设备控制系统独立核实。

## 历史曲线和增量

1. 已知 Test ID 可直接查询。仅有条码时，先用 channel 查找测试，结合上机时间核对。多条记录时先确定目标测试。已停止和已换通道的测试仍可按原 testId 查询。
2. 调用 `piloteye-data neware records --test-id 12345 --limit 500 --json`，替换示例 ID。读取 `data.points` 并检查 warnings、status 和 hasMore。逐页保存 nextCursor，用 `--cursor` 续读。同一测试可在末页保留游标，之后只拉新增点。不要混用不同测试的游标。
3. 可用 `--all` 自动翻页。大结果写入本地文件供绘图，避免将整个数组送入模型。横坐标用带时区的 recordedAt，电压 voltageV、电流 currentA、容量 capacityAh、能量 energyWh 的单位依次为 V、A、Ah、Wh。空值保留，缺口不能补零。说明数据截止时刻，不将同步结果当作实时状态。
