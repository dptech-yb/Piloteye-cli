---
name: datacore-neware
description: "按电池或电芯完整条码查新威设备、测试通道和同步测点。Use for read-only Neware battery barcode to channel lookup, including ambiguous, stale or reused channels."
metadata:
  version: "0.6.0"
  requires:
    bins: ["datacore"]
  cliHelp: "datacore neware channel --help"
---

# 新威通道查询

1. 使用完整电池条码，保留大小写和前导零。只有配方、批次或通道简称时，先向用户确认条码。
2. 通过参数数组调用 `datacore neware channel --barcode=EXAMPLE-001 --json`，将示例替换为实际条码。不要把输入拼进 shell 脚本。缺少授权时请用户自行运行 `datacore auth login --neware`，不要索取凭据。
3. 先检查 `ok` 和 `data.status`。仅当状态为 `candidate` 且 `data.candidate` 有值时，报告候选设备 `devUid`、原始通道 `chlNo`、测试 `testId` 和 `latestDataTime`。说清这是同步记录，不能确认现场正在运行或暂停。
4. `latestSample` 有值时附上测点时间、电压（V）、电流（A）和原始循环、工步序号。缺失值留空，禁止补零。用 `warnings` 说明限制。
5. `not_found` 时核对条码及同步延迟。`history_only` 仅可说明过去的测试。`stale`、`uncertain`、`ambiguous` 或 `truncated` 时说明原因并请用户核实测试 ID 和上机时间。不要从历史列表自行选取通道。
6. 同步库不能证明当前占用。不得将结果直接用于启动、停止、暂停或切换通道。实时身份、占用和控制权限由设备控制系统独立核实。
