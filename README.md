# Piloteye Data CLI

在终端查询项目、实验、UniLab 回传表格和新威电池数据，管理预约、试剂和反馈，或运行电导率优化流程。CLI 和 Agent Skills 共用平台账号与权限。写入和云端计算仍需显式确认。

完整文档与 Agent 可读入口：[datacore-cli.dp.cd.mba](https://datacore-cli.dp.cd.mba)

## 选择命令入口

| 用法 | 示例 |
| --- | --- |
| 常用短命令 | `pd login`、`pd whoami`、`pd project list` |
| Piloteye 统一入口 | `pe data project list` 或 `piloteye data project list` |
| 脚本与 Agent | `piloteye-data --json project list` |
| 兼容入口 | `datacore project list`、`dc project list` |

原 DataCore CLI 用户可以继续使用 `datacore`。所有入口共享登录、权限、环境变量、Skills 和输出格式。旧版用户在 macOS 或 Linux 上请重新运行一键安装脚本以创建新命令，可加 `--no-setup` 保留授权并跳过登录。旧脚本和 `DATACORE_*` 配置无需修改。

如果机器上已有同名工具（例如系统计算器 `dc`），请使用 `piloteye-data`。一键安装会保留原有命令。手动安装 wheel 时请使用独立虚拟环境，新安装选 `piloteye_data`，升级旧包选 `datacore_cli`。两个包提供相同功能，同一环境只装一个。

## 一键安装

需要 Python 3.10 或更高版本。安装仅写入当前用户目录，不需要管理员或 `sudo` 权限。

### macOS / Linux

```bash
curl -fsSL https://github.com/dptech-yb/Piloteye-cli/releases/latest/download/install.sh | sh
```

### Windows PowerShell

```powershell
irm https://github.com/dptech-yb/Piloteye-cli/releases/latest/download/install.ps1 | iex
```

需要固定版本或不执行引导时，也可以直接安装 GitHub Release 中的 wheel：

```bash
python -m pip install https://github.com/dptech-yb/Piloteye-cli/releases/download/v0.8.0/piloteye_data-0.8.0-py3-none-any.whl
pd setup
```

安装脚本会验证 Release 中 wheel 的 SHA256，然后安装 CLI、同步 Skills 并引导浏览器授权。密码、飞书和 Bohrium 登录最终均授权给当前 Piloteye Data 平台账号。

Skills 采用开放 Agent Skills 结构，统一安装到 `~/.agents/skills`。安装程序会识别已有的 Claude Code、Codex、Continue、Trae 等非通用目录并建立适配链接；Windows 或不支持符号链接的环境自动回退为复制。v0.1—v0.3 的 Codex 专属目录会在升级时无损迁移。

如果 CLI 已安装，只想通过标准 Skills 管理器同步到其他 Agent，可以执行：

```bash
npx skills add https://datacore-cli.dp.cd.mba -g -y
```

### 交给 Agent 安装

无法打开浏览器或回传授权链接时，在 Piloteye Data 的 `/cli` 页面生成“Agent 安装指令”，复制整段给 Agent。指令中的 `dc_install_…` Token 约 10 分钟有效、只能兑换一次；Agent 通过标准输入执行：

```bash
pd setup --install-token-stdin --allow-file-credential
```

兑换后的正式凭据直接写入系统钥匙串；无钥匙串环境只有在上述明确选项下才保存为权限 `0600` 的本地文件。CLI 不打印正式凭据，授权可在个人中心随时撤销。

云端模型任务使用当前 Piloteye Data 用户在个人中心 OAuth 连接的 Bohrium 账号。AK 仅由 Piloteye Data
服务端按任务获取，不进入 CLI、Skill、Agent、命令参数或对话。未连接时，CLI 会返回可打开的
个人中心链接；完成连接后再继续原命令。

## 快速开始

```bash
pd setup
pd doctor
pd auth status
pd skills list
pd skills read datacore
pd skills install --force
pd --json capabilities
pd --json quota
```

日常平台查询：

```bash
pd --json project list
pd --json experiment list
pd --json chemical search 'LiPF6'
pd --json booking list --year 2026 --month 8
pd --json reagent inventory --q EC
pd --json tool history --limit 20
```

创建或修改使用明确的 JSON 文件并显式确认；例如：

```bash
pd project create --file project.json --yes
pd booking create --file booking.json --yes
```

专业电导工作流先按项目和实验列出可选轮次，再使用返回的轮次页面链接继续：

```bash
pd --json experiment list --project-id 17
pd --json conductivity list 48
pd --json conductivity status '<轮次页面链接>'
pd conductivity export '<轮次页面链接>' --format unilab --output task.xls
pd conductivity validate '<轮次页面链接>' measured.csv
pd conductivity upload '<轮次页面链接>' measured.csv --yes
pd conductivity train '<轮次页面链接>' --wait --yes
pd conductivity retry-fold '<轮次页面链接>' --fold 3 --yes
```

完整约定见内置 Skills：

- `datacore`：平台访问、安全与命令约定。
- `datacore-conductivity`：电导率预测迭代工作流。

额度按 Piloteye Data 用户累计，CLI、Skills 和第三方 Agent 共用；每天北京时间 00:00 自动进入新周期。运行 `pd quota` 查看剩余量，管理员可在平台管理页设置长期覆盖或仅今日加额。

## 自动化与 CI

受管 CI 可以通过机密变量提供可撤销的 `DATACORE_TOKEN`，不要把 Token 写入仓库或命令历史。普通无桌面 Agent 优先使用上面的一次性安装指令：

```bash
export DATACORE_TOKEN='...'
pd --json conductivity status round28002
```

成功输出包含 `ok`、`command`、`summary`、`data`、`artifacts` 和 `warnings`；失败输出包含稳定的 `code`、`message`、`action`、`retryable` 和 `details`。

## 更新与卸载

```bash
pd update
curl -fsSL https://github.com/dptech-yb/Piloteye-cli/releases/latest/download/uninstall.sh | sh
```

Windows PowerShell：

```powershell
irm https://github.com/dptech-yb/Piloteye-cli/releases/latest/download/uninstall.ps1 | iex
```

`pd update` 从官方 GitHub Release 下载 wheel，按同一 Release 的 `SHA256SUMS` 校验后安装，再同步 Skills；不依赖 PyPI。独立卸载脚本会撤销当前设备授权，并清理受管 CLI、启动器、Skills 和 Agent 适配链接；用户改过的 Skill 安全备份默认保留，明确需要一并删除时可执行 `curl -fsSL https://github.com/dptech-yb/Piloteye-cli/releases/latest/download/uninstall.sh | sh -s -- --purge-backups`，Windows 下载脚本后传入 `-PurgeBackups`。直接用 pip/wheel 安装的用户也可以运行 `pd uninstall --yes`，但一键安装用户应使用独立脚本，以便同时清理专用 venv 和启动器。重复安装是幂等的，并会同步最新 Skills。非通用 Agent 没有被自动识别时，可运行 `pd skills install --agent NAME --force`；使用 `--agent '*'` 可为所有内置适配目标安装。`pd skills read NAME` 可直接向 Agent 返回完整 Skill 内容，无需猜测本机目录。

## 发布可信度

每个 GitHub Release 同时提供：

- wheel 与源码包；
- `SHA256SUMS`；
- CycloneDX SBOM；
- Sigstore 签名 bundle；
- GitHub Artifact Attestation 构建来源证明。

安全问题请按 [SECURITY.md](SECURITY.md) 私下报告。

## UniLab 回传表格（v0.8.0）

```bash
pd auth login --unilab
pd unilab devices --json
pd unilab list --filename example.csv --json
pd unilab rows --upload-id 42 --all --json
pd unilab download --upload-id 42 --output original.csv
```

将 42 换成 `data.items` 中的文件 ID。账号需要有 UniLab 数据读取权限。同时使用新威请运行 `pd auth login --unilab --neware`。[按设备、日期回溯和下载原件](https://datacore-cli.dp.cd.mba/workflows/unilab/)

## 新威通道与历史测点（v0.7.0）

在已开放新威查询的平台上，使用有新威查询权限的账号执行以下命令。已有授权不会自动扩权。

```bash
pd auth login --neware
pd neware channel --barcode "EXAMPLE-001" --json
pd neware records --test-id 12345 --all --json > records.json
pd skills read datacore-neware
```

将示例 12345 换成通道查询返回的测试 ID。历史数据在 `data.points`。大任务可用 `--limit 500` 逐页读取，保存 `data.nextCursor`，下次用 `--cursor` 续读或取新增测点。[使用说明](https://datacore-cli.dp.cd.mba/workflows/neware/)

`candidate` 只表示同步记录里的唯一候选。查看 `latestDataTime` 和 `latestSample.recordedAt`，向设备控制系统核实实时占用。多条候选、已复用、记录过期或缺失时，请核对条码、测试 ID 和上机时间。查不到记录不代表通道空闲。

## 反馈与需求澄清（v0.5.0）

`pd feedback new` 在交互终端使用平台 AI 澄清需求，确认后提交；可用 `--image redacted.png`、`--page /example`、`--tool example-tool`、`--project 7` 明确附加上下文。截图应先在本机打码并导出扁平 PNG/JPEG/WebP，最大 5 MiB。默认私有，CLI 不会自动读取其他本机文件。

Agent 使用随包分发的 `datacore-feedback` Skill，先问清改哪里、现状、期望、例子、使用者与频率、紧急程度与影响，再复述并取得用户确认：

```sh
pd skills read datacore-feedback
pd feedback submit --json --file feedback.json --yes
pd feedback list --json
pd feedback show 0123456789abcdef0123456789abcdef --json
pd feedback comment 0123456789abcdef0123456789abcdef "补充一个已确认的例子。" --yes
pd feedback accept 0123456789abcdef0123456789abcdef --yes
pd feedback reopen 0123456789abcdef0123456789abcdef --message "确认的例子仍未通过。" --yes
```

缺项返回 `feedback_incomplete` 和 `error.details.questions`，不会自动保存为已澄清。平台需开放反馈中心，个人 Token 需 `feedback:read`、`feedback:write`；旧 Token 不会自动扩权。详细字段与示例见[反馈工作流](https://datacore-cli.dp.cd.mba/workflows/feedback/)。
